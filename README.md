# openrouter_plan_py

## HTML to shadcn/ui Component Mapper

HTML 구조를 분석하여 shadcn/ui 컴포넌트로 자동 변환하는 도구입니다.

### 주요 기능

- HTML 구조 파싱 및 분석
- CSS 클래스 기반 컴포넌트 매핑
- shadcn/ui 컴포넌트 코드 자동 생성
- 필요한 import 문 자동 생성

### 사용 방법

```python
from html_to_shadcn_mapper import ShadcnMapper

mapper = ShadcnMapper()
html_string = '''<div class="modal-wrap">...</div>'''
result = mapper.convert_html_to_shadcn(html_string)
print(result)
```

### 실행 예시

```bash
python example_shadcn_conversion.py
```

## virtualenv setting

```bash
[WINDOWS]
python -m pip install virtualenv
python -m virtualenv venv
venv\Scripts\activate

[LINUX]
python -m pip install virtualenv
python -m virtualenv venv
. venv/bin/activate
```

## 패키지 설치

```bash
pip install -r requirements.txt
```

### Install requirement

```bash
pip install -r requirements.txt
```
