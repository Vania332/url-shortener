from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import RedirectResponse
from app.database import engine, Base, SessionLocale
from app.models import URL
from pydantic import BaseModel, AnyUrl
import string, secrets

app = FastAPI()

Base.metadata.create_all(bind=engine)

class URLCreate(BaseModel):
    long_url: AnyUrl
    
def generate_code(length: int = 6):
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for i in range(length))
    

@app.post("/generate")
def generate_short_url(payload: URLCreate, request: Request):
    db = SessionLocale()
    try:
        max_attempts = 10
        code = None
        
        for test in range(max_attempts):
            candidate = generate_code()
            exists = db.query(URL).filter(URL.short_code == candidate).first()
            
            if not exists:
                code = candidate
                break
        if code is None:
            raise HTTPException(status_code=500, detail="не удалось сгенерировать уникальный код, попробуйте снова")
        
        new_url = URL(long_url = str(payload.long_url), short_code = code)
        
        db.add(new_url)
        db.commit()
        db.refresh(new_url)
        
        short_url = str(request.base_url) + new_url.short_code

    finally:
        db.close()
    
    return {
        "id": new_url.id,
        "long_url": new_url.long_url,
        "short_code": new_url.short_code,
        "created_at": new_url.created_at,
        "short_url": short_url
    }
    
@app.get("/{short_code}")
def redirect_to_original(short_code: str):
    db =  SessionLocale()
    try:
        url_record = db.query(URL).filter(URL.short_code == short_code).first()
        if not url_record:
            raise HTTPException(status_code=404, detail="не удалось найти вашу ссылку")
        return RedirectResponse(url=url_record.long_url)

    finally:
        db.close()
        
    