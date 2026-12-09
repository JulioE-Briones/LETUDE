#!/bin/bash
# uso: render.sh carpeta archivo.html salida.pdf etiqueta
cd /home/user/LETUDE/propuestas/$1
/opt/pw-browsers/chromium-1243/chrome-linux64/chrome --headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf=$3 $2 2>/dev/null
pdfinfo $3 | grep -E "Pages|Page size"
S=/tmp/claude-0/-home-user-LETUDE/5c12a43c-7272-5065-b0ba-682f9a1fdc36/scratchpad/tres
rm -f $S/$4-*.png; pdftoppm -r 55 -png $3 $S/$4
python3 - "$S" "$4" <<'PY'
import sys,glob
from PIL import Image
S,t=sys.argv[1],sys.argv[2]
fs=sorted(glob.glob(f"{S}/{t}-*.png")); ims=[Image.open(f) for f in fs]
w,h=ims[0].size; cols=4; rows=(len(ims)+cols-1)//cols
out=Image.new('RGB',(w*cols,h*rows),'white')
for k,im in enumerate(ims): out.paste(im,((k%cols)*w,(k//cols)*h))
out.save(f"{S}/{t}-todas.png"); print(len(fs),"páginas")
PY
