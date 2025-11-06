#!/usr/bin/env python3
import os
import sys

# Add your project directory to the Python path
path = '/home/yourusername/VotingSystem'
if path not in sys.path:
    sys.path.append(path)

from app_light import app as application

if __name__ == "__main__":
    application.run()