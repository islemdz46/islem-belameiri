import onnxruntime as ort,numpy as np,subprocess,os
W,H=720,1280
o=ort.SessionOptions();o.intra_op_num_threads=4
s=ort.InferenceSession("rvm.onnx",o,providers=["CPUExecutionProvider"])
p=subprocess.Popen("ffmpeg -v error -i in.mp4 -f rawvideo -pix_fmt rgb24 -".split(),stdout=subprocess.PIPE)
q=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt gray -s {W}x{H} -r 30 -i - -c:v ffv1 mask.mkv".split(),stdin=subprocess.PIPE)
cuts={75,175,393,551,645,944}
z=lambda:[np.zeros((1,1,1,1),np.float32)]*4
r=z();n=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3:break
    x=(np.frombuffer(b,np.uint8).reshape(1,H,W,3).transpose(0,3,1,2)/255).astype(np.float32)
    if n in cuts:r=z()
    k=2 if (n==0 or n in cuts) else 1
    for _ in range(k*2 if k>1 else 1):
        f,a,*r=s.run(None,dict(src=x,r1i=r[0],r2i=r[1],r3i=r[2],r4i=r[3],downsample_ratio=np.array([.35],np.float32)))
    q.stdin.write((a[0,0]*255).clip(0,255).astype(np.uint8).tobytes());n+=1
q.stdin.close();q.wait();print(n)
