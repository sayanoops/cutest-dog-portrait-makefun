from pathlib import Path
import os


source = Path(__file__).with_name('portrait.jpg')
output = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
output.mkdir(parents=True, exist_ok=True)
(output / 'entry.png').write_bytes(source.read_bytes())
