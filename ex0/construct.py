# Check whether Python is running inside a virtual environment and print guidance.

import sys   # Access interpreter/runtime information (prefix, executable).
import os    # Handle path operations (extract environment folder name).
import site  # Retrieve Python site-packages installation paths.

# If these are equal, no venv is active (global/system interpreter).
if sys.prefix == sys.base_prefix:
    # Global environment status message.
    print("\nMATRIX STATUS: You're still plugged in\n")
    print(f"Current Python: {os.path.realpath(sys.executable)}")
    print("Virtual Environment: None detected")
    # Warning + setup instructions for creating/activating a virtual environment.
    print("\nWARNING: You're in the global environment!\n"
            "The machines can see everything you install.\n")
    print("To enter the construct, run:")
    print("python3 -m venv matrix_env\n"
          "source matrix_env/bin/activate\n" # zsh/bash activation
          "or\n"
          "source matrix_env/bin/activate.fish\n" # fish activation
          "if venv doesn't work for you, follow this instructions:\n"
          "pip install virtualenv\n"
          "run:\n"
          "virtualenv matrix_env\n"
          "source matrix_env/bin/activate\n"
          "\nThen run this program again."
          )
else:
    # Virtual environment status message.
    print("\nMATRIX STATUS: Welcome to the construct\n")
    print(f"Current Python: {os.path.realpath(sys.executable)}")
    print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
    print(f"Environment Path: {sys.prefix}")

    # Confirmation that package installs are isolated.
    print("\nSUCCESS: You're in an isolated environment!\n"
            "Safe to install packages without affecting\n"
            "the global system.\n"
          )

    # Show where pip-installed packages will go in this environment.
    print("Package installation path:")
    print(site.getsitepackages()[0])