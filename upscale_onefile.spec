# -*- mode: python ; coding: utf-8 -*-
import os

block_cipher = None

a = Analysis(
    ['upscale_finish_color.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('C:/Users/tronbit/anaconda3/envs/resu2/lib/site-packages/realesrgan', 'realesrgan'),
        ('C:/Users/tronbit/anaconda3/envs/resu2/lib/site-packages/basicsr', 'basicsr'),
        ('C:/PYTHON/AI-JORDINA/resu-2/RealESRGAN_x4.pth', '.'),  # Modelo en la raíz
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='upscale_finish_color',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,   # Sin consola negra al ejecutar
    onefile=True     # Ejecutable único
)
