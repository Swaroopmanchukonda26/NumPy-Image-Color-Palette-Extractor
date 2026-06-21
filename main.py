import os
from flask import Flask, render_template, request, redirect, url_for
from PIL import Image
import numpy as np

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB file limit

# Ensure extraction target directory bounds exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def extract_top_colors(image_path, num_colors=10):
    # Open the image file and downscale it slightly to optimize speed metrics
    img = Image.open(image_path).convert('RGB')
    img.thumbnail((200, 200))
    
    # Flatten the image matrix using a NumPy array layer
    img_array = np.array(img)
    pixels = img_array.reshape(-1, 3)
    
    # Isolate unique RGB signatures and fetch item iteration frequencies
    unique_colors, counts = np.unique(pixels, axis=0, return_counts=True)
    
    # Sort array indexes by count frequency in descending order
    sorted_indices = np.argsort(-counts)
    top_indices = sorted_indices[:num_colors]
    
    color_palette = []
    for idx in top_indices:
        rgb = unique_colors[idx]
        # Translate the raw pixel RGB numbers cleanly to HEX format
        hex_code = f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}".upper()
        color_palette.append({"hex": hex_code, "rgb": list(map(int, rgb))})
        
    return color_palette

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)
            
        if file:
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(file_path)
            
            # Run the array analysis algorithm on the uploaded asset
            colors = extract_top_colors(file_path)
            
            # Return raw string template view if frontend page assets aren't built yet
            return f"<h1>Top 10 Colors:</h1><p>{colors}</p>"
            
    return '''
    <!doctype html>
    <title>Upload Image File</title>
    <h1>Upload an Image to Generate a Palette</h1>
    <form method=post enctype=multipart/form-data>
      <input type=file name=file>
      <input type=submit value=Upload>
    </form>
    '''

if __name__ == '__main__':
    app.run(debug=True)
