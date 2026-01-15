#!/bin/bash

if [ ! -d "venv" ]; then
  python -m venv venv
fi

source venv/Scripts/activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload