import json,os,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
K=[l.split('=',1)[1].strip().strip('"') for l in open(os.path.expanduser('~/.config/secrets/elevenlabs.env')) if '=' in l and 'KEY' in l.upper()][0]
S={
'bone':("A single sharp, sickening bone snap, a human hip bone breaking with a loud crack, close and dry, no music",1.2),
'collapse_sofa':("A drunk man's body slumps heavily onto a couch, dull soft thud, cushions compress",1.5),
'pills':("Plastic pill bottle shaken, pills rattling inside, close up",1.5),
'stumble':("Unsteady shuffling footsteps on a wooden floor at night, a man stumbles and loses balance",2.0),
'cell':("A heavy steel prison cell door slams shut with a loud metallic clang and echo",2.5),
'hell':("Deep ominous dark rumbling boom from below, hellish low drone swelling, horror",3.0),
'neck':("Stiff neck joints cracking, several close-up crunchy joint pops of the spine and neck",1.5),
'heart2':("Two slow, very heavy, deep human heartbeats, ominous, close",2.0),
'tick':("A loud mechanical wall clock ticking seconds in a silent dark bedroom",3.0),
'stroke':("Loud pounding heartbeat with whooshing blood rushing in the ears, then a sudden loud high-pitched ear ringing tone",2.5),
'fall':("A human body collapses and falls hard onto a hard hospital floor, heavy thud",1.5),
'wheelchair':("Hospital wheelchair wheels rolling and squeaking slowly on a linoleum corridor",2.5),
'monitor':("Hospital patient heart monitor beeping slowly with a ventilator breathing in a quiet room",3.0),
'flatline':("Hospital heart monitor flatline, a single continuous long ECG beep tone",2.5),
'snore':("A middle-aged man loudly snoring in bed, two deep rattling snores",3.0),
'creak':("Loud creaking wooden bed and squeaky mattress springs as a man rolls over in bed, blanket rustling, close up",2.0),
'wife_sigh':("A tired woman sighs softly in bed, annoyed, waking up at night",1.5),
'man_sigh':("A deep, heavy, exhausted sigh of a middle-aged man",2.0),
}
def go(k):
    out=f'{k}.mp3'
    if os.path.exists(out) and os.path.getsize(out)>2000: return k,'cached'
    t,d=S[k]
    req=urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation',data=json.dumps({'text':t,'duration_seconds':d,'prompt_influence':0.6}).encode(),headers={'xi-api-key':K,'Content-Type':'application/json'})
    try:
        b=urllib.request.urlopen(req,timeout=120).read(); open(out,'wb').write(b); return k,len(b)
    except Exception as e: return k,'ERR '+str(e)[:200]
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(go,S): print(r)
json.dump(S,open('prompts.json','w'),ensure_ascii=False,indent=0)
