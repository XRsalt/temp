import base64
import io
import logging
import os

import ddddocr
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Captcha Recognizer", version="1.0.0")

ocr = ddddocr.DdddOcr(show_ad=False)


class CaptchaRequest(BaseModel):
    image: str


class CaptchaResponse(BaseModel):
    code: str
    confidence: float | None = None


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/captcha/recognize", response_model=CaptchaResponse)
def recognize(req: CaptchaRequest):
    image_data = req.image
    if "," in image_data:
        image_data = image_data.split(",", 1)[1]

    try:
        img_bytes = base64.b64decode(image_data)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid base64 image data")

    if len(img_bytes) == 0:
        raise HTTPException(status_code=400, detail="Empty image data")

    try:
        result = ocr.classification(img_bytes)
    except Exception as e:
        logger.exception("OCR classification failed")
        raise HTTPException(status_code=500, detail=f"Recognition failed: {e}")

    return CaptchaResponse(code=result)


def main():
    port = int(os.environ.get("PORT", 5000))
    uvicorn.run(app, host="0.0.0.0", port=port)


if __name__ == "__main__":
    main()
