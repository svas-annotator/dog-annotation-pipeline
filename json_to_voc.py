import os
import json
import xml.etree.ElementTree as ET
from xml.dom import minidom
from PIL import Image

def create_pascal_voc_xml(json_path):
    with open(json_path, 'r') as f:
        data = json.load(f)

    image_path = data['imagePath']
    image = Image.open(os.path.join(os.path.dirname(json_path), image_path))
    width, height = image.size

    annotation = ET.Element('annotation')
    ET.SubElement(annotation, 'folder').text = 'images'
    ET.SubElement(annotation, 'filename').text = image_path
    ET.SubElement(annotation, 'path').text = os.path.abspath(image_path)

    size = ET.SubElement(annotation, 'size')
    ET.SubElement(size, 'width').text = str(width)
    ET.SubElement(size, 'height').text = str(height)
    ET.SubElement(size, 'depth').text = '3'

    ET.SubElement(annotation, 'segmented').text = '0'

    for shape in data['shapes']:
        points = shape['points']
        label = shape['label']
        xmin = int(min(p[0] for p in points))
        ymin = int(min(p[1] for p in points))
        xmax = int(max(p[0] for p in points))
        ymax = int(max(p[1] for p in points))

        obj = ET.SubElement(annotation, 'object')
        ET.SubElement(obj, 'name').text = label
        ET.SubElement(obj, 'pose').text = 'Unspecified'
        ET.SubElement(obj, 'truncated').text = '0'
        ET.SubElement(obj, 'difficult').text = '0'

        bbox = ET.SubElement(obj, 'bndbox')
        ET.SubElement(bbox, 'xmin').text = str(xmin)
        ET.SubElement(bbox, 'ymin').text = str(ymin)
        ET.SubElement(bbox, 'xmax').text = str(xmax)
        ET.SubElement(bbox, 'ymax').text = str(ymax)

    xml_str = minidom.parseString(ET.tostring(annotation)).toprettyxml(indent="  ")
    xml_path = json_path.replace('.json', '.xml')
    with open(xml_path, 'w') as f:
        f.write(xml_str)

    print(f"Saved Pascal VOC XML to: {xml_path}")

# Example usage
create_pascal_voc_xml('images/0037e5e51191594f.json')