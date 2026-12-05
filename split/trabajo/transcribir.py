import sys, json, os, glob
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4)
for w in sorted(glob.glob(sys.argv[1]+"/*.wav")):
    out = sys.argv[2]+"/"+os.path.basename(w)[:-4]+".json"
    if os.path.exists(out): continue
    import soundfile as sf; a,_sr = sf.read(w, dtype="float32"); segs,_ = m.transcribe(a, language="es", word_timestamps=True, vad_filter=False)
    S=[{"start":s.start,"end":s.end,"text":s.text,"words":[{"w":x.word,"s":x.start,"e":x.end} for x in s.words]} for s in segs]
    json.dump(S, open(out,"w"), ensure_ascii=False, indent=1)
    print(os.path.basename(w), flush=True)
