# Animal Classifier API

## Endpoint

POST /api/predict

---

## Request

Content-Type:
multipart/form-data

Key:
file

---

## Example Response

```json
{
  "success": true,
  "prediction": {
    "animal": "Horse",
    "confidence": 98.66,
    "confidence_level": "HIGH"
  }
}
```