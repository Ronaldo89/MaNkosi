"""Generate a QR code that encodes a message."""

from __future__ import annotations

import argparse
from pathlib import Path

import qrcode


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate a QR code that encodes a message.",
    )
    parser.add_argument(
        "message",
        help="Message to encode in the QR code.",
    )
    parser.add_argument(
        "--output",
        default="qr.png",
        help="Output image filename (default: qr.png).",
    )
    parser.add_argument(
        "--box-size",
        type=int,
        default=10,
        help="Pixel size of each QR box (default: 10).",
    )
    parser.add_argument(
        "--border",
        type=int,
        default=4,
        help="Border size in boxes (default: 4).",
    )
    return parser


def generate_qr(message: str, output_path: Path, box_size: int, border: int) -> None:
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(message)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output_path)


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    output_path = Path(args.output).expanduser().resolve()
    generate_qr(args.message, output_path, args.box_size, args.border)
    print(f"QR code saved to {output_path}")


if __name__ == "__main__":
    main()
