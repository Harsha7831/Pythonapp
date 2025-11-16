from flask import Flask, request, jsonify, render_template
from transformers import AutoImageProcessor, AutoModelForImageClassification
from PIL import Image
import torch
import io

app = Flask(__name__, template_folder="templates")

model_name = "google/vit-base-patch16-224"
processor = AutoImageProcessor.from_pretrained(model_name)
model = AutoModelForImageClassification.from_pretrained(model_name)

@app.route("/")
def home():
    return render_template("upload.html")   # <-- this loads your new HTML

@app.route("/detect", methods=["POST"])
def detect():
    if "image" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    img = Image.open(io.BytesIO(request.files["image"].read())).convert("RGB")

    inputs = processor(images=img, return_tensors="pt")
    with torch.no_grad():
        outputs = model(**inputs)

    logits = outputs.logits
    prob = torch.nn.functional.softmax(logits, dim=1)[0]
    top5 = torch.topk(prob, 5)

    results = []
    for idx in top5.indices:
        label = model.config.id2label[idx.item()]
        confidence = round(prob[idx].item() * 100, 2)
        results.append({"label": label, "confidence": confidence})

    return jsonify({"results": results})

if __name__ == "__main__":
    app.run(debug=True)
