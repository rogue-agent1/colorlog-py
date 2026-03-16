#!/usr/bin/env python3
"""colorlog - Colorize log file output."""
import sys, re, argparse

COLORS = {
    'red': '\033[31m', 'green': '\033[32m', 'yellow': '\033[33m',
    'blue': '\033[34m', 'magenta': '\033[35m', 'cyan': '\033[36m',
    'white': '\033[37m', 'bold': '\033[1m', 'dim': '\033[2m',
    'reset': '\033[0m', 'bg_red': '\033[41m',
}

LEVEL_COLORS = {
    'TRACE': 'dim', 'DEBUG': 'cyan', 'INFO': 'green',
    'WARN': 'yellow', 'WARNING': 'yellow', 'ERROR': 'red',
    'FATAL': 'bg_red', 'CRITICAL': 'bg_red', 'PANIC': 'bg_red',
}

def colorize_line(line, highlight=None):
    # Colorize log levels
    for level, color in LEVEL_COLORS.items():
        if re.search(rf'\b{level}\b', line, re.I):
            line = re.sub(rf'\b({level})\b', f"{COLORS[color]}\\1{COLORS['reset']}", line, flags=re.I)
            break
    
    # Colorize timestamps
    line = re.sub(r'(\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2})', f"{COLORS['dim']}\\1{COLORS['reset']}", line)
    
    # Colorize IPs
    line = re.sub(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', f"{COLORS['cyan']}\\1{COLORS['reset']}", line)
    
    # Colorize URLs
    line = re.sub(r'(https?://\S+)', f"{COLORS['blue']}\\1{COLORS['reset']}", line)
    
    # Colorize numbers
    line = re.sub(r'\b(\d+(?:\.\d+)?)\b', f"{COLORS['magenta']}\\1{COLORS['reset']}", line)
    
    # Custom highlight
    if highlight:
        line = re.sub(f'({highlight})', f"{COLORS['bold']}{COLORS['yellow']}\\1{COLORS['reset']}", line, flags=re.I)
    
    return line

def main():
    p = argparse.ArgumentParser(description='Colorize log output')
    p.add_argument('file', nargs='?', help='Log file (stdin if omitted)')
    p.add_argument('-f', '--follow', action='store_true', help='Follow file (like tail -f)')
    p.add_argument('-H', '--highlight', help='Highlight pattern')
    p.add_argument('--no-numbers', action='store_true')
    args = p.parse_args()

    if args.file and args.follow:
        import time
        with open(args.file) as f:
            f.seek(0, 2)
            while True:
                line = f.readline()
                if line:
                    sys.stdout.write(colorize_line(line, args.highlight))
                else:
                    time.sleep(0.1)
    elif args.file:
        with open(args.file) as f:
            for line in f:
                sys.stdout.write(colorize_line(line, args.highlight))
    else:
        for line in sys.stdin:
            sys.stdout.write(colorize_line(line, args.highlight))

if __name__ == '__main__':
    main()
