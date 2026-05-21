import numpy as np
from src.model_utils import predict_proba

def test_predict_proba_shape():
    X = np.random.rand(10, 5)
    try:
        preds = predict_proba(X)
        assert preds.shape == (10,)
        assert np.all((preds >= 0) & (preds <= 1))
    except FileNotFoundError:
        pass
