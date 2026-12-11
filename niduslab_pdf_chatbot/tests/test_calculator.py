from src.calculator import calculate
def test_house_70_5():
 r=calculate("What is the price of a 70 m2 house aged 5 years?"); assert "$179,500" in r["answer"]
def test_house_100_20():
 r=calculate("Predict price for a 100 m2 house aged 20 years"); assert "$220,000" in r["answer"]
def test_house_50_10():
 r=calculate("House area 50 m2, age 10 years. Calculate price"); assert "$130,000" in r["answer"]
def test_non_house_not_calculated():
 assert calculate("What is the capital of France?") is None
