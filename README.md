<<<<<<< HEAD
# 🐶 Dog Image Annotation Project

This project demonstrates a complete image annotation pipeline using [LabelMe](https://github.com/wkentaro/labelme), custom Python scripts, and format conversion to Pascal VOC and COCO. The annotated image features a young puppy outlined with a polygon for object detection and segmentation tasks.

---

## 📁 Folder Structure
dog-image-annotation/ ├── images/ │   ├── 0037e5e51191594f.jpg                 # Original image │   ├── 0037e5e51191594f.json                # LabelMe polygon annotation │   ├── 0037e5e51191594f.xml                 # Pascal VOC format │   ├── 0037e5e51191594f_coco.json           # COCO format │   └── 0037e5e51191594f_json/ │       ├── label.png                        # Segmentation mask │       ├── label_viz.png                    # Visual overlay │       ├── img.png                          # Image copy │       └── label_names.txt                  # Class labels ├── json_to_voc.py                           # Custom VOC converter ├── json_to_coco.py                          # Custom COCO converter ├── README.md └── .gitignore


---

## 🛠️ Tools Used

- Python 3.8 (via Microsoft Store)
- Virtual environment: `labelme38-env`
- Key packages:
  - `labelme==4.5.7`
  - `imgviz==0.11.0`
  - `Pillow==6.2.2`

---

## 🧩 Annotation Workflow

1. Annotate image using LabelMe polygon tool
2. Save annotation as `.json`
3. Convert to Pascal VOC using `json_to_voc.py`
4. Convert to COCO using `json_to_coco.py`
5. Visualize segmentation with `label_viz.png`

---

## 📦 Outputs

- Pascal VOC XML for object detection
- COCO JSON for segmentation
- Segmentation masks for pixel-wise training

---

## 🚀 Next Steps

- Batch convert multiple `.json` files
- Organize dataset into `train/` and `val/` splits
- Train models using YOLOv5 (VOC) or Detectron2 (COCO)

---

## 📸 Sample Annotation

![label_viz.png](images/0037e5e51191594f_json/label_viz.png)

*A polygon annotation of a puppy using LabelMe*

---

## ⚙️ Configuration

### `.gitignore`
This project includes a `.gitignore` file to exclude the local Python environment and other non-essential files from version control.

Ignore virtual environment
labelme38-env/

Ignore Python cache
pycache/ *.pyc

Ignore system files
.DS_Store Thumbs.db


---

## 📜 License

This project is released under the MIT License. You are free to use, modify, and distribute it.

---

## 🙋‍♂️ Author

**Srinivas**  
Focused on building reproducible annotation pipelines and sharing open-source tools for computer vision.

