# -*- mode: python ; coding: utf-8 -*-

import os                   
import shutil
# 导入os和shutil 模块，用于文件路径和目录操作

block_cipher = None

# 打包数据文件
datas = [('river.jpg', '.')]

a = Analysis(
    ['screenshot.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=['bs4', 'requests', 'urllib3', 'schedule'], # 隐式导入模块
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
    distpath='XiJiangWater',  # 输出目录名称
    workpath='build',    # 工作目录名称
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='浔水观澜',
    debug=False,  # 不显示输出调试信息
    bootloader_ignore_signals=False,  # 不忽略系统中断信号（关闭窗口、键盘中断等）
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,  #指定运行时临时目录 none表示使用系统默认临时目录（如 %TEMP%）
    console=False,  # 改为不显示控制台
    disable_windowed_traceback=False, #窗口模式下是否禁用异常回溯弹窗，False为程序崩溃时弹出错误对话框，显示异常堆栈信息
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)
