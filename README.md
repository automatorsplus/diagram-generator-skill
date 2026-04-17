# Diagram Generator Skill for Claude Code

> Part of the **Automators+** skills library -- Claude Code skills shared exclusively with the Automators+ community.

Generate polished infographic-style diagrams for YouTube videos using the Kie.ai Nano Banana 2 API, then compose them into a single Excalidraw canvas you can open side-by-side while filming.

## What You Get

- **9 layout types** -- process flow, feature list, comparison chart, architecture, tool connection, before/after, hub and spoke, timeline, pyramid hierarchy
- **Hand-drawn sketch style** -- soft pastel cards, illustrative icons, decorative dots and dashes. Polished but casual.
- **Pure white backgrounds** -- enforced in every prompt. No grey panels, no gradients, no off-white.
- **Excalidraw canvas** -- all diagrams composed into one `.excalidraw` file ready to open side-by-side during filming
- **Opinionated prompts** -- tested structure for getting consistent results out of Nano Banana 2

## Prerequisites

You need a Kie.ai API key and Python 3.

### 1. Get a Kie.ai API key

Sign up at [kie.ai](https://kie.ai) and grab an API key. Nano Banana 2 is their image generation model.

### 2. Add the key to your project

Create a `.env` file in your project root:

```
KIE_AI_API_KEY=your_key_here
```

### 3. Python 3

The canvas composer uses only the Python standard library, so no extra packages are needed. Python 3.9+ is required.

## Install the Skill

```
claude skill add --url https://raw.githubusercontent.com/automatorsplus/diagram-generator-skill/main/.claude/skills/diagram-generator/SKILL.md
```

Or manually: copy `.claude/skills/diagram-generator/` into your project's `.claude/skills/` folder.

## Try It

Once the API key is set and the skill is installed:

- "Generate diagrams for my video on Claude Code routines"
- "Create 4 infographics explaining how n8n workflows connect to AI agents"
- "Make visuals I can show on screen while I film the Opus 4.7 breakdown"

## Layouts Included

| # | Layout | Best For |
|---|--------|----------|
| 1 | Process flow | Step-by-step explanations with arrows |
| 2 | Benefit / feature list | Numbered cards with icons |
| 3 | Comparison chart | Side-by-side columns (old vs new) |
| 4 | Architecture overview | System components and how they connect |
| 5 | Tool connection | Tool logos with labelled data-flow arrows |
| 6 | Before / after | Two-panel before-and-after comparison |
| 7 | Hub and spoke | Central concept with related items radiating out |
| 8 | Timeline | Horizontal or vertical sequence of events |
| 9 | Pyramid / hierarchy | Layered diagram for priority or structure |

## How It Works

1. Identify 3-5 key concepts in the video that benefit from a visual
2. Generate one diagram per concept via the Kie.ai Nano Banana 2 API (16:9, 2K, PNG)
3. Poll until complete, then download each PNG to the video's output folder
4. Compose them into a single Excalidraw canvas with labels above each diagram
5. Open the canvas and reference it while filming

## Known Limitations

- **Nano Banana 2 text rendering**: long sentences can get garbled. Keep card titles to 2-4 words and descriptions to one short line.
- **Logo accuracy**: avoid leaning on brand logos -- Nano Banana 2 approximates them. Use plain wordmarks or icons instead.
- **Cost**: each generation uses Kie.ai credits. A 4-diagram video is 4 generations.

## License

MIT

---

*Shared with the Automators+ community*
