# devtool-py-jwt-security-inspector — Offline JWT Debugger, Expiration & Security Vulnerability Auditor

> Decodes JWT headers/claims offline, verifies HS256 signatures, detects alg:none bypasses, missing exp/aud claims, and weak HMAC secrets.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Decodes JWT headers/claims offline, verifies HS256 signatures, detects alg:none bypasses, missing exp/aud claims, and weak HMAC secrets.

**AR (فاحص ومحلل تذاكر JWT الأمني بدون اتصال بالإنترنت):** يفك تشفير رموز JWT محلياً بأمان تام، ويتحقق من التوقيع وصلاحية الانتهاء وثغرات alg:none والمفاتيح الضعيفة.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-jwt-security-inspector.git
cd devtool-py-jwt-security-inspector
python core.py "<JWT_TOKEN>" --secret "my-hmac-secret"
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-jwt-security-inspector)
