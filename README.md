# Statement Extractor

Flask web application for extracting transaction data from bank statements.

## Features
- PDF statement processing
- Excel/CSV file support
- Transaction data extraction
- Web-based interface

## Supported Formats
- PDF bank statements
- Excel files (.xlsx, .xls)
- CSV files

## Local Development
```bash
pip install -r requirements.txt
cd statement_extractor
python app.py
```

## cPanel Deployment
See `README-CPANEL.md` for deployment instructions.

## File Structure
```
├── statement_extractor/
│   ├── app.py              # Main Flask application
│   ├── templates/          # HTML templates
│   ├── utils/              # Processing utilities
│   └── uploads/            # File upload directory
├── passenger_wsgi.py       # cPanel entry point
├── requirements-cpanel.txt # Dependencies
└── .htaccess              # Apache configuration
```