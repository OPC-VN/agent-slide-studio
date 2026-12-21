"""Station Contract v2 through the shipped CLI, using only temporary stations."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / ".tmp/SPR-212/ref/ws_resolve.py"
MANIFEST = "workspace.station.json"
RESOLVER = "scripts/station_resolve.py"
TEMPLATE_SHA256 = "10c4f71358dcaaba2dc142847fbcf86d085f7771c98a69d5d7689aa3ff6ff91d"

# Clean checkouts can exercise the delegation protocol without OpcOS sources.
# The sprint fixture additionally runs the shared resolver when it is provided.
SHARED_RESOLVER_FIXTURE = """\
import json
import os
from pathlib import Path
import sys

root = Path(os.environ["OPCOS_ROOT"])
mode, repo, *args = sys.argv[1:]
manifest = json.loads(Path(args[-1]).read_text(encoding="utf-8"))
assert args[-2] == "--manifest"
areas = json.loads((root / "system/registry/workspaces.json").read_text(encoding="utf-8"))
assert repo == manifest["repo_key"]
area_id = areas["station_areas"][repo]
assert area_id == manifest["area_id"]
paths = json.loads((root / "paths.json").read_text(encoding="utf-8"))
area = next(area for area in paths["areas"] if area["id"] == area_id)
station = Path(os.environ["OPCOS_WORKSPACES"]).joinpath(*area["rel_path"].split("/")[1:])
if mode == "slot":
    assert args[1:-2] == ["--path-only"]
    station /= manifest["slots"][args[0]]
else:
    assert mode == "station" and args == args[-2:]
print(station)
"""

PATHS_FIXTURE = """\
import json
from pathlib import Path

def load_paths(*, env=None, paths_file=None):
    path = Path(paths_file) if paths_file else Path(__file__).resolve().parents[3] / "paths.json"
    return json.loads(path.read_text(encoding="utf-8"))
"""


def write_json(path, value):
    path.write_text(json.dumps(value), encoding="utf-8")


@pytest.fixture
def clean_env():
    # Keep only OS variables needed to start Python. Neither station
    # overrides nor previously configured OpcOS roots reach the fixture.
    system_keys = ("SYSTEMROOT", "WINDIR", "PATH", "TEMP", "TMP", "TMPDIR")
    env = {key: os.environ[key] for key in system_keys if key in os.environ}
    return env | {"PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}


@pytest.fixture
def checkout(tmp_path):
    project = tmp_path / "slide-studio"
    (project / ".git").mkdir(parents=True)
    (project / "scripts").mkdir()
    shutil.copyfile(ROOT / RESOLVER, project / RESOLVER)
    shutil.copyfile(ROOT / MANIFEST, project / MANIFEST)
    return project


def run_resolver(checkout, env, *args):
    return subprocess.run(
        [sys.executable, "-B", str(checkout / RESOLVER), *args],
        cwd=checkout,
        env=env,
        capture_output=True,
        encoding="utf-8",
        timeout=60,
    )


def assert_path(result, expected):
    assert result.returncode == 0, result.stderr
    assert result.stderr == ""
    assert expected.is_absolute()
    assert result.stdout == f"{expected}\n"


@pytest.mark.parametrize("shared_source", ["protocol", "sprint-reference"])
def test_integrated(checkout, tmp_path, clean_env, shared_source):
    if shared_source == "sprint-reference" and not REF.is_file():
        pytest.skip("Cần ws_resolve.py do SPR-212 cung cấp")

    opcos = tmp_path / "opcos"
    operations = opcos / "system/operations/lib"
    registry = opcos / "system/registry"
    operations.mkdir(parents=True)
    registry.mkdir(parents=True)
    shared = operations / "ws_resolve.py"
    if shared_source == "sprint-reference":
        shutil.copyfile(REF, shared)
        # The immutable sprint reference imports this module. Supply only the
        # path registry reader for the fixture, with no host dependencies.
        (operations / "opcos_paths.py").write_text(PATHS_FIXTURE, encoding="utf-8")
    else:
        shared.write_text(SHARED_RESOLVER_FIXTURE, encoding="utf-8")

    rel_station = "_STUDIOS/agent-slide-studio"
    write_json(opcos / "paths.json", {"areas": [{
        "id": "slide_workspace", "area": "workspaces", "rel_path": f"workspaces/{rel_station}",
    }]})
    write_json(registry / "workspaces.json", {
        "version": 3,
        "departments": [{"code": "00", "name": "FIXTURE", "groups": {"99": "MEETINGS"}}],
        "station_areas": {"agent-slide-studio": "slide_workspace"},
        "legacy": [],
        "system": [],
        "studios_extra": [],
    })

    workspaces = tmp_path / "fixture-workspaces"
    env = clean_env | {"OPCOS_ROOT": str(opcos), "OPCOS_WORKSPACES": str(workspaces)}
    station = workspaces / rel_station
    decks = station / "decks"

    result = run_resolver(checkout, env, "slot", "decks")
    assert result.returncode == 3 and "WS_SLOT_MISSING" in result.stderr
    assert not station.exists()
    assert_path(run_resolver(checkout, env, "slot", "decks", "--ensure"), decks)
    assert decks.is_dir()
    assert_path(run_resolver(checkout, env, "slot", "decks"), decks)
    assert not (checkout / "workspaces").exists()


def test_standalone(checkout, clean_env):
    station = checkout / "workspaces"
    exports = station / "exports"

    assert not station.exists()
    assert_path(run_resolver(checkout, clean_env, "slot", "exports", "--ensure"), exports)
    assert exports.is_dir()
    assert_path(run_resolver(checkout, clean_env, "init"), station)
    references = station / "style-references"
    assert_path(run_resolver(checkout, clean_env, "slot", "style_references"), references)
    assert (references / "chatgpt-library").is_dir()


@pytest.mark.parametrize(
    ("key", "value"),
    [
        pytest.param("slots", None, id="missing-slots"),
        pytest.param("slots", {"decks": "/absolute"}, id="absolute-slot"),
        pytest.param("slots", {"decks": "../outside"}, id="traversal-slot"),
        pytest.param("version", 3, id="unsupported-version"),
        pytest.param("unknown", True, id="unknown-key"),
        pytest.param("station_env", "WS_WRONG_REPO", id="wrong-env-name"),
    ],
)
def test_bad_manifest(checkout, clean_env, key, value):
    manifest_path = checkout / MANIFEST
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if value is None:
        del manifest[key]
    else:
        manifest[key] = value
    write_json(manifest_path, manifest)

    result = run_resolver(checkout, clean_env, "slot", "decks", "--ensure")
    assert result.returncode == 2
    assert result.stdout == ""
    assert "WS_BAD_MANIFEST" in result.stderr
    assert not (checkout / "workspaces").exists()


def test_station_override(checkout, tmp_path, clean_env):
    station = tmp_path / "different station"
    decks = station / "decks"
    decks.mkdir(parents=True)

    env = clean_env | {"WS_AGENT_SLIDE_STUDIO": str(station)}
    assert_path(run_resolver(checkout, env, "slot", "decks"), decks)
    assert not (checkout / "workspaces").exists()


def test_resolver_matches_template():
    source = (ROOT / RESOLVER).read_bytes()
    normalized = source.replace(b"\r\n", b"\n")
    assert hashlib.sha256(normalized).hexdigest() == TEMPLATE_SHA256
    assert source == normalized
