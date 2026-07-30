from app import app
from flask import render_template, send_file, abort
from datetime import datetime
import os, tempfile
import pdfkit


@app.route('/download_reciept')
@app.route('/download_reciept/<path:filename>')
def download_reciept(filename=None):
    if not filename:
        abort(404)

    safe_filename = os.path.normpath(filename)
    if safe_filename in {'.', '..'} or safe_filename.startswith('..'):
        abort(404)

    if os.path.exists(safe_filename):
        return send_file(safe_filename, as_attachment=True)

    abort(404)


@app.route('/success/<filename>')
def payment(filename):
    return render_template('user/payment.html', filename=filename)

@app.route('/success/<filename>/download')
def downlaod_success_reciept(filename):
    #provide the reciept for downloading
    return send_file(filename, as_attachment=True)


def generate_receipt(reciept_data):
    html_template_path = "app/templates/user/receipt_template.html"

    with open(html_template_path, "r", encoding="utf-8") as file:
        receipt_content = file.read()

    receipt_content = receipt_content.format(**reciept_data)

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    temp_dir = tempfile.mkdtemp()
    temp_html_path = os.path.join(temp_dir, f"receipt_{timestamp}.html")
    with open(temp_html_path, "w", encoding="utf-8") as temp_file:
        temp_file.write(receipt_content)

    try:
        pdf_path = os.path.join(temp_dir, f"receipt_{timestamp}.pdf")
        pdfkit.from_file(temp_html_path, pdf_path)
        return pdf_path
    except Exception:
        return temp_html_path