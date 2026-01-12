from ecpy.curves import Curve, Point, ECPyException
import argparse
import os

def encode_msg(msg: str, curve_name = 'secp192r1' , M = 5, N = 8):
    curve = Curve.get_curve(curve_name)
    if(M > (curve.size - N) // 8):
        raise ValueError("M is too large for the curve size with given N")
    points = []
    ind=0
    while ind < len(msg):
        bits = []
        for _ in range(M):
            if ind < len(msg):
                bits.append(format(ord(msg[ind]), '08b'))
                ind+=1
            else:
                bits.append('00000000')
        bits.append('0'*N)
        # print(bits)
        bit_str = ''.join(bits)
        # print(bit_str)
        X = int(bit_str, 2)

        offset=0
        while True:
            X_candidate = X + offset
            Y = curve.y_recover(X_candidate)
            if Y is not None:
                try:
                    P = Point(X_candidate, Y, curve)
                    points.append(P)
                    break
                except ECPyException:
                    pass
            offset += 1
    
    return points


def decode_points(points, M = 5, N = 8):
    return

def read_file_bytes(filename):
    with open(filename, 'rb') as f:
        return f.read()

def write_file_bytes(filename, data: bytes):
    with open(filename, 'wb') as f:
        f.write(data)


def encode_bytes(data: bytes, curve_name = 'secp192r1', M = 5, N = 8):
    curve = Curve.get_curve(curve_name)
    points = []
    ind = 0

    while ind < len(data):
        bits = []

        for _ in range(M):
            if ind < len(data):
                bits.append(format(data[ind], '08b'))
                ind += 1
            else:
                bits.append('00000000')

        bits.append('0' * N)
        X = int(''.join(bits), 2)

        offset = 0
        while True:
            X_candidate = (X + offset)
            Y = curve.y_recover(X_candidate)
            if Y is not None:
                try:
                    P = Point(X_candidate, Y, curve)
                    points.append(P)
                    break
                except ECPyException:
                    pass
            offset += 1

    return points


def decode_points_to_bytes(points, M=5, N=8):
    return




def main():
    parser = argparse.ArgumentParser(
        description="Koblitz based encode-decode for any file"
    )
    parser.add_argument("file", help="Input file to encode and decode")
    args = parser.parse_args()

    input_file = args.file

    name, ext = os.path.splitext(input_file)
    output_file = f"{name}_decoded{ext}"

    original_bytes = read_file_bytes(input_file)

    points = encode_bytes(original_bytes)
    decoded_bytes = decode_points_to_bytes(points)

    write_file_bytes(output_file, decoded_bytes)

    assert original_bytes == decoded_bytes
    print("File encode/decode successful!")


    # msg = "ENCODE DECODE TEST MESSAGE"

    # points = encode_msg(msg)
    # decoded = decode_points(points)

    # print("Original:", msg)
    # print("Decoded :", decoded)
    # assert decoded == msg


if __name__ == "__main__":
    main()