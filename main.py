import argparse
import os
import sys

def main():
    parser = argparse.ArgumentParser(description='CLI dastur')
    parser.add_argument('-n', '--name', help='Ismingiz', required=True)
    parser.add_argument('-a', '--age', help='Yoshingiz', type=int, required=True)
    parser.add_argument('-c', '--city', help='Shahringiz')
    args = parser.parse_args()
    print(f'Salom, {args.name}! Siz {args.age} yoshdasiz.')
    if args.city:
        print(f'Siz {args.city} shahridan ekansiz.')

def foo():
    parser = argparse.ArgumentParser(description='Foo dastur')
    parser.add_argument('-f', '--foo', help='Foo parametri', required=True)
    args = parser.parse_args()
    print(f'Foo: {args.foo}')

def bar():
    parser = argparse.ArgumentParser(description='Bar dastur')
    parser.add_argument('-b', '--bar', help='Bar parametri', required=True)
    args = parser.parse_args()
    print(f'Bar: {args.bar}')

if __name__ == '__main__':
    main()
    foo()
    bar()

def create_parser():
    parser = argparse.ArgumentParser(description='CLI dastur')
    subparsers = parser.add_subparsers(dest='command')
    parser_main = subparsers.add_parser('main')
    parser_main.add_argument('-n', '--name', help='Ismingiz', required=True)
    parser_main.add_argument('-a', '--age', help='Yoshingiz', type=int, required=True)
    parser_main.add_argument('-c', '--city', help='Shahringiz')
    parser_foo = subparsers.add_parser('foo')
    parser_foo.add_argument('-f', '--foo', help='Foo parametri', required=True)
    parser_bar = subparsers.add_parser('bar')
    parser_bar.add_argument('-b', '--bar', help='Bar parametri', required=True)
    return parser

def run():
    parser = create_parser()
    args = parser.parse_args()
    if args.command == 'main':
        print(f'Salom, {args.name}! Siz {args.age} yoshdasiz.')
        if args.city:
            print(f'Siz {args.city} shahridan ekansiz.')
    elif args.command == 'foo':
        print(f'Foo: {args.foo}')
    elif args.command == 'bar':
        print(f'Bar: {args.bar}')

if __name__ == '__main__':
    run()