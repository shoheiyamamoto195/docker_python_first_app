# study-docker-starters

勉強会向け「誰でも動かせる最小 Docker スターター」。Rails と Python の両方を収録しています。

- 所要時間目安: 初級者 20〜30分
- 対象OS比率: Windows 67% / Mac 20% / Linux 13%
- 事前準備: Docker (Desktop/Engine) と Git

## ディレクトリ構成
```text
study-docker-starters/
├── rails/    # Rails 7 を Docker で最小起動 (DBなし)
└── python/   # Flask を Docker で最小起動
使い方 (共通)
このリポジトリを clone:

Bash

git clone [https://github.com/ITSP-inoue/study-docker-starters.git](https://github.com/ITSP-inoue/study-docker-starters.git)
cd study-docker-starters
好きな方を選んでディレクトリへ移動:

Rails: cd rails

Python: cd python

起動:

Rails: docker compose up (http://localhost:3000)

Python: docker compose up --build (http://localhost:5000)

よくあるハマりどころ
Windows: Docker Desktop と WSL2 を最新化。権限エラー時は PowerShell を管理者で起動。

ポート競合: compose.yml の ports を他ポートへ変更 (例: 3001:3000)。

Linux: sudo docker compose up が必要な場合があります。

ライセンス
MIT


### `.gitignore`
```text
# General
.DS_Store
Thumbs.db

# Python
__pycache__/
*.pyc
*.pyo
*.pyd
.venv/
venv/

# Ruby/Rails
log/
tmp/
vendor/bundle/
.bundle/

# Docker
*.pid