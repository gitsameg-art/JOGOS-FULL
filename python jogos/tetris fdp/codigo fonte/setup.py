# criador do executavel
from cx_Freeze import setup, Executable 

# Dependencies are automatically detected, but they might need fine-tuning.
build_exe_options = {
    "packages": ["pygame"],
    "zip_include_packages": ["data"],
}
excutables = [
    Executable("TFDP.py", base="Win32gui", icon="data\\imagem\\icones interface\\icon.ico")
]
setup(
    name="TFDP",
    version="1.0.1",
    description="Um tetris desgraçado!",
    options={"build_exe": build_exe_options},
    executables=excutables,
)
