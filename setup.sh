#!/bin/bash

echo "[+] Updating system..."
sudo apt update

echo "[+] Installing dependencies..."
sudo apt install -y aircrack-ng python3 python3-pip

echo "[+] Installing Python packages..."
pip3 install -r requirements.txt

echo "[+] Setup complete!"
echo "Run using: python3 main.py"