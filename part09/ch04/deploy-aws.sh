#!/bin/bash
# deploy-aws.sh

# 변수
REGION="ap-northeast-2"
ACCOUNT_ID="123456789012"
REPO_NAME="rag-api"
CLUSTER_NAME="rag-cluster"
SERVICE_NAME="rag-api"  # 아래 Terraform의 aws_ecs_service 이름

# (처음 한 번) ECR 저장소 만들기
# aws ecr create-repository --repository-name $REPO_NAME --region $REGION

# ECR 로그인
aws ecr get-login-password --region $REGION | \
  docker login --username AWS --password-stdin $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com

# 이미지 빌드 및 푸시 (Fargate 기본 아키텍처 X86_64에 맞춘다. Apple Silicon 맥은 그냥 빌드하면 arm64가 된다)
docker build --platform linux/amd64 -t $REPO_NAME -f docker/Dockerfile.api .
docker tag $REPO_NAME:latest $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/$REPO_NAME:latest
docker push $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/$REPO_NAME:latest

# ECS 서비스 업데이트
aws ecs update-service \
  --cluster $CLUSTER_NAME \
  --service $SERVICE_NAME \
  --force-new-deployment
