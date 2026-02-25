#!/usr/bin/env python3

from collections import Counter

def find_duplicate_lines(filename):
    """Find and display duplicate lines in a file."""
    with open(filename, 'r') as f:
        lines = [line.rstrip('\n') for line in f.readlines()]
    
    # Count occurrences of each line
    line_counts = Counter(lines)
    
    # Find duplicates
    duplicates = {line: count for line, count in line_counts.items() if count > 1}
    
    if duplicates:
        print(f"Found {len(duplicates)} duplicate line(s):\n")
        for line, count in sorted(duplicates.items(), key=lambda x: x[1], reverse=True):
            print(f"'{line}' appears {count} times")
    else:
        print("No duplicate lines found.")

if __name__ == "__main__":
    find_duplicate_lines('test.txt')
