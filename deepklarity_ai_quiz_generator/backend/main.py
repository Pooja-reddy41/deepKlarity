import os, json
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from database import SessionLocal, engine
from models import Base, QuizDB, QuizOutput
from sqlalchemy.orm import Session
from scraper import scrape_wikipedia
from llm_quiz_generator import generate_quiz_via_llm

Base.metadata.create_all(bind=engine)

app = FastAPI(title='AI Wiki Quiz Generator')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class GenerateRequest(BaseModel):
    url: str

@app.post('/generate_quiz', response_model=dict)
def generate_quiz(payload: GenerateRequest, db: Session = Depends(get_db)):
    url = payload.url
    try:
        scraped = scrape_wikipedia(url)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f'Scrape error: {str(e)}')

    title = scraped.get('title')
    text = scraped.get('text')

    try:
        quiz_dict = generate_quiz_via_llm(article_text=text, url=url, title=title)
    except NotImplementedError as e:
        raise HTTPException(status_code=501, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'LLM error: {str(e)}')

    try:
        quiz_obj = QuizOutput(**quiz_dict)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'Validation error: {str(e)}')

    db_record = QuizDB(
        url=url,
        title=title or quiz_obj.title or '',
        scraped_content=text,
        full_quiz_data=json.dumps(quiz_obj.dict(), ensure_ascii=False)
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)

    return {'id': db_record.id, 'quiz': quiz_obj.dict()}

@app.get('/history')
def history(db: Session = Depends(get_db)):
    recs = db.query(QuizDB).order_by(QuizDB.date_generated.desc()).all()
    out = []
    for r in recs:
        out.append({
            'id': r.id,
            'url': r.url,
            'title': r.title,
            'date_generated': r.date_generated.isoformat()
        })
    return out

@app.get('/quiz/{quiz_id}')
def get_quiz(quiz_id: int, db: Session = Depends(get_db)):
    rec = db.query(QuizDB).filter(QuizDB.id == quiz_id).first()
    if not rec:
        raise HTTPException(status_code=404, detail='Quiz not found')
    try:
        full = json.loads(rec.full_quiz_data)
    except Exception:
        full = {'error': 'Could not parse stored JSON'}
    return {
        'id': rec.id,
        'url': rec.url,
        'title': rec.title,
        'date_generated': rec.date_generated.isoformat(),
        'scraped_content': rec.scraped_content,
        'quiz_data': full
    }
