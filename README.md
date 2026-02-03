# QR Code Generator

This repo contains a small script to generate a QR code that encodes a message. When the QR code is scanned, the encoded message will appear.

## Usage

1. Create a virtual environment (optional):
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Generate a QR code:
   ```bash
   python generate_qr.py "Your message here" --output qr.png
   ```

The QR code will be saved to the file you specify (default: `qr.png`).
