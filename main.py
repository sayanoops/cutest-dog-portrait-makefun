from pathlib import Path
import os


source = Path(__file__).with_name('portrait.jpg')
output = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
output.mkdir(parents=True, exist_ok=True)
image = source.read_bytes()
if len(image) > 1_048_576 or not image.startswith(b'\xff\xd8\xff'):
    raise ValueError('portrait.jpg must be a JPEG under 1 MiB')
(output / 'entry.png').write_bytes(image)
