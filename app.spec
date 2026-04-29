# PyInstaller Configuration

# This file contains configuration settings for PyInstaller to create a standalone executable

[general]
# Name of the application
name = "AI Translation System"
# Version of the application
version = "1.0"

[paths]
# Directory containing the source code
source = "src"
# Output directory for the executable
output = "dist"

[options]
# List of files to include in the build
includes = ["*.py", "*.png"]
# List of files to exclude from the build
exclude = ["tests/*"]

[build]
# Whether to build a single executable
onefile = true
# Settings for the icon of the executable
icon = "assets/icon.ico"
