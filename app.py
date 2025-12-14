from flask import request, redirect, url_for , render_template , Flask
from storage.local import save_image
from db.mongo import images_collection
from models.image import create_image_doc
from config import SECRET_KEY, FILE_SIZE, UPLOAD_FOLDER
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY
app.config['MAX_CONTENT_LENGTH'] = FILE_SIZE * 1024 * 1024
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        if 'image' not in request.files:
            return "No file part", 400
        
        file = request.files["image"]
        
        if file.filename == '':
            return "No selected file", 400
        
        if not allowed_file(file.filename):
            return "File type not allowed", 400
        
        desc = request.form.get("description", "")
        
        # Secure the filename
        filename = secure_filename(file.filename)
        file.filename = filename

        save_image(file)
        images_collection.insert_one(
            create_image_doc(filename, desc)
        )

        return redirect(url_for("gallery"))

    return render_template("upload.html")


@app.route("/gallery")
def gallery():
    items = list(images_collection.find())
    return render_template("gallery.html", items=items)


if __name__ == "__main__":
    app.run(debug=True)