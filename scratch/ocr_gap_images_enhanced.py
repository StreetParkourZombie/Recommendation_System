from rapidocr_onnxruntime import RapidOCR
from PIL import Image, ImageEnhance, ImageFilter, ImageOps
from pathlib import Path
import cv2, numpy as np
ocr=RapidOCR()
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\scratch')
files=[str(p/f) for f in ['slide8_img_6.png','slide8_img_8.png','slide8_img_10.png','slide8_img_12.png',
       r'C:\Users\PC\.gemini\antigravity\brain\8058c244-8a06-4f08-8d90-277b2a492113\.user_uploaded\media_1795751489362_7af5dd7b.png']]
for f in files:
    path=Path(f)
    im=Image.open(path).convert('L')
    im=ImageOps.autocontrast(im)
    im=im.resize((im.width*5, im.height*5), Image.Resampling.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(1.8)
    im=im.filter(ImageFilter.UnsharpMask(radius=1.5,percent=180,threshold=2))
    arr=np.array(im)
    _,th=cv2.threshold(arr,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
    out=p/('ocr_pre_'+path.name)
    Image.fromarray(th).save(out)
    print('===',path.name,im.size,'===')
    for img,name in [(np.array(im),'gray'),(th,'otsu')]:
        res,_=ocr(img)
        print('--',name)
        if res:
            for item in res:
                print(item[1])
