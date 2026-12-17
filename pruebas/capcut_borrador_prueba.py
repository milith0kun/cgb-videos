"""Crea un borrador de CapCut de prueba con VectCutAPI (mismas funciones que usa el MCP 'capcut').

Ejecutar con el python del venv de VectCutAPI:
  repos\\VectCutAPI\\.venv\\Scripts\\python.exe pruebas\\capcut_borrador_prueba.py
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VECT = os.path.join(ROOT, "repos", "VectCutAPI")
sys.path.insert(0, VECT)
os.chdir(VECT)

from create_draft import get_or_create_draft
from add_video_track import add_video_track
from add_text_impl import add_text_impl
from save_draft_impl import save_draft_impl

PROJECT = "CGB_Prueba_VectCutAPI"
capcut_dir = os.path.expandvars(r"%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft")
if os.path.exists(os.path.join(capcut_dir, PROJECT)):
    sys.exit(f"Ya existe un borrador llamado {PROJECT}; no lo sobrescribo.")

video = os.path.join(ROOT, "pruebas", "cgb-capacitaciones-10s.mp4")
draft_id, _ = get_or_create_draft(width=1920, height=1080)
add_video_track(video_url=video, draft_id=draft_id, start=0, end=10, target_start=0,
                width=1920, height=1080, duration=10.0, track_name="main")
add_text_impl(text="Borrador de prueba · CGB Capacitaciones", start=0, end=10, draft_id=draft_id,
              transform_y=-0.85, font_color="#f5b521", font_size=6.0, track_name="texto")
res = save_draft_impl(draft_id, os.path.join(ROOT, "pruebas", "capcut_drafts"), project_name=PROJECT)
print(res)
