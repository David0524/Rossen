"""Contact sheet of YouTube storyboard frames (the scrub-bar previews), labeled by time.
Usage: YOUTUBE_COOKIES_FILE=... python3 tools/storyboard_sheet.py VIDEO_ID out.png [sb0]
Video streams are blocked from cloud containers; storyboards are not, so this is how to check visuals."""
import sys,json,urllib.request,io
from yt_dlp import YoutubeDL
from PIL import Image
vid=sys.argv[1]; out=sys.argv[2]; fmt=sys.argv[3] if len(sys.argv)>3 else 'sb0'
o={'quiet':True,'no_warnings':True,'skip_download':True,'ignore_no_formats_error':True,'cookiefile':__import__('os').environ.get('YOUTUBE_COOKIES_FILE')}
with YoutubeDL(o) as y: info=y.extract_info('https://www.youtube.com/watch?v='+vid,download=False)
f=[x for x in info['formats'] if x['format_id']==fmt][0]
cols=f.get('columns'); rows=f.get('rows'); fps=f.get('fps')
sheets=[]
for fr in f['fragments']:
    url=fr.get('url') or (f.get('fragment_base_url','')+fr['path'])
    data=urllib.request.urlopen(url,timeout=30).read()
    sheets.append(Image.open(io.BytesIO(data)).convert('RGB'))
tw=f['width']; th=f['height']
tiles=[]
for s in sheets:
    for r in range(rows):
        for c in range(cols):
            box=(c*tw,r*th,(c+1)*tw,(r+1)*th)
            if box[2]<=s.width and box[3]<=s.height: tiles.append(s.crop(box))
dur=info.get('duration') or 0
step=dur/len(tiles) if tiles else 0
# keep up to 48 tiles evenly, label with time
from PIL import ImageDraw
n=len(tiles); keep=list(range(0,n,max(1,n//48)))[:48]
C=8; R=(len(keep)+C-1)//C
sheet=Image.new('RGB',(C*tw,R*(th+12)),'white'); d=ImageDraw.Draw(sheet)
for k,i in enumerate(keep):
    x=(k%C)*tw; yy=(k//C)*(th+12)
    sheet.paste(tiles[i],(x,yy+12)); t=i*step; d.text((x+2,yy),f"{int(t//60)}:{int(t%60):02d}",fill='black')
sheet.save(out); print(vid,len(tiles),'tiles',tw,th,'step',round(step,1),'s')
