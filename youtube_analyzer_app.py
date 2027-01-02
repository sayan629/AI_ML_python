"""Streamlit entrypoint for the YouTube Video Analyzer."""

from pathlib import Path
import runpy
import sys

project_dir = Path(__file__).resolve().parent / "(56) Agentic AI" / "Youtube Video Analyzer"
sys.path.insert(0, str(project_dir))
runpy.run_path(str(project_dir / "app.py"), run_name="__main__")
