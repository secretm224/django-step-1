# Django Web Application

간단한 Django 웹 애플리케이션입니다.

## 설치 및 실행

### 1. 가상환경 생성 및 활성화
```bash
# 가상환경 생성
python -m venv venv

# 가상환경 활성화
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 2. 의존성 설치
```bash
pip install -r requirements.txt
```

### 3. 데이터베이스 마이그레이션
```bash
python manage.py migrate
```

### 4. 개발 서버 실행
```bash
python manage.py runserver
```

브라우저에서 http://127.0.0.1:8000 으로 접속하세요.


🔍 이제 관리자 페이지를 확인해보세요!

  1. 서버가 실행 중인지 확인

  python manage.py runserver

  2. 관리자 페이지 접속

  브라우저에서 http://127.0.0.1:8000/admin/ 로 접속      

  3. 로그인

  - Username: admin
  - Password: admin123

  4. 관리자 페이지에서 확인할 수 있는 것들 👀

  - Users: 사용자 계정 관리
  - Groups: 사용자 그룹 관리
  - 깔끔한 관리 인터페이스
  - 데이터 추가/수정/삭제 기능

  이제 Django의 강력한 관리자 기능을 직접
  체험해보세요! 🚀