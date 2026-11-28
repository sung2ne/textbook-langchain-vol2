.PHONY: build up down logs test

VERSION ?= latest
REGISTRY ?= your-registry

build:
	docker compose build

up:
	docker compose up -d

up-dev:
	docker compose -f docker-compose.yml -f docker-compose.dev.yml up

down:
	docker compose down

logs:
	docker compose logs -f

# .dockerignore가 tests/를 이미지에서 빼므로 테스트는 로컬 가상환경에서 돌린다
# (테스트 6개가 실제 임베딩을 쓰므로 Ollama가 떠 있어야 23개가 모두 통과한다)
test:
	pytest tests/

push:
	docker tag rag-api $(REGISTRY)/rag-api:$(VERSION)
	docker tag rag-frontend $(REGISTRY)/rag-frontend:$(VERSION)
	docker push $(REGISTRY)/rag-api:$(VERSION)
	docker push $(REGISTRY)/rag-frontend:$(VERSION)

# 주의: docker system prune은 이 프로젝트 밖의 중지된 컨테이너, 안 쓰는 네트워크, 태그 없는 이미지, 빌드 캐시도 지운다
clean:
	docker compose down -v
	docker system prune -f
