import sys
sys.path.insert(0, r'D:\Master Exers\Big Data\Recomendation_System\scripts')
from generate_slides import text_width_pt
W=2.48*72-0.08*72
samples=[
'BPR · NeuMF · SASRec · LightGCN',
'11 CF: ItemKNN · BPR · MF · PMF · NMF · WMF · HPF · NeuMF · VAECF · UserKNN',
'SASRec+ · BERT4Rec · GRU4Rec · SeqKNN',
'Popular · ItemKNN · ALS · BPR · NMF · WARP · fsSLIM (45 cấu hình)',
]
for text in samples:
  for sz in (8.5,9,9.5,10):
    cur=0;lines=1
    for w in text.split(' '):
      ww=text_width_pt(w+' ',sz,False)
      if cur>0 and cur+ww>W: lines+=1;cur=ww
      else:cur+=ww
    print(sz,lines,round(lines*sz*1.215,1),text)
  print()
