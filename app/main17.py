# FastAPI应类型_文件格式
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import Response, FileResponse, StreamingResponse


app = FastAPI()

@app.get('/custom-file')
async def custom_file():
    info = b'File Content'
    return Response(content=info,
                    media_type='text/plain', # 文本内容
                    # attachment 直接下载
                    headers = {'Content-Disposition':'attachment;filename="file.txt"'}
                    )

@app.get('/download-pdf')
async def get_custom_pdf():
    path = './data/01.20.28.pdf'
    return FileResponse(
                    path = path,
                    media_type='application/pdf', # pdf文件
                    # attachment 直接下载
                    headers = {'Content-Disposition':'attachment;filename="file.pdf"',
                               'Cache-Control':'no-store'}
    )

def generate_chunk(file_object, chunk_size=1024):
    with open(file_object, 'rb') as f:
        while chunk := f.read(chunk_size):
            yield chunk


@app.get('/download-mp4')
async def get_custom_mp4():
    path = './data/hallo.mp4'
    return StreamingResponse(
                    content=generate_chunk(path),
                    media_type='video/mpe', # mp4文件
                    # attachment 直接下载
                    headers = {'Content-Disposition':'attachment;filename="file.mp4"'}
    )


if __name__ == '__main__':
    import uvicorn
    uvicorn.run('main17:app', host="127.0.0.1", port=8000, reload=True)