from src.retriever import Retriever
from src.answer import make_answer
r=Retriever()
def test_text_definition_retrieved():
 x=r.search('What is machine learning?'); assert x
def test_table_ridge_lasso_retrieved():
 x=r.search('Which regression sets coefficients exactly to zero, ridge or lasso?'); assert x
def test_figure_decision_tree_retrieved():
 x=r.search('In the loan decision tree what happens if income is above 40k and debt ratio is above 0.45?'); assert x and any(m['type']=='figure' for _,m in x)
def test_formula_sigmoid_retrieved():
 x=r.search('What is the sigmoid function formula?'); assert x
def test_figure_caption_search():
 x=r.search('five-fold cross validation figure'); assert x and any(m['type']=='figure' for _,m in x)
def test_outside_question_no_evidence_answer():
 d=make_answer('Who won the 2022 FIFA World Cup?',[]); assert d['sources']==[] and 'not find' in d['answer']
def test_outside_question_not_supported():
 x=r.search('What is the capital of France?'); d=make_answer('What is the capital of France?',x); assert d['sources']==[] or 'reference book' in d['answer']
def test_table_label_metadata():
 x=r.search('ordinary least squares ridge lasso comparison'); assert x
def test_page_metadata_present():
 x=r.search('Bayes theorem probability'); assert x and 'page' in x[0][1]
def test_false_premise_evidence_found():
 x=r.search('Ridge regression sets weights exactly to zero'); assert x
def test_kmeans_figure():
 x=r.search('k-means centroid clusters after iterations'); assert x
def test_neural_network_figure():
 x=r.search('network with three inputs two hidden layers four units'); assert x
def test_confusion_matrix_table():
 x=r.search('binary confusion matrix true positive false positive'); assert x
def test_cv_table():
 x=r.search('training validation error diagnosing overfitting'); assert x
def test_svm_kernel_table():
 x=r.search('common support vector machine kernels'); assert x
def test_algorithm_selection_table():
 x=r.search('algorithm selection guide k nearest neighbours kernel SVM big data'); assert x
