from flask import Flask, request, jsonify, render_template
import os
from utils.pdf_reader import extract_pdf_data
from utils.excel_reader import extract_excel_data
from utils.parser import normalize_transactions

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')
app.config['UPLOAD_FOLDER'] = 'uploads/'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/debug/<filename>')
def debug_extraction(filename):
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    if os.path.exists(filepath):
        data = extract_pdf_data(filepath)
        return jsonify({"raw_data": data, "total_rows": len(data) if data else 0})
    return jsonify({"error": "File not found"}), 404

@app.route('/upload', methods=['POST'])
def upload_file():
    try:
        if 'file' not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files['file']
        if not file.filename:
            return jsonify({"error": "No file selected"}), 400
            
        filename = file.filename
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Determine file type
        if filename.endswith('.pdf'):
            data = extract_pdf_data(filepath)
            print(f"Raw PDF data: {data}")

        elif filename.endswith('.csv') or filename.endswith('.xls') or filename.endswith('.xlsx'):
            data = extract_excel_data(filepath)

        else:
            # OCR not available on shared hosting
            return jsonify({"error": "OCR processing not available on this server. Please use PDF or Excel files."}), 400

        # Normalize + Clean transaction structure
        parsed = normalize_transactions(data)
        print(f"Parsed data: {parsed}")

        return jsonify(parsed)
        
    except Exception as e:
        print(f"Error processing file: {str(e)}")
        return jsonify({"error": f"Error processing file: {str(e)}"}), 500
    

if __name__ == '__main__':
    app.run(debug=True)
