# ECC Encode–Decode using Message-to-Point Mapping

This project implements a lossless encoding and decoding scheme for elliptic curve cryptography (ECC) based on a grouped message-to-point mapping approach inspired by the mapping schemes discussed in the referenced research paper.

The implementation demonstrates how arbitrary data (strings or files) can be mapped to valid elliptic curve points and reconstructed exactly back to the original data.

## 📌 Features

- Encodes text data into elliptic curve points
- Encodes any file type (binary-safe)
- Fully reversible (decoded data matches original data exactly)
- Uses ECPy only for elliptic curve arithmetic
- Message mapping and reverse mapping implemented from scratch

### Install dependencies:

```bash
pip install ecpy
```

## Usage (File Encode–Decode)

Run the program by providing a file name:

```bash
python3 encode_decode_data.py input_file.ext
```

This will:

- Encode the file internally into elliptic curve points
- Decode it back automatically
- Write the recovered file as:

```bash
input_file_decoded.ext
```

### ⚙️ Parameters

- curve_name = 'secp192r1' → elliptic curve used for encoding
- `M = 5` → number of bytes grouped per block (default value)
- `N = 8` → number of appended zero bits (default value)

The values of `M` and `N` are configurable, subject to the constraint imposed by the chosen elliptic curve size.

### 🔐 Curve Selection

The default curve used in this implementation is `secp192r1`.  
Any elliptic curve supported by ECPy can be used by changing the `curve_name` parameter, provided the chosen values of `M` and `N` satisfy the curve size constraint.

## 📚 Reference

This implementation is inspired by the message mapping and reverse mapping schemes described in:

- Sengupta, I., & Ray, B. (2016). _Message mapping and reverse mapping in elliptic curve cryptosystem_.  
  **Security and Communication Networks**, Wiley.
