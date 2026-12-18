# De 04 - Repo de03 (Vo Thanh Thai Anh - DH52300096)

Ung dung web Python Flask quan ly bang `user(id, name)`.

## Cach chay local
```bash
pip install -r requirements.txt
python app.py
```
Truy cap: http://localhost:5000

## Cach chay bang Docker Compose (App + MySQL 8.0)
```bash
docker compose up -d --build
```
Truy cap: http://localhost:5000

## Cach deploy CI/CD
Khi push len nhanh `main` (hoac merge Pull Request vao `main`), GitHub Actions (`.github/workflows/deploy.yml`) se tu dong kiem tra cu phap va deploy len Render qua secret `RENDER_DEPLOY_HOOK`.