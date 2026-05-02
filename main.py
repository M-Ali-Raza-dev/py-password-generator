import argparse, secrets, string

def generate(length, use_symbols, use_digits, use_upper):
    pool = string.ascii_lowercase
    if use_upper:   pool += string.ascii_uppercase
    if use_digits:  pool += string.digits
    if use_symbols: pool += "!@#$%^&*()-_=+[]{};:,.?"
    return ''.join(secrets.choice(pool) for _ in range(length))

def main():
    p = argparse.ArgumentParser(description="Generate a strong random password.")
    p.add_argument('--length', type=int, default=16)
    p.add_argument('--count', type=int, default=1)
    p.add_argument('--symbols', action='store_true')
    p.add_argument('--no-digits', action='store_true')
    p.add_argument('--no-upper', action='store_true')
    args = p.parse_args()
    for _ in range(args.count):
        print(generate(args.length, args.symbols, not args.no_digits, not args.no_upper))

if __name__ == '__main__':
    main()