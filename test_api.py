"""
Verification test script for API and CNN Engine.
"""
import os
from PIL import Image
from api.cnn_engine import engine
from api.predict import app

def test_inference():
    print("Testing CNN Inference Engine on static samples:")
    samples = ['genuine_sample_1.png', 'genuine_sample_2.png', 'forged_sample_1.png', 'forged_sample_2.png']
    for sample in samples:
        path = os.path.join('static', 'samples', sample)
        img = Image.open(path)
        res = engine.predict(img)
        print(f"  -> {sample:<22}: {res['prediction']} (Confidence: {res['confidence']}%, Time: {res['processing_time_ms']}ms)")
        assert res['success'] is True
        assert 'confidence' in res
        assert 'prediction' in res

def test_flask_api():
    print("\nTesting Flask /api/predict endpoint with TestClient:")
    client = app.test_client()
    
    # 1. Health check
    res = client.get('/api/health')
    print(f"  -> GET /api/health: Status {res.status_code}, Response: {res.get_json()}")
    assert res.status_code == 200
    
    # 2. Predict with genuine sample via multipart upload
    with open(os.path.join('static', 'samples', 'genuine_sample_1.png'), 'rb') as f:
        res = client.post('/api/predict', data={'file': (f, 'genuine_sample_1.png')}, content_type='multipart/form-data')
    print(f"  -> POST /api/predict (Multipart): Status {res.status_code}, Prediction: {res.get_json()['prediction']}, Confidence: {res.get_json()['confidence']}%")
    assert res.status_code == 200
    assert res.get_json()['prediction'] == 'Genuine'

    # 3. Predict with forged sample via multipart upload
    with open(os.path.join('static', 'samples', 'forged_sample_1.png'), 'rb') as f:
        res = client.post('/api/predict', data={'file': (f, 'forged_sample_1.png')}, content_type='multipart/form-data')
    print(f"  -> POST /api/predict (Forged): Status {res.status_code}, Prediction: {res.get_json()['prediction']}, Confidence: {res.get_json()['confidence']}%")
    assert res.status_code == 200
    assert res.get_json()['prediction'] == 'Forged'

    print("\nAll automated verification tests passed successfully!")

if __name__ == '__main__':
    test_inference()
    test_flask_api()
