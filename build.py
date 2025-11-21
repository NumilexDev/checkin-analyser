#!/usr/bin/env python3
"""
Build script for Organiser App application
Creates a Windows executable and installer package
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{'='*50}")
    print(f"🔧 {description}")
    print(f"{'='*50}")
    print(f"Running: {command}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print("✅ Success!")
        if result.stdout:
            print(f"Output: {result.stdout}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        if e.stdout:
            print(f"Output: {e.stdout}")
        if e.stderr:
            print(f"Error: {e.stderr}")
        return False

def check_dependencies():
    """Check if required tools are installed"""
    print("\n🔍 Checking dependencies...")
    
    dependencies = {
        'pyinstaller': 'pip install pyinstaller',
        'innosetup': 'Download from https://jrsoftware.org/isinfo.php'
    }
    
    missing = []
    
    # Check PyInstaller
    try:
        import PyInstaller
        print("✅ PyInstaller found")
    except ImportError:
        print("❌ PyInstaller not found")
        missing.append('pyinstaller')
    
    # Check Inno Setup (optional for installer)
    inno_paths = [
        r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe",
        r"C:\Program Files\Inno Setup 6\ISCC.exe",
        r"C:\Program Files (x86)\Inno Setup 5\ISCC.exe",
        r"C:\Program Files\Inno Setup 5\ISCC.exe"
    ]
    
    inno_found = any(os.path.exists(path) for path in inno_paths)
    if inno_found:
        print("✅ Inno Setup found")
    else:
        print("⚠️  Inno Setup not found (optional for installer)")
    
    if missing:
        print(f"\n❌ Missing dependencies: {', '.join(missing)}")
        for dep in missing:
            print(f"Install with: {dependencies[dep]}")
        return False
    
    return True

def clean_build():
    """Clean previous build artifacts"""
    print("\n🧹 Cleaning previous builds...")
    
    dirs_to_clean = ['build', 'dist', '__pycache__']
    files_to_clean = ['*.pyc']
    
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"Removed {dir_name}/")
    
    # Clean __pycache__ directories recursively
    for root, dirs, files in os.walk('.'):
        for dir_name in dirs:
            if dir_name == '__pycache__':
                shutil.rmtree(os.path.join(root, dir_name))
                print(f"Removed {os.path.join(root, dir_name)}")

def build_executable():
    """Build the executable using PyInstaller"""
    print("\n🔨 Building executable...")
    
    # Ensure the spec file exists
    if not os.path.exists('organiser.spec'):
        print("❌ organiser.spec not found!")
        return False
    
    # Run PyInstaller (try both methods for compatibility)
    commands = [
        "pyinstaller organiser.spec --clean --noconfirm",
        "python -m PyInstaller organiser.spec --clean --noconfirm"
    ]
    
    for command in commands:
        print(f"Trying: {command}")
        if run_command(command, "Building executable with PyInstaller"):
            return True
    
    return False

def create_installer():
    """Create Windows installer using Inno Setup"""
    print("\n📦 Creating Windows installer...")
    
    # Check if Inno Setup is available
    inno_paths = [
        r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe",
        r"C:\Program Files\Inno Setup 6\ISCC.exe",
        r"C:\Program Files (x86)\Inno Setup 5\ISCC.exe",
        r"C:\Program Files\Inno Setup 5\ISCC.exe"
    ]
    
    inno_exe = None
    for path in inno_paths:
        if os.path.exists(path):
            inno_exe = path
            break
    
    if not inno_exe:
        print("⚠️  Inno Setup not found. Skipping installer creation.")
        print("You can still use the executable from the dist/ folder.")
        return True
    
    if not os.path.exists('installer.iss'):
        print("❌ installer.iss not found!")
        return False
    
    command = f'"{inno_exe}" installer.iss'
    return run_command(command, "Creating Windows installer")

def main():
    """Main build process"""
    print("🚀 Organiser App Build Script")
    print("=" * 50)
    
    # Change to script directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Clean previous builds
    clean_build()
    
    # Build executable
    if not build_executable():
        print("\n❌ Build failed!")
        sys.exit(1)
    
    # Create installer
    create_installer()
    
    print("\n" + "=" * 50)
    print("🎉 Build completed successfully!")
    print("=" * 50)
    print("\n📁 Output files:")
    
    if os.path.exists('dist'):
        print("  • Executable: dist/Organiser App/")
    
    if os.path.exists('Output'):
        for file in os.listdir('Output'):
            if file.endswith('.exe'):
                print(f"  • Installer: Output/{file}")
    
    print("\n✨ Your Organiser App application is ready!")

if __name__ == "__main__":
    main()
