# main.py - CLI with argparse and file I/O for Caesar cipher
import argparse
import sys
from pathlib import Path
from caesar import caesar_encrypt, caesar_decrypt, brute_force_caesar

def read_input_text(input_path=None, inline_text=None):
    if inline_text is not None:
        return inline_text
    if input_path is None:
        raise ValueError('Either input_path or inline_text must be provided.')
    p = Path(input_path)
    if not p.exists():
        raise FileNotFoundError(f'Input file not found: {input_path}')
    return p.read_text(encoding='utf-8')

def write_output_text(output_path, text):
    if output_path is None:
        print(text)
    else:
        Path(output_path).write_text(text, encoding='utf-8')
        print(f'Wrote output to: {output_path}')

def do_encrypt(args):
    text = read_input_text(args.input, args.text)
    out = caesar_encrypt(text, args.shift)
    write_output_text(args.output, out)

def do_decrypt(args):
    text = read_input_text(args.input, args.text)
    out = caesar_decrypt(text, args.shift)
    write_output_text(args.output, out)

def do_brute(args):
    text = read_input_text(args.input, args.text)
    candidates = brute_force_caesar(text)
    lines = [f'shift={s:02d}: {pt}' for s, pt in candidates]
    out = '\n'.join(lines)
    write_output_text(args.output, out)

def build_parser():
    parser = argparse.ArgumentParser(description='Caesar cipher CLI with file I/O')
    sub = parser.add_subparsers(dest='command', required=True)

    # Encrypt parser
    p_enc = sub.add_parser('encrypt', help='Encrypt input text/file')
    p_enc.add_argument('-s', '--shift', type=int, default=3, help='shift value (default: 3)')
    g1 = p_enc.add_mutually_exclusive_group(required=True)
    g1.add_argument('-i', '--input', help='input file path (text)')
    g1.add_argument('-t', '--text', help='inline text to encrypt')
    p_enc.add_argument('-o', '--output', help='output file path (if omitted, prints to stdout)')

    # Decrypt parser
    p_dec = sub.add_parser('decrypt', help='Decrypt input text/file (requires shift)')
    p_dec.add_argument('-s', '--shift', type=int, default=3, help='shift value (default: 3)')
    g2 = p_dec.add_mutually_exclusive_group(required=True)
    g2.add_argument('-i', '--input', help='input file path (text)')
    g2.add_argument('-t', '--text', help='inline text to decrypt')
    p_dec.add_argument('-o', '--output', help='output file path (if omitted, prints to stdout)')

    # Brute-force parser
    p_brute = sub.add_parser('brute', help='Brute-force all shifts for given ciphertext')
    g3 = p_brute.add_mutually_exclusive_group(required=True)
    g3.add_argument('-i', '--input', help='input file path (ciphertext)')
    g3.add_argument('-t', '--text', help='inline ciphertext to brute-force')
    p_brute.add_argument('-o', '--output', help='output file path to save all candidates (if omitted, prints to stdout)')

    return parser

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == 'encrypt':
            do_encrypt(args)
        elif args.command == 'decrypt':
            do_decrypt(args)
        elif args.command == 'brute':
            do_brute(args)
    except Exception as e:
        print('Error:', e, file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
