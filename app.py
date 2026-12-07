from flask import Flask, render_template, request, send_file, jsonify
from huggingface_api import generate_image
from io import BytesIO

app = Flask(__name__)

def enhance_prompt(prompt):
    prompt = prompt.strip()
    text = prompt.lower()

    if any(word in text for word in ["girl", "boy", "woman", "man", "person"]):
        details = (
            "expressive appearance, natural pose, "
            "beautiful clothing details, atmospheric background"
        )

    elif any(word in text for word in ["cat", "kitten", "dog", "puppy", "animal"]):
        details = (
            "realistic fur texture, adorable expressions, "
            "natural movement, detailed surroundings"
        )

    elif any(word in text for word in ["castle", "kingdom", "dragon", "fairy"]):
        details = (
            "magical fantasy environment, intricate architecture, "
            "mystical atmosphere, enchanting lighting"
        )

    elif any(word in text for word in ["moon", "stars", "galaxy", "space", "planet"]):
        details = (
            "dreamlike celestial atmosphere, glowing cosmic elements, "
            "beautiful lighting, vast detailed background"
        )

    elif any(word in text for word in ["ocean", "sea", "beach", "river", "waterfall"]):
        details = (
            "detailed water reflections, natural scenery, "
            "soft atmospheric lighting, immersive environment"
        )

    else:
        details = (
            "beautiful environmental details, balanced composition, "
            "atmospheric lighting, rich visual textures"
        )

    return (
        f"{prompt}, {details}, "
        "professional digital artwork, high quality, "
        "beautiful composition, intricate details."
    )

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/enhance", methods=["POST"])
def enhance():
    try:
        data = request.get_json()
        prompt = data.get("prompt", "").strip()

        if not prompt:
            return jsonify({"error": "Please enter a prompt!"}), 400

        enhanced_prompt = enhance_prompt(prompt)

        return jsonify({
            "enhanced_prompt": enhanced_prompt
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/generate", methods=["POST"])
def generate():
    try:
        data = request.get_json()
        prompt = data.get("prompt", "").strip()

        if not prompt:
            return jsonify({"error": "Please enter a prompt!"}), 400

        image = generate_image(prompt)

        image_bytes = BytesIO()
        image.save(image_bytes, format="PNG")
        image_bytes.seek(0)

        return send_file(
            image_bytes,
            mimetype="image/png"
        )

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)