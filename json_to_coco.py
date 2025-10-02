import json
import os
import datetime

def labelme_to_coco(json_file, output_file):
    with open(json_file, 'r') as f:
        data = json.load(f)

    image_filename = data['imagePath']
    image_id = 1
    annotation_id = 1
    category_id = 1

    coco = {
        "info": {
            "description": "Converted from LabelMe",
            "version": "1.0",
            "date_created": str(datetime.datetime.now())
        },
        "images": [{
            "id": image_id,
            "file_name": image_filename,
            "width": data.get("imageWidth", 1024),
            "height": data.get("imageHeight", 683)
        }],
        "annotations": [],
        "categories": [{
            "id": category_id,
            "name": data['shapes'][0]['label'],
            "supercategory": "none"
        }]
    }

    for shape in data['shapes']:
        points = shape['points']
        x = [p[0] for p in points]
        y = [p[1] for p in points]
        xmin, ymin, xmax, ymax = min(x), min(y), max(x), max(y)
        width = xmax - xmin
        height = ymax - ymin

        segmentation = [sum(points, [])]  # flatten list of points

        annotation = {
            "id": annotation_id,
            "image_id": image_id,
            "category_id": category_id,
            "bbox": [xmin, ymin, width, height],
            "segmentation": segmentation,
            "area": width * height,
            "iscrowd": 0
        }
        coco["annotations"].append(annotation)
        annotation_id += 1

    with open(output_file, 'w') as f:
        json.dump(coco, f, indent=2)

    print(f"Saved COCO annotation to: {output_file}")

# Example usage
labelme_to_coco('images/0037e5e51191594f.json', 'images/0037e5e51191594f_coco.json')