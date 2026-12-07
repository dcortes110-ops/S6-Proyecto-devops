import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from app import app
def test_health():
    c=app.test_client(); r=c.get('/health'); assert r.status_code==200; assert r.get_json()['status']=='ok'
def test_documentos():
    c=app.test_client(); r=c.get('/api/documentos'); d=r.get_json(); assert r.status_code==200; assert d['total']>=5; assert all('categoria' in x and 'version' in x for x in d['documentos'])
