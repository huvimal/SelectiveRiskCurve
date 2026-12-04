# SelectiveRiskCurve — measured local run

Confidence-based abstention on synthetic classification; validation minimum coverage does not guarantee test coverage or selective risk.

## Results

```json
{
  "validation_selected": 0.75,
  "evaluation_operating_point": {
    "threshold": 0.75,
    "coverage": 0.73,
    "accepted": 146,
    "risk": 0.07534246575342465
  },
  "evaluation_curve": [
    {
      "threshold": 0.5,
      "coverage": 1.0,
      "accepted": 200,
      "risk": 0.17
    },
    {
      "threshold": 0.55,
      "coverage": 0.98,
      "accepted": 196,
      "risk": 0.16326530612244897
    },
    {
      "threshold": 0.6,
      "coverage": 0.91,
      "accepted": 182,
      "risk": 0.13736263736263737
    },
    {
      "threshold": 0.65,
      "coverage": 0.85,
      "accepted": 170,
      "risk": 0.11764705882352941
    },
    {
      "threshold": 0.7,
      "coverage": 0.79,
      "accepted": 158,
      "risk": 0.10759493670886076
    },
    {
      "threshold": 0.75,
      "coverage": 0.73,
      "accepted": 146,
      "risk": 0.07534246575342465
    },
    {
      "threshold": 0.8,
      "coverage": 0.665,
      "accepted": 133,
      "risk": 0.05263157894736842
    },
    {
      "threshold": 0.85,
      "coverage": 0.555,
      "accepted": 111,
      "risk": 0.018018018018018018
    },
    {
      "threshold": 0.8999999999999999,
      "coverage": 0.47,
      "accepted": 94,
      "risk": 0.010638297872340425
    },
    {
      "threshold": 0.95,
      "coverage": 0.35,
      "accepted": 70,
      "risk": 0.0
    }
  ],
  "checks": [
    "Threshold 0.5 accepts every binary case",
    "Empty accepted set reports undefined risk"
  ],
  "scope": "Confidence-based abstention on synthetic classification; validation minimum coverage does not guarantee test coverage or selective risk."
}
```

Local experiment assertions passed. This does not establish production readiness or performance on real customer data. Source fingerprints and dependency versions are in results.json.
