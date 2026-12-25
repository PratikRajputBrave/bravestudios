import json
from pathlib import Path
root=Path(__file__).resolve().parent
data={k:json.loads((root/'data'/f'{k}.json').read_text()) for k in ('projects','team')}
(root/'js'/'fallback-data.js').write_text('window.BRAVE_DATA = '+json.dumps(data,ensure_ascii=False)+';\n',encoding='utf8')
