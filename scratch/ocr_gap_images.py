from rapidocr_onnxruntime import RapidOCR
from pathlib import Path
ocr=RapidOCR()
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\scratch')
for f in ['slide8_img_6.png','slide8_img_8.png','slide8_img_10.png','slide8_img_12.png']:
    res,_=ocr(str(p/f))
    print('===',f,'===')
    if res:
        for item in res:
            print(item[1])

