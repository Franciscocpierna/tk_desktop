import sys
from cx_Freeze import setup, Executable
build_exe_options = {"packages":["os"],"includes":["tkinter"]}
base = None 
if sys.platform == "win32":
    base = "win32GUI"

    setup(name = "Contas a Pagar e Receber",
          version = "1.0", 
          description = "Pagar Receber Caixa",
          options= {"build_exe": build_exe_options},
          executables= [Executable(".\contasapagar\modulos\contaspagar.py",base=base)]
          )

 # na linha de comando par rodar no pyinstaller
 # pyinstaller --noconsole --onefile --name "Contas a Pagar e Receber" --collect-all tkinter --hidden-import os "contasapagar\modulos\contaspagar.py"         


 #como ficaria o .spec
''' 
# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_all

datas = []
binaries = []
hiddenimports = ['os']
tmp_ret = collect_all('tkinter')
datas += tmp_ret[0]
binaries += tmp_ret[1]
hiddenimports += tmp_ret[2]

a = Analysis(
    ['contasapagar\\modulos\\contaspagar.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Contas a Pagar e Receber',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
 
 
 '''