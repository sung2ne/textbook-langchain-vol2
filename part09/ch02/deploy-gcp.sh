#!/bin/bash
# deploy-gcp.sh

PROJECT_ID="your-project-id"
REGION="asia-northeast3"
SERVICE_NAME="rag-api"
REPO="rag"
IMAGE="$REGION-docker.pkg.dev/$PROJECT_ID/$REPO/$SERVICE_NAME"

# (처음 한 번) Artifact Registry 저장소 만들기
gcloud artifacts repositories create $REPO \
  --repository-format=docker \
  --location=$REGION

# 인증 (로컬 docker가 이 저장소에 푸시할 수 있게)
gcloud auth configure-docker $REGION-docker.pkg.dev

# 빌드 및 푸시 (Cloud Run은 linux/amd64 이미지를 돌린다)
docker build --platform linux/amd64 -t $IMAGE -f docker/Dockerfile.api .
docker push $IMAGE

# Cloud Run 배포
gcloud run deploy $SERVICE_NAME \
  --image $IMAGE \
  --region $REGION \
  --port 8000 \
  --allow-unauthenticated \
  --memory 1Gi \
  --cpu 1 \
  --max-instances 10 \
  --set-env-vars "LOG_LEVEL=INFO"
