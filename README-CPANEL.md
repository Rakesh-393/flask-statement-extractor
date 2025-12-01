# cPanel Deployment Guide

## Files to Upload
- `passenger_wsgi.py` (root directory)
- `statement_extractor/` (entire folder)
- `.htaccess`
- `requirements-cpanel.txt`

## Steps

1. **cPanel → Python App**
   - Create Application
   - Startup File: `passenger_wsgi.py`
   - Python Version: 3.9+

2. **Upload Files** via File Manager to `public_html/`

3. **Install Dependencies**
   ```bash
   pip install -r requirements-cpanel.txt
   ```

4. **Create Upload Directory**
   - Create folder: `statement_extractor/uploads/`
   - Set permissions: 755

5. **Restart Application** in cPanel

## Supported Files
- PDF statements
- Excel/CSV files
- Images (OCR disabled on shared hosting)

Access your app at your domain!