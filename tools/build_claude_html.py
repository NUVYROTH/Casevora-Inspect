"""把 index.html 轉成 claude.ai 版要發布的檔案（去掉外層 <html><head><body>），並填入 claude.ai 版網址（自主稽核 QR 用）。

用法：python3 tools/build_claude_html.py 輸出路徑.html [claude.ai 版網址]
（不填網址時用正式版網址）
"""
import re
import sys

URL = sys.argv[2] if len(sys.argv) > 2 else 'https://claude.ai/artifact/LyD33BcGzozJwyHXEVQG77'
assert re.fullmatch(r'https://claude\.ai/artifact/[A-Za-z0-9]+', URL), URL

s = open('index.html', encoding='utf-8').read()
s = re.sub(r'^\s*<!DOCTYPE html>\s*<html[^>]*>\s*<head>\s*', '', s, flags=re.I)
s = re.sub(r'<meta charset="utf-8">\s*', '', s, count=1, flags=re.I)
s = re.sub(r'<meta name="viewport"[^>]*>\s*', '', s, count=1)
s = s.replace('</head>', '', 1)
s = re.sub(r'<body[^>]*>', '', s, count=1)
s = re.sub(r'</body>\s*</html>\s*$', '', s.strip())
assert s.count("const APP_URL = '';") == 1
s = s.replace("const APP_URL = '';", "const APP_URL = '%s';" % URL, 1)
open(sys.argv[1], 'w', encoding='utf-8').write(s)
