"""
Proud Cat, Obvious Crime Scene

This script copies the illustration asset entry.jpg to the output directory specified by the environment variable MAKEFUN_OUTPUT_DIR.
The source image is a smug orange cat sitting proudly in a warm kitchen, leaf on its head, one muddy paw raised, muddy paw‑print trail leading to an overturned terracotta flowerpot with spilled soil and a spilled coffee cup – pretending nothing happened.
It copies the file byte‑for‑byte, producing entry.png in the output directory.
"""

import os
import shutil
import sys

# Resolve source and destination
source_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'entry.jpg')
output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
output_path = os.path.join(output_dir, 'entry.png')

# Check asset existence
if not os.path.isfile(source_path):
    sys.stderr.write(f'Error: asset "{source_path}" not found.\n')
    sys.exit(1)

# Ensure output directory exists
os.makedirs(output_dir, exist_ok=True)

# Verify asset size and header
if os.path.getsize(source_path) != 378493:
    sys.stderr.write(f'Error: asset "{source_path}" has unexpected size.\n')
    sys.exit(1)
with open(source_path, 'rb') as f:
    header = f.read(2)
if header != b'\xff\xd8':
    sys.stderr.write(f'Error: asset "{source_path}" has unexpected header.\n')
    sys.exit(1)
# Copy file
shutil.copyfile(source_path, output_path)

print(f'Copied {source_path} to {output_path}')
