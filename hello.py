import requests
import sys
import os

def main():
    print("Hola Mundo desde python.exe")
    print("requests version:", requests.__version__)
    print("Python version:", sys.version)
    print("OS:", os.name)


if __name__ == "__main__":
    main()
