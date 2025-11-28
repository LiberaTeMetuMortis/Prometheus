#!/bin/bash

# Konteyner ismi
CONTAINER_NAME="prometheus_runner"

echo "🌐 WebSocket Bridge Başlatılıyor..."

# 1. Konteyner çalışıyor mu kontrol et
if [ ! "$(docker ps -q -f name=$CONTAINER_NAME)" ]; then
    echo "❌ HATA: '$CONTAINER_NAME' konteyneri çalışmıyor!"
    echo "⚠️  Önce başka bir terminalde './run_docker.sh' komutunu çalıştırmalısın."
    exit 1
fi

# 2. Bridge komutunu konteyner içinde çalıştır
# setup.py içinde 'bridge' entry point'ini tanımladığımızı varsayıyoruz
docker exec -it $CONTAINER_NAME bash -c "source install/setup.bash && ros2 run prometheus_rover bridge"