#!/bin/bash

CONTAINER_NAME="prometheus_runner"

echo "🚀 Pub/Sub Testi Başlatılıyor..."

if [ ! "$(docker ps -q -f name=$CONTAINER_NAME)" ]; then
    echo "❌ HATA: '$CONTAINER_NAME' konteyneri çalışmıyor!"
    echo "⚠️  Önce başka bir terminalde './run_docker.sh' komutunu çalıştırmalısın."
    exit 1
fi

docker exec -it $CONTAINER_NAME bash -c "source install/setup.bash && ros2 run prometheus_rover sub_test"