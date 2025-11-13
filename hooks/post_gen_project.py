#!/usr/bin/env python
"""
Post-generation hook for Django Advanced Template.

This script runs after the project is generated to:
1. Remove optional files based on user choices
2. Compile dependency files
3. Clean up template artifacts
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

print("🚀 Running post-generation hook...")
print(f"🔍 DEBUG: use_celery = '{{ cookiecutter.use_celery }}'")
print(f"🔍 DEBUG: use_sentry = '{{ cookiecutter.use_sentry }}'")

# Get project directory using pathlib for cross-platform compatibility
PROJECT_DIRECTORY = Path(os.path.realpath(os.path.curdir))
print(f"📁 Project directory: {PROJECT_DIRECTORY}")

def remove_file(filepath):
    """
    Removes a single file using pathlib for cross-platform compatibility.
    
    Args:
        filepath (str): The path to the file relative to the project root.
    """
    file_path = PROJECT_DIRECTORY / filepath
    try:
        if file_path.exists():
            file_path.unlink()
            print(f"    ✅ Removed file: {filepath}")
        else:
            print(f"    🤔 File not found, skipping: {filepath}")
    except Exception as e:
        print(f"    ❌ Error removing file {filepath}: {e}")

def remove_dir(dirpath):
    """
    Removes a directory and all its contents using pathlib.
    
    Args:
        dirpath (str): The path to the directory relative to the project root.
    """
    dir_path = PROJECT_DIRECTORY / dirpath
    try:
        if dir_path.exists() and dir_path.is_dir():
            shutil.rmtree(dir_path)
            print(f"    ✅ Removed directory: {dirpath}")
        else:
            print(f"    🤔 Directory not found, skipping: {dirpath}")
    except Exception as e:
        print(f"    ❌ Error removing directory {dirpath}: {e}")

def run_command(command, message, ignore_errors=False):
    """
    Executes a shell command with cross-platform compatibility.
    
    Args:
        command (list): The command to execute as a list of strings.
        message (str): The message to print before executing.
        ignore_errors (bool): Whether to ignore errors and continue.
    """
    print(f"🔧 {message}")
    try:
        result = subprocess.run(
            command, 
            check=True, 
            capture_output=True, 
            text=True,
            cwd=PROJECT_DIRECTORY
        )
        print(f"    ✅ Success: {message}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"    ❌ Error executing command: {' '.join(command)}")
        print(f"    📝 Output: {e.stdout}")
        print(f"    🚨 Error: {e.stderr}")
        if not ignore_errors:
            print("🛑 Stopping execution due to error.")
            sys.exit(1)
        return False
    except FileNotFoundError:
        print(f"    ❌ Command not found: {' '.join(command)}")
        if not ignore_errors:
            sys.exit(1)
        return False

# =============================================================================
# 1. CONDITIONAL FILE REMOVAL
# =============================================================================

print("\n📋 Checking optional components...")

# Remove Celery files if not needed
if '{{ cookiecutter.use_celery }}'.lower() in ['no', 'n', 'false']:
    print("\n🗑️  Celery disabled. Removing related files...")
    
    # Remove Celery scripts from scripts/ folder
    remove_file('scripts/celery-worker.sh')
    remove_file('scripts/celery-beat.sh')
    
    # Remove Celery configuration from src/
    remove_file('src/{{ cookiecutter.package_name }}/celery.py')
    
    print("    ✅ All Celery files removed successfully!")
else:
    print("    ✅ Celery enabled - keeping all files")

# Remove Sentry files if not needed
if '{{ cookiecutter.use_sentry }}'.lower() in ['no', 'n', 'false']:
    print("\n🗑️  Sentry disabled. Removing related configurations...")
    # Note: Sentry is usually just configuration in settings, not separate files
    # Add specific Sentry file removal logic here if you have separate Sentry files
    print("    ℹ️  Sentry removal logic can be added here if needed")
else:
    print("    ✅ Sentry enabled - keeping configurations")

# =============================================================================
# 2. DEPENDENCY COMPILATION
# =============================================================================

print("\n📦 Compiling dependency files...")

try:
    # Check if pip-tools is available
    pip_tools_available = run_command(
        [sys.executable, "-m", "pip", "show", "pip-tools"],
        "Checking for pip-tools...",
        ignore_errors=True
    )
    
    if not pip_tools_available:
        print("📥 Installing pip-tools...")
        run_command(
            [sys.executable, "-m", "pip", "install", "pip-tools"],
            "Installing pip-tools..."
        )
    
    # Compile requirements.txt
    requirements_in = PROJECT_DIRECTORY / "requirements.in"
    requirements_dev_in = PROJECT_DIRECTORY / "requirements-dev.in"
    
    if requirements_in.exists():
        run_command(
            [sys.executable, "-m", "piptools", "compile", "requirements.in"],
            "Compiling requirements.txt..."
        )
    else:
        print("    🤔 requirements.in not found, skipping compilation")
    
    if requirements_dev_in.exists():
        run_command(
            [sys.executable, "-m", "piptools", "compile", "requirements-dev.in"],
            "Compiling requirements-dev.txt..."
        )
    else:
        print("    🤔 requirements-dev.in not found, skipping compilation")

except Exception as e:
    print(f"⚠️  Warning: Dependency compilation failed: {e}")
    print("💡 You can run the compilation manually later with:")
    print("   pip install pip-tools")
    print("   pip-compile requirements.in")
    print("   pip-compile requirements-dev.in")

# =============================================================================
# 3. CLEANUP
# =============================================================================

print("\n🧹 Cleaning up template artifacts...")

# Remove the hooks directory from the final project
hooks_dir = PROJECT_DIRECTORY / "hooks"
if hooks_dir.exists():
    remove_dir("hooks")

# Remove any other template artifacts
template_artifacts = [
    "cookiecutter.json",  # If accidentally copied
    "{{cookiecutter.repo_name}}",  # Backup directories
]

for artifact in template_artifacts:
    remove_file(artifact)
    remove_dir(artifact)

# =============================================================================
# 4. GIT INITIALIZATION
# =============================================================================

print("\n🔧 Optional: Setting up Git repository...")

def setup_git():
    """Initialize Git repo if it doesn't exist."""
    if Path(".git").exists():
        print("    ℹ️  Git repository already exists - skipping git init")
    else:
        print("    🔧 Initializing Git repository...")
        run_command(["git", "init"], "Initialize Git repository", ignore_errors=True)

# Run the setup
setup_git()

# =============================================================================
# 5. COMPLETION MESSAGE
# =============================================================================

print("\n" + "="*60)
print("🎉 Project '{{ cookiecutter.project_name }}' generated successfully!")
print("="*60)
print("\n📋 Next steps:")
print("1. cd {{ cookiecutter.repo_name }}")
print("2. Review and customize .env file")
print("3. Run: make setup")
print("4. Visit: http://127.0.0.1:{{ cookiecutter.docker_web_port }}/api/docs/")
print("\n📚 Documentation:")
print("• README.md - Project overview")
print("• docs/DOCKER.md - Docker setup guide") 
print("• docs/VSCODE_SETUP.md - VS Code configuration")
print("• docs/WSL2_OPTIMIZATION.md - Performance optimization")
print("\n🚀 Happy coding!")
