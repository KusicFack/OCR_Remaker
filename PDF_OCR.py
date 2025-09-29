from paddleocr import PaddleOCR
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import fitz

input_path = "./test2.pdf"
pdf_doc = fitz.open(input_path)
page_size = (pdf_doc[0].rect.width, pdf_doc[0].rect.height)

pdfmetrics.registerFont(TTFont('SimSun', 'SimSun.ttf'))
output_path = "output/result2.pdf"
c = canvas.Canvas(output_path, pagesize=page_size)

ocr = PaddleOCR(device="gpu",
                doc_orientation_classify_model_name="PP-LCNet_x1_0_doc_ori",
                doc_orientation_classify_model_dir=".paddlex/official_models/PP-LCNet_x1_0_doc_ori",
                doc_unwarping_model_name="UVDoc",
                doc_unwarping_model_dir=".paddlex/official_models/UVDoc",
                text_detection_model_name="PP-OCRv5_server_det",
                text_detection_model_dir=".paddlex/official_models/PP-OCRv5_server_det",
                textline_orientation_model_name="PP-LCNet_x1_0_textline_ori",
                textline_orientation_model_dir=".paddlex/official_models/PP-LCNet_x1_0_textline_ori",
                text_recognition_model_name="PP-OCRv5_server_rec",
                text_recognition_model_dir=".paddlex/official_models/PP-OCRv5_server_rec",
                use_doc_orientation_classify=False,  # 是否加载并使用文档方向分类模块
                use_doc_unwarping=True, # 是否加载并使用文本图像矫正模块
                use_textline_orientation=False, # 是否加载并使用文本行方向模块                
                )

res = ocr.predict_iter(input=input_path)
for i in res:
    c.setFont("SimSun", 10)
    texts=i["rec_texts"]
    pos=i["rec_polys"]
    for m in range(len(texts)):
        c.drawString(pos[m][3][0]/2, page_size[1]-pos[m][3][1]/2, texts[m])
    c.showPage()

c.save()