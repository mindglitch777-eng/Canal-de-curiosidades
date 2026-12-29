import sherpa_onnx,sys,subprocess,numpy as np,glob
d='/tmp/w/asr/sherpa-onnx-whisper-base/';g=lambda s:[f for f in glob.glob(d+'*'+s) if 'int8' in f][0]
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=g('encoder*.onnx'),decoder=g('decoder*.onnx'),tokens=glob.glob(d+'*tokens.txt')[0],language='es',num_threads=1)
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',sys.argv[1],'-ar','16000','-ac','1','-f','s16le','-']),np.int16)/32768.
for i in range(0,len(x),16000*15):
    s=r.create_stream();s.accept_waveform(16000,x[i:i+16000*15].astype(np.float32));r.decode_stream(s);print(s.result.text)
