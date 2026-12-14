import sys, os
sys.path.insert(0, r'D:\Master Exers\Big Data\Recomendation_System\scripts')
from generate_slides import text_width_pt
col_w_pt = 2.48*72 - 0.06*72
samples = [
('BPR · NeuMF · SASRec · LightGCN', 9),
('11 CF: UserKNN(+means) · ItemKNN · BPR · MF · PMF · NMF · WMF · HPF · NeuMF · VAECF', 9),
('SASRec+ · BERT4Rec · GRU4Rec · SeqKNN', 9),
('14 nhóm: Popular · ItemKNN · ALS · BPR · NMF · fsSLIM…', 9),
]
for text,sz in samples:
    cur=0; lines=1
    for w in text.split():
        ww=text_width_pt(w+' ',sz,False)
        if cur>0 and cur+ww>col_w_pt:
            lines+=1; cur=ww
        else: cur+=ww
    print(lines, round(lines*sz*1.215,1), 'pt', text)

