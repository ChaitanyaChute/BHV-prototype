# BHV Prototype

- A minimal, exploratory prototype inspired by the **Behavioral Health Vault (BHV)** project.
- It strongly focuses on **simplicity, clarity, and ease of installation**.

---

## Purpose

The goal of this prototype is to:

- Validate a **single-command, monolithic Python application** approach
- Explore **Flask + Jinja** as a lightweight alternative to heavy frontend frameworks
- Demonstrate basic image + narrative storage .
---

## What This Is NOT

To be explicit, this prototype intentionally does **not** include:

- OAuth (GitHub / Google)
- Full authentication or role management
- Admin moderation workflows
- GitHub repository–based storage
- Research or analytics modules
- Production-level security hardening


---

## Tech Stack

- **Backend:** Flask
- **Templates:** Jinja2 (via Flask)
- **Database:** MongoDB 
- **Storage:** Local filesystem (for prototype only)
- **Configuration:** Environment variables via `python-dotenv`

---

## Installation

1. Clone the repository:
```bash
cd BHV-prototype
```

2. Create and activate virtual environment using the following two commands:
```bash
python -m venv venv
source venv/Scripts/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
# Copy the example env file
cp .env.example .env

```



## Running the Application

```bash
python app.py
```

The application will be available at: http://127.0.0.1:5000

## Project Structure

```
BHV-prototype/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
├── db/
│   └── mongo.py          # MongoDB connection
├── models/
│   └── image.py          # Image document model
├── storage/
│   └── local.py          # Local file storage handler
├── static/
│   └── uploads/          # Uploaded images directory
└── templates/
    ├── base.html         # Base template
    ├── index.html        # Home page
    ├── upload.html       # Upload form
    └── gallery.html      # Image gallery
```

## Usage

1. Navigate to http://127.0.0.1:5000
2. Click "Upload Image" to upload a new image
3. Select an image file and add a description
4. View all uploaded images in the gallery

## Security Features

- File type validation (only image files allowed)
- Secure filename handling
- File size limits (kept it default as 5MB)

## Configuration

Edit `.env` file to customize:

- `DEBUG`: Enable/disable debug mode
- `SECRET_KEY`: Flask secret key (change in production!)
- `DB_URL`: MongoDB connection string
- `DB_NAME`: Database name
- `UPLOAD_FOLDER`: Directory for uploaded files
- `FILE_SIZE`: Maximum file size in megabytes

## Dependencies

- Flask 3.1.0 - Web framework
- pymongo 4.10.1 - MongoDB driver
- python-dotenv 1.0.1 - Environment variable management
- Werkzeug 3.1.3 - WSGI utilities
