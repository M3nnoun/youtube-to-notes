#!/usr/bin/env python3
"""Download a YouTube transcript, split by chapters, zip it.
Usage: python youtube_to_notes.py "<url>" --language English
"""
import argparse, os, re, shutil
import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi

def clean(name): return re.sub(r'[\\/*?:"<>|]', "", name).strip()[:80]
def ts(s):
    s=int(s); return f"{s//3600:02d}:{(s%3600)//60:02d}:{s%60:02d}"

def main():
    p=argparse.ArgumentParser(); p.add_argument("url"); p.add_argument("--language",default="English"); p.add_argument("--out",default=".")
    a=p.parse_args()
    with yt_dlp.YoutubeDL({'quiet':True}) as ydl:
        info=ydl.extract_info(a.url,download=False)
    title, vid, chapters = info['title'], info['id'], info.get('chapters')
    try:
        items=[{'start':x.start,'text':x.text} for x in YouTubeTranscriptApi().fetch(vid,languages=['en','en-US','en-GB'])]
    except Exception:
        items=YouTubeTranscriptApi.get_transcript(vid,languages=['en','en-US','en-GB'])
    folder=os.path.join(a.out,clean(title)); tdir=os.path.join(folder,"transcripts"); os.makedirs(tdir,exist_ok=True); os.makedirs(os.path.join(folder,"notes"),exist_ok=True)
    index=[f"# {title}",f"Source: {a.url}",f"Notes language: {a.language}",""]
    if chapters:
        for i,ch in enumerate(chapters,1):
            fn=f"{i:02d} - {clean(ch['title'])}.txt"
            rows=[x for x in items if ch['start_time']<=x['start']<ch['end_time']]
            with open(os.path.join(tdir,fn),"w",encoding="utf-8") as f:
                f.write(f"Chapter {i}: {ch['title']}\nTime: {ts(ch['start_time'])} - {ts(ch['end_time'])}\n{'-'*50}\n\n")
                for x in rows: f.write(f"[{ts(x['start'])}] {x['text']}\n")
            index.append(f"{i:02d}. [{ts(ch['start_time'])}] {ch['title']} -> {fn}"); print("Saved",fn)
    else:
        fn="00 - Full Transcript.txt"
        with open(os.path.join(tdir,fn),"w",encoding="utf-8") as f:
            f.write(f"{title}\n{'-'*50}\n\n")
            for x in items: f.write(f"[{ts(x['start'])}] {x['text']}\n")
        index.append(f"No chapters. Full transcript -> {fn}"); print("Saved",fn)
    open(os.path.join(tdir,"00 - INDEX.txt"),"w",encoding="utf-8").write("\n".join(index))
    shutil.make_archive(folder,'zip',root_dir=a.out,base_dir=os.path.basename(folder))
    print(f"Done: {folder}.zip")

if __name__=="__main__": main()
