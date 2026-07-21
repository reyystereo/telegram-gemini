import platform
import sys


def run():

    print("\nSystem")

    print("-" * 40)

    print("Python :", sys.version.split()[0])

    print("OS     :", platform.system())

    print("Kernel :", platform.release())
