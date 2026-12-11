"""Deterministic textbook calculation handlers."""
import re

def calculate(question: str):
    q=question.lower()
    # Textbook's worked house-price model: price ($000s) = 40 + 2.1*area - 1.5*age.
    if any(x in q for x in ['house','price','m²','m2','square metre','square meter']) and ('area' in q or re.search(r'\b\d+\s*m(?:²|2)\b',q)):
        area=re.search(r'(\d+(?:\.\d+)?)\s*m(?:²|2)\b',q)
        age=re.search(r'(?:aged?|age)\s*(?:of\s*)?(\d+(?:\.\d+)?)\s*(?:years?|yr)',q)
        if not age: age=re.search(r'(\d+(?:\.\d+)?)\s*(?:years?|yr)\s*old',q)
        if area and age:
            a=float(area.group(1)); y=float(age.group(1)); val=40+2.1*a-1.5*y
            return {'answer':f"Using the textbook model: predicted price (in thousands of dollars) = 40 + 2.1 × area − 1.5 × age. Substituting: 40 + 2.1 × {a:g} − 1.5 × {y:g} = {val:,.2f}. The predicted price is ${val*1000:,.0f}.", 'sources':[{'section':'3.1 The Linear Model','page':16,'type':'text','label':''},{'section':'3.2 Fitting by Least Squares','page':16,'type':'text','label':''}]}
    return None
