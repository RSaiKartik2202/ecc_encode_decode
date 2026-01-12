"""
ECC Message-to-Point Encoding and Decoding

Implements a grouped message mapping scheme for elliptic curve cryptography
supporting lossless encoding and decoding of arbitrary data and files.
"""

from ecpy.curves import Curve, Point, ECPyException
import argparse
import os

DEFAULT_CURVE = 'secp192r1'
DEFAULT_M = 5
DEFAULT_N = 8

def encode_msg(msg: str, curve_name = DEFAULT_CURVE , M = DEFAULT_M, N = DEFAULT_N):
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


def decode_points(points, M = DEFAULT_M, N = DEFAULT_N):
    decoded_chars = []

    for P in points:
        X = P.x

        # Convert X to binary (no '0b')
        bit_str = bin(X)[2:]

        # Ensure length is multiple of 8 (pad left if needed)
        total_bits = M * 8 + N
        bit_str = bit_str.zfill(total_bits)

        # Remove last N bits
        msg_bits = bit_str[:-N]

        # Split into M bytes
        for i in range(0, len(msg_bits), 8):
            byte = msg_bits[i:i+8]
            decoded_chars.append(chr(int(byte, 2)))

    # Join and strip padding null bytes
    return ''.join(decoded_chars).rstrip('\x00')

def read_file_bytes(filename):
    with open(filename, 'rb') as f:
        return f.read()

def write_file_bytes(filename, data: bytes):
    with open(filename, 'wb') as f:
        f.write(data)


def encode_bytes(data: bytes, curve_name = DEFAULT_CURVE, M = DEFAULT_M, N = DEFAULT_N):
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
        while offset < curve.field:
            X_candidate = (X + offset) % curve.field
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


def decode_points_to_bytes(points, M=DEFAULT_M, N=DEFAULT_N):
    output = bytearray()

    for P in points:
        X = P.x
        bit_str = bin(X)[2:].zfill(M * 8 + N)
        msg_bits = bit_str[:-N]

        for i in range(0, len(msg_bits), 8):
            byte = msg_bits[i:i+8]
            output.append(int(byte, 2))

    return bytes(output).rstrip(b'\x00')




def main():
    parser = argparse.ArgumentParser(
        description="ECC message-to-point encode-decode for arbitrary files"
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


    # msg = "ENCODE DECODE TEST"

    # points = encode_msg(msg)
    # decoded = decode_points(points)

    # print("Original:", msg)
    # print("Decoded :", decoded)
    # assert decoded == msg


if __name__ == "__main__":
    main()