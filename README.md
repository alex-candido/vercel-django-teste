# vercel-django-teste

Modelo de app stateless na Vercel: **Django 5.2 (API)** + **Vue 3 (Vite)** + **Postgres (Neon)**, num projeto só.

| Pasta | O que é | Como roda na Vercel |
|---|---|---|
| `backend/` | API Django (`app/` = projeto, `teste/` = app com o model) | nativo: a Vercel acha o `manage.py` e roda o `WSGI_APPLICATION` como função |
| `frontend/` | Vue 3 + Vite, sem SSR | nativo (framework `vite`) |
| `vercel.json` | `/api/(.*)` vai para o Django; o resto, para o Vue (com fallback para o `index.html`) | services (beta) |

Rotas de exemplo: `GET /api/status`, `GET /api/hello?nome=...` e `POST /api/visitas` (grava no banco).

**URL:** se o nome `<projeto>.vercel.app` já for de outra conta, a Vercel acrescenta um sufixo (este ficou em https://vercel-django-teste-nine.vercel.app). Confira com `vercel alias ls` antes de testar.

## Variáveis de ambiente (projeto na Vercel)

- `DATABASE_URL`: criada pela integração do Neon ao ligar o banco ao projeto.
- `DJANGO_SECRET_KEY`: gere com `openssl rand -hex 50` e cadastre em Production e Preview.
- `DJANGO_ALLOWED_HOSTS` (opcional): domínios próprios, separados por vírgula. `.vercel.app` já é aceito.

As migrations rodam no build (`[tool.vercel.scripts] build` no `pyproject.toml`). Dependências pelo `uv` (`pyproject.toml` + `uv.lock`).

## Rodar local

```bash
cd backend && uv run python manage.py migrate && uv run python manage.py runserver   # precisa de Postgres e DATABASE_URL
cd frontend && bun install && bun run dev                                          # repassa /api para http://localhost:8000
```

## Usar como ponto de partida

1. Copie a pasta, troque o nome no `README` e no `status` de `teste/views.py`.
2. Crie o repositório no GitHub e importe na Vercel (New Project → Import).
3. Ligue um banco Neon ao projeto e cadastre o `DJANGO_SECRET_KEY`.

Vale para apps **stateless**: nada guardado no disco ou na memória da instância. Jobs, uploads e sessão em memória precisam de alternativas (Celery/Queues, Blob, sessão no banco ou token). As views da API usam `@csrf_exempt`, porque não há login por cookie; se houver, troque por token ou ligue o CSRF.
