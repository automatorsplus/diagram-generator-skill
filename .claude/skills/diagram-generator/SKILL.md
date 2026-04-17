---
name: diagram-generator
description: >
  Generate infographic-style diagrams for YouTube videos using the Kie.ai Nano
  Banana 2 API, then compose them into an Excalidraw canvas. Use this skill
  whenever the user asks for diagrams, infographics, visuals for a video,
  filming images, or mentions needing something to show on screen during a
  video. Also trigger when generating content for a video and diagrams would
  help explain key concepts, even if not explicitly requested.
---

# Diagram Generator

Generate polished infographic diagrams for YouTube videos and compose them into a single Excalidraw canvas. Each video gets a set of diagrams explaining key sections, laid out on one canvas for easy reference while filming.

## When to Use This

- Marcus is planning or filming a YouTube video and needs visuals
- A video topic has key concepts that benefit from visual explanation
- As part of the full content pipeline (alongside thumbnail and doc generation)

## Diagram Style

Based on the reference examples in `examples/`. Match these closely.

**Visual aesthetic:**
- White/clean background (non-negotiable)
- Hand-drawn/sketch style with a polished feel
- Soft pastel colour cards/banners for each step (blue, green, yellow, purple, pink)
- Small illustrative sketch-style icons inside each step (not photos, not realistic)
- Arrows or flow connectors between steps
- Light decorative elements (dots, dashes, sparkles) for visual interest

**Layout types (use variety — don't default to the same 3 every time):**
- **Process flow:** Numbered steps with arrows showing progression
- **Benefit/feature list:** Numbered items with coloured bars and icons
- **Comparison chart:** Side-by-side columns (e.g. "Traditional vs Agentic")
- **Architecture overview:** System diagram showing how components connect
- **Tool connection:** Tool logos/wordmarks with labelled arrows showing data flow between them (e.g. Firecrawl → Amazon → Claude Code). Great for showing how tools work together.
- **Before/after:** Two-panel comparison showing the old way vs new way
- **Hub and spoke:** Central concept with related items radiating outward
- **Timeline:** Horizontal or vertical timeline showing sequence of events
- **Pyramid/hierarchy:** Layered diagram showing priority or structure

Choose layouts based on what the video content actually needs. Vary the style across diagrams for the same video — don't generate 3 process flows.

**Typography:**
- Bold header at the top (the diagram title)
- Bold sub-headers per step/item
- One-line description under each sub-header
- Clean, readable font
- Short text only, never paragraphs

**What to avoid:**
- Dark backgrounds (always white)
- Photorealistic images or stock photos
- Cluttered layouts with too much text
- Generic clip art
- More than 5-6 steps per diagram (split into multiple if needed)

## Workflow

1. **Understand the video topic** from the title and any notes Marcus provides
2. **Identify 3-5 key concepts** in the video that benefit from visual explanation
3. **Generate one diagram per concept** using Kie.ai, each with a clear purpose:
   - A process/step-by-step flow
   - A benefits or features overview
   - A comparison or architecture diagram
4. **Download all images** to the video's output folder
5. **Compose an Excalidraw canvas** with all diagrams laid out cleanly
6. **Present for review**

## Crafting Diagram Prompts

Each prompt should specify:

1. **White background** (always include this)
2. **Diagram type** (process flow, comparison, list, etc.)
3. **Title text** at the top
4. **Content for each step/item** (number, title, short description)
5. **Style reference:** "Hand-drawn sketch infographic style, soft pastel colours, clean white background, illustrative icons, polished but casual"

**CRITICAL: Every prompt MUST start with "on a pure white background (#FFFFFF)" and end with "pure white background, no gradients, no tints". The background must be solid white in every generated diagram — no blue tint, no off-white, no subtle gradients.**

**Example prompt:**
```
Hand-drawn sketch infographic on a clean white background. Title at the top in bold reading "How Claude Code Works". Four numbered steps flowing left to right with arrows between them. Step 1 in a soft blue card: "Write CLAUDE.md" with a small document icon. Step 2 in a soft green card: "Add Context Files" with a folder icon. Step 3 in a soft yellow card: "Create Rules" with a settings gear icon. Step 4 in a soft purple card: "Build Skills" with a tool/wrench icon. Each card has a bold title and one-line description below. Decorative dots and dashes around the edges. Clean, readable, polished hand-drawn style.
```

## API Usage

Same API as the thumbnail designer. Read `config.md` in the thumbnail-designer skill for full details.

```bash
source .env
curl -X POST https://api.kie.ai/api/v1/jobs/createTask \
  -H "Authorization: Bearer $KIE_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "nano-banana-2",
    "input": {
      "prompt": "YOUR PROMPT HERE",
      "aspect_ratio": "16:9",
      "resolution": "2K",
      "output_format": "png"
    }
  }'
```

Use 16:9 for diagrams that will be shown on screen during filming.

Poll `GET https://api.kie.ai/api/v1/jobs/recordInfo?taskId=TASK_ID` every 5 seconds until `state` is `"success"`.

## Output Structure

Each video gets its own folder:

```
output/
  video-slug/
    01-process-flow.png
    02-benefits-overview.png
    03-comparison-chart.png
    canvas.excalidraw
```

## Excalidraw Canvas

After generating all diagrams, compose them into a single `.excalidraw` file. This is a JSON file that Excalidraw can open directly.

The canvas should:
- Place each diagram as an embedded image element
- Arrange them in a grid or flow layout with spacing
- Add text labels above each diagram
- Use a clean white background

The `.excalidraw` JSON format for embedding images:

```json
{
  "type": "excalidraw",
  "version": 2,
  "elements": [],
  "appState": { "viewBackgroundColor": "#ffffff" },
  "files": {}
}
```

Each image element needs:
- `type: "image"`
- `x`, `y` coordinates for positioning
- `width`, `height` for sizing
- `fileId` referencing an entry in the `files` object

Use the `scripts/compose_canvas.py` script to generate the Excalidraw file from the diagram images.

## Environment

- API key in `.env` as `KIE_AI_API_KEY`
- Output directory: `.claude/skills/diagram-generator/output/`

## After Generation

1. Show Marcus each diagram individually
2. Show the Excalidraw canvas layout
3. Ask if any diagrams need regeneration or if more are needed
4. Final files are ready in the output folder
