from pathlib import Path
import re
root=Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\References\Papers')
for num,pdf in [(1,'01_TOIS2022_DataLeakage_RS_OfflineEvaluation.txt'),(2,'02_TOIS2023_Reproducing_PopularityBias_EvaluationStrategies.txt'),(3,'03_RecSys2025_TimeToSplit.txt'),(4,'04_RecSys2026_ConvergentValidity_OfflineEvaluation.txt')]:
    p=root/pdf
    if not p.exists():
        print('MISSING',p); continue
    txt=p.read_text(encoding='utf-8',errors='replace')
    print('\n=== PAPER',num,'===')
    for pat in ['BPR','NeuMF','SASRec','LightGCN','ItemKNN','MostPopular','Popular','ALS','UserKNN','WMF','NMF','PMF','HPF','VAECF','GRU4Rec','BERT4Rec','SeqKNN','Kendall','SLI','per-user','runtime','time']:
        found=[m.start() for m in re.finditer(re.escape(pat),txt,re.I)]
        if found:
            print(pat, 'count', len(found))
            for pos in found[:2]:
                print(' ',re.sub(r'\s+',' ',txt[max(0,pos-130):pos+230]))

