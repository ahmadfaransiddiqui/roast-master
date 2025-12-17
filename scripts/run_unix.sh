#!/usr/bin/env bash

echo "🔥 Starting Roast-Master..."

if [ ! -d ".venv" ]; then
  echo "Creating virtual environment..."
  python3 -m venv .venv
fi

source .venv/bin/activate

echo "Installing dependencies..."
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo "Launching Roast-Master..."
python roast_master.py
