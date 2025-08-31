build:
	docker build -t fastapi-app .

docker-run:
	docker run -p 8000:80 fastapi-app

test:
	uv run pytest --cov=app --cov-report=html --cov-report=term-missing
