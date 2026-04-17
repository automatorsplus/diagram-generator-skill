#!/usr/bin/env python3
"""
Compose diagram images into a single Excalidraw canvas file.
Images are laid out in a grid with title labels above each one.
"""

import argparse
import base64
import json
import os
import hashlib
from pathlib import Path


def get_file_id(filepath):
    """Generate a stable file ID from the filepath."""
    return hashlib.sha256(filepath.encode()).hexdigest()[:40]


def get_mime_type(filepath):
    """Get MIME type from file extension."""
    ext = Path(filepath).suffix.lower()
    return {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
    }.get(ext, "image/png")


def create_text_element(text, x, y, element_id):
    """Create an Excalidraw text element."""
    return {
        "id": element_id,
        "type": "text",
        "x": x,
        "y": y,
        "width": len(text) * 14,
        "height": 30,
        "angle": 0,
        "strokeColor": "#1e1e1e",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "strokeStyle": "solid",
        "roughness": 0,
        "opacity": 100,
        "groupIds": [],
        "frameId": None,
        "roundness": None,
        "seed": hash(element_id) % 2000000000,
        "version": 1,
        "versionNonce": hash(element_id + "v") % 2000000000,
        "isDeleted": False,
        "boundElements": None,
        "updated": 1,
        "link": None,
        "locked": False,
        "text": text,
        "fontSize": 24,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "containerId": None,
        "originalText": text,
        "autoResize": True,
        "lineHeight": 1.25,
    }


def create_image_element(file_id, x, y, width, height, element_id):
    """Create an Excalidraw image element."""
    return {
        "id": element_id,
        "type": "image",
        "x": x,
        "y": y,
        "width": width,
        "height": height,
        "angle": 0,
        "strokeColor": "transparent",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "strokeStyle": "solid",
        "roughness": 0,
        "opacity": 100,
        "groupIds": [],
        "frameId": None,
        "roundness": None,
        "seed": hash(element_id) % 2000000000,
        "version": 1,
        "versionNonce": hash(element_id + "v") % 2000000000,
        "isDeleted": False,
        "boundElements": None,
        "updated": 1,
        "link": None,
        "locked": False,
        "status": "saved",
        "fileId": file_id,
        "scale": [1, 1],
    }


def compose_canvas(diagrams_dir, output_path):
    """Compose all images in diagrams_dir into an Excalidraw canvas."""
    diagrams_path = Path(diagrams_dir)
    image_files = sorted([
        f for f in diagrams_path.iterdir()
        if f.suffix.lower() in (".png", ".jpg", ".jpeg")
    ])

    if not image_files:
        print("No images found in diagrams directory.")
        return

    elements = []
    files = {}

    # Layout config
    img_width = 800
    img_height = 450  # 16:9 ratio
    spacing_x = 100
    spacing_y = 80
    label_height = 40
    cols = 2

    for i, img_path in enumerate(image_files):
        col = i % cols
        row = i // cols

        x = col * (img_width + spacing_x)
        y = row * (img_height + label_height + spacing_y)

        # Create label from filename
        label = img_path.stem.replace("-", " ").replace("_", " ")
        # Remove leading number prefix like "01 "
        parts = label.split(" ", 1)
        if parts[0].isdigit() and len(parts) > 1:
            label = parts[1]
        label = label.title()

        # Add text label
        text_id = f"text-{i}"
        elements.append(create_text_element(label, x, y, text_id))

        # Add image
        file_id = get_file_id(str(img_path))
        img_id = f"img-{i}"
        elements.append(create_image_element(
            file_id, x, y + label_height, img_width, img_height, img_id
        ))

        # Embed image data
        with open(img_path, "rb") as f:
            data = base64.b64encode(f.read()).decode("utf-8")

        files[file_id] = {
            "mimeType": get_mime_type(str(img_path)),
            "id": file_id,
            "dataURL": f"data:{get_mime_type(str(img_path))};base64,{data}",
            "created": 1,
            "lastRetrieved": 1,
        }

    canvas = {
        "type": "excalidraw",
        "version": 2,
        "source": "mm-assistant-diagram-generator",
        "elements": elements,
        "appState": {
            "viewBackgroundColor": "#ffffff",
            "gridSize": None,
        },
        "files": files,
    }

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(canvas, f)

    print(f"Excalidraw canvas created: {output_path}")
    print(f"  {len(image_files)} diagrams embedded")


def main():
    parser = argparse.ArgumentParser(description="Compose diagrams into Excalidraw canvas")
    parser.add_argument("--diagrams", required=True, help="Path to diagrams directory")
    parser.add_argument("--output", required=True, help="Output .excalidraw file path")
    args = parser.parse_args()

    compose_canvas(args.diagrams, args.output)


if __name__ == "__main__":
    main()
