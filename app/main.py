import numpy as np
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline

app = FastAPI(debug=True, title="Text NER")

tokenizer = AutoTokenizer.from_pretrained("Davlan/distilbert-base-multilingual-cased-ner-hrl")
model = AutoModelForTokenClassification.from_pretrained("Davlan/distilbert-base-multilingual-cased-ner-hrl")
nlp = pipeline("ner", model=model, tokenizer=tokenizer, aggregation_strategy="max")

class Payload(BaseModel):
    text: str

class Result(BaseModel):
    word: str
    score: float
    entity: str
    start: int
    end: int

async def ner_text(text: str):
    ner_results = nlp(text)
    output = []
    for result in ner_results:
        output.append(Result(
            word=result['word'],
            score=np.float64(result['score']),
            entity=result['entity_group'],
            start=result['start'],
            end=result['end']
        ))
    json_compatible_output = jsonable_encoder(output)
    return json_compatible_output

@app.post("/ner")
async def ner(payload: Payload):
    result = await ner_text(payload.text)
    return JSONResponse({"data": result})