#!/bin/bash
echo "Prometheus Rover Geliştirme Ortamı İnşa Ediliyor..."
docker build -t prometheus_rover_img -f docker/Dockerfile .