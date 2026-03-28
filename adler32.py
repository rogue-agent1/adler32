#!/usr/bin/env python3
"""adler32 - Adler-32 checksum calculator."""
import argparse, sys

def adler32(data: bytes) -> int:
    MOD = 65521
    a, b = 1, 0
    for byte in data:
        a = (a + byte) % MOD
        b = (b + a) % MOD
    return (b << 16) | a

def main():
    p = argparse.ArgumentParser(description="Adler-32 checksum")
    p.add_argument("input", nargs="?")
    p.add_argument("-s", "--string")
    args = p.parse_args()
    if args.string: data = args.string.encode()
    elif args.input: data = open(args.input, "rb").read()
    else: data = sys.stdin.buffer.read()
    print(f"0x{adler32(data):08X}")

if __name__ == "__main__":
    main()
