#!/bin/bash
# Activate Python 3.12 venv and run interactive PR chat

cd "$(dirname "$0")"
source .venv-py312/bin/activate
python pr_chat_interactive.py "$@"
