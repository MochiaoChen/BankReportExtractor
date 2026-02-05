import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from bank_extractor.main import main

if __name__ == "__main__":
    main()
