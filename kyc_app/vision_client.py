import base64, requests
from api_keys import GOOGLE_VISION_API_KEY

VISION_ENDPOINT = 'https://vision.googleapis.com/v1/images:annotate'

def ocr_image_bytes(image_bytes):
    if not GOOGLE_VISION_API_KEY or '<PASTE' in GOOGLE_VISION_API_KEY:
        raise RuntimeError('Google Vision API key not set.')
    b64 = base64.b64encode(image_bytes).decode('utf-8')
    payload = {
        'requests': [
            {'image': {'content': b64}, 'features': [{'type': 'TEXT_DETECTION'}]}
        ]
    }
    r = requests.post(VISION_ENDPOINT, params={'key': GOOGLE_VISION_API_KEY}, json=payload)
    r.raise_for_status()
    data = r.json()
    return data['responses'][0].get('fullTextAnnotation', {}).get('text', '')
