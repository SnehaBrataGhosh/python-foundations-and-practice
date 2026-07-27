# Use platform module to print OS name and version.
# Step 1: Import platform module
import platform
# platform module provides info about OS, version, architecture, etc.

# Step 2: Get OS name and version
os_name = platform.system()
os_version = platform.version()

print(f"Operating System: {os_name}")
print(f"Version: {os_version}")

"""
📖 Paragraph Explanation:
1. platform.system() returns OS name (Windows, Linux, etc.)
2. platform.version() returns OS version
3. Useful for system-specific code or diagnostics.
"""
