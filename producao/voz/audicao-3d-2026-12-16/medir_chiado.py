import sys,numpy as np,librosa
for f in sys.argv[1:]:
    y,sr=librosa.load(f,sr=44100)
    S=np.abs(librosa.stft(y,n_fft=2048,hop_length=512))**2
    fr=librosa.fft_frequencies(sr=sr,n_fft=2048)
    rms=np.sqrt(S.mean(0)); q=np.percentile(rms,10)
    pausa=rms<=q*1.5
    piso=10*np.log10(S[:,pausa].mean()+1e-12)-10*np.log10(S.mean()+1e-12)
    alto=S[fr>6000].sum()/S.sum()
    flat=librosa.feature.spectral_flatness(S=S)[0]
    print(f'{f:28s} piso nas pausas {piso:6.1f} dB | energia >6 kHz {100*alto:5.2f}% | planura na fala {np.median(flat[~pausa]):.4f}')
