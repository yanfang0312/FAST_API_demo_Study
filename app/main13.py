# FastAPI文件上传
# pip install aiofiles
from http.client import HTTPException
from pathlib import Path

from fastapi import FastAPI, File, UploadFile, HTTPException, Form
import aiofiles

app = FastAPI()

@app.post("/upload1/")
def upload_file1(file: bytes = File(...)):
    with open('./data/image.JPG', 'wb') as f:
        f.write(file)
    return {'msg': '上传成功'}

@app.post("/upload2/")
async def upload_file2(file: UploadFile):
    async with aiofiles.open(f'./data/{file.filename}', 'wb') as f:
        # chunk = await file.read(1024*1024)
        # while chunk:
        #     await f.write(chunk)
        #     chunk = await file.read(1024*1024)
        while chunk := await file.read(1024*1024):
            await f.write(chunk)
    return {'msg': '上传成功'}



@app.post("/batch_upload/")
def batch_upload(files: list[UploadFile] = File(...)):
    """批量上传文件"""
    return{"count": len(files), "names": [f.filename for f in files]}

#限制上传格式
allowed_extensions = ['.jpg', '.jpeg', '.gif']

@app.post("/upload-image/")
def upload_image(file: UploadFile):
    """限制上传格式"""
    #验证文件格式
    ext = Path(file.filename).suffix.lower()
    if ext not in allowed_extensions:
        raise HTTPException(400, '不支持的扩展名')
    # 保存文件格式
    return {'msg': '文件上传成功'}

@app.post("/submit-form")
def submit_form(uname: str = Form(...),
                file: UploadFile = File(...)): #图片表单一起上传
    return{'uname':uname, 'filename': file.filename}


if __name__ == '__main__':
    import uvicorn
    uvicorn. run( 'main13:app', host="127.0.0.1", port=8000, reload=True)