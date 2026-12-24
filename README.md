---
title: "agent-slide-studio"
description: "Repository overview of agent-slide-studio."
document_type: repository-overview
status: active
---

# agent-slide-studio

**[Tiếng Việt](README.vi.md) · [English](README.md)**

A knowledge package for planning a deck, choosing layouts and creating 16:9 slide images with the host's native image generation. `skills/agent-slide-studio/SKILL.md` is the only current entry point.

## Get started in the OpcOS ecosystem

- **Integrated in OpcOS:** get data paths with `python "<plugin root>/scripts/station_resolve.py" slot <slot>`. The resolver uses the OpcOS station map and the plugin declaration.
- **Standalone (without OpcOS):** the same command from a checkout resolves the `<repo>/workspaces/` station. For a separately installed copy, set `WS_AGENT_SLIDE_STUDIO` to an absolute path as in [INSTALL.md](INSTALL.md).

[User guide](INSTALL.md) · [Explore OpcOS](https://opc-os.one/)

## Use the current set

1. Start at [SKILL.md](skills/agent-slide-studio/SKILL.md) and follow the required reading path.
2. Map the whole deck before generating images; each slide needs an ID, source, exact visible text, topology and L/I code.
3. Pick a layout in the [reference index](skills/agent-slide-studio/02-references/INDEX.md), then open its specification, preview and sample image.
4. Lock brand, font appearance, style and content. If something is missing, ask the user once unless they allowed you to choose.
5. Use the seven-part prompt and the integration in [plugin](skills/agent-slide-studio/plugin/README.md): [Codex](skills/agent-slide-studio/plugin/codex.md), [Claude](skills/agent-slide-studio/plugin/claude.md) or [Antigravity](skills/agent-slide-studio/plugin/antigravity.md).
6. Open the real image at full size, fix faults by image editing or regeneration and check the whole image again before handover.

Images are generated only with a capability the current host actually provides. Without it, return `CAPABILITY_UNAVAILABLE` and hand over the prompt and content lock; do not switch to Python, HTML, SVG, browser screenshots or another renderer.

## Current layout

```text
skills/agent-slide-studio/
  SKILL.md                only entry point and router
  01-design/                design principles and system
  02-references/INDEX.md    index of L01-L48, I01-I12, previews and samples
  03-workflow/              four steps from reading sources to QA and handoff
  04-templates/             deck plan, slide prompt, review and handoff
  plugin/                   Codex, Claude and Antigravity integration
  scripts/                  optional helper tools
```

Historical content under `skills/agent-slide-studio/02-references/sources/` and `02-references/sources/superseded-v2/` is for comparison only and is not on the active reading path. `v1/` keeps the old version for traceability: do not edit, move, install or use it as an entry point. The current skill in `skills/` wins where they differ.

## Python is only a helper

No Python is needed to read the skill or create images through the host. The scripts check links, hashes and packaging, validate, optionally install and maintain the gallery when explicitly called. They are not the image backend and must not be used as a fallback renderer. See [skills/agent-slide-studio/scripts/README.md](skills/agent-slide-studio/scripts/README.md) and [INSTALL.md](INSTALL.md).

## Honest limits

Generated images are raster. They prove nothing about font family, point size or real editability. A slide passes only when the image of the right revision has been opened in full and compared with the content lock, topology, safe margins and style lock.

## Licence

MIT, see [LICENSE](LICENSE). Third-party content and redistribution limits: [NOTICE.md](NOTICE.md).

The repository's role in the multi-repository system is declared in `ECOSYSTEM.md` at the root (a governance file, not part of the install package).
