import sys,numpy as np,librosa
B=[(0,300),(300,1000),(1000,2500),(2500,4000),(4000,6000),(6000,8000),(8000,12000),(12000,22050)]
for f in sys.argv[1:]:
    y,sr=librosa.load(f,sr=44100); S=np.abs(librosa.stft(y,n_fft=4096))**2; fr=librosa.fft_frequencies(sr=sr,n_fft=4096)
    m=S.mean(1); t=m.sum()
    print(f'{f:24s}',' '.join(f'{10*np.log10(m[(fr>=a)&(fr<b)].sum()/t):5.0f}' for a,b in B))
