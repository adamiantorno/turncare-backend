# Software Developed by and for Team Turncare of GENE 403/404 at the University of Waterloo 2023-2024

from bed import *

def main():
    bed = Bed()
    print(bed)
    print(bed.ser.digital)
    print(bed.ser.analog)
    b = bed.ser.digital + bed.ser.analog
    print(b)


if __name__ == "__main__":
    main()