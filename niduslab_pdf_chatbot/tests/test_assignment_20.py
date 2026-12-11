"""Twenty assignment acceptance questions: 4 in each required category."""
from src.retriever import Retriever
from src.answer import make_answer
from src.calculator import calculate
r = Retriever()

def test_01_text_definition_ml(): assert r.search('Define machine learning')
def test_02_text_supervised_learning(): assert r.search('What is supervised learning?')
def test_03_text_overfitting(): assert r.search('Explain overfitting in a model')
def test_04_text_sigmoid(): assert r.search('What does the sigmoid function do?')

def test_05_table_ridge_lasso_zero():
 d=make_answer('Does ridge regression set weights exactly to zero, or does lasso?',r.search('Does ridge regression set weights exactly to zero, or does lasso?'))
 assert d['sources'] and d['sources'][0]['label']=='Table 3.5.1'
def test_06_table_algorithm_scaling():
 x=r.search('Which algorithms scale slowly to big data?'); assert x and any(m.get('label')=='Table A.1.1' for _,m in x)
def test_07_table_confusion_matrix(): assert any(m.get('label')=='Table 5.3.1' for _,m in r.search('binary confusion matrix'))
def test_08_table_activation_functions(): assert any(m.get('label')=='Table 8.2.1' for _,m in r.search('activation functions at a glance table 8.2.1'))

def test_09_figure_loan_tree(): assert any(m.get('label')=='Figure 7.1.1' for _,m in r.search('loan approval decision tree income guarantor debt ratio'))
def test_10_figure_cross_validation(): assert any(m.get('label')=='Figure 5.2.1' for _,m in r.search('five fold cross validation diagram'))
def test_11_figure_kmeans(): assert any(m.get('label')=='Figure 9.1.1' for _,m in r.search('k means three clusters centroids iterations'))
def test_12_figure_svm(): assert any(m.get('label')=='Figure 7.3.1' for _,m in r.search('linear SVM margin support vectors kernel curved boundary'))

def test_13_calculation_70_5(): assert '$179,500' in calculate('70 m2 house aged 5 years price?')['answer']
def test_14_calculation_100_20(): assert '$220,000' in calculate('100 m2 house aged 20 years price?')['answer']
def test_15_calculation_50_10(): assert '$130,000' in calculate('50 m2 house aged 10 years price?')['answer']
def test_16_calculation_80_10(): assert '$193,000' in calculate('80 m2 house aged 10 years price?')['answer']

def test_17_out_of_book_capital(): assert make_answer('What is the capital of France?',r.search('What is the capital of France?'))['sources']==[]
def test_18_out_of_book_world_cup(): assert make_answer('Who won the 2022 FIFA World Cup?',r.search('Who won the 2022 FIFA World Cup?'))['sources']==[]
def test_19_out_of_book_weather(): assert make_answer('What is tomorrow weather in Dhaka?',r.search('What is tomorrow weather in Dhaka?'))['sources']==[]
def test_20_out_of_book_current_president(): assert make_answer('Who is the current president of the United States?',r.search('Who is the current president of the United States?'))['sources']==[]
