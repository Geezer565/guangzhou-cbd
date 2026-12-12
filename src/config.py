from pathlib import Path
import os
work=Path(os.environ.get('GZ_BUILD','../build')).resolve()
work.mkdir(parents=True,exist_ok=True)
ffmpeg=os.environ.get('IMAGEIO_FFMPEG_EXE','ffmpeg')
if ffmpeg=='ffmpeg':
 try:
  from imageio_ffmpeg import get_ffmpeg_exe
  ffmpeg=get_ffmpeg_exe()
 except ImportError:pass
def read(f):return Path(f).read_text('utf-8-sig')
def edit(f,*pairs):
 s=read(f)
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 Path(f).write_text(s,'utf8')


