$ContainerName = "prometheus_runner"

Write-Host "🚀 Prometheus Rover Başlatılıyor..."

docker rm -f $ContainerName 2>$null

docker run --rm `
    --name $ContainerName `
    --net=host `
    -v "${PWD}/src:/root/prometheus_ws/src" `
    -v "${PWD}/build:/root/prometheus_ws/build" `
    -v "${PWD}/install:/root/prometheus_ws/install" `
    -v "${PWD}/log:/root/prometheus_ws/log" `
    prometheus_rover_img `
    /bin/bash -c "
        echo '🔨 [1/3] Kod Derleniyor...';

        if [ -z ""`$(ls -A src)"" ]; then
           echo '⚠️  HATA: src klasörü boş!';
           exit 1;
        fi

        colcon build --symlink-install;

        if [ `$? -eq 0 ]; then
            echo '✅ [2/3] Derleme Başarılı!';
            echo '▶️ [3/3] Task Coordinator Başlatılıyor...';
            echo '------------------------------------------';
            source install/setup.bash;
            ros2 run prometheus_rover coordinator
        else
            echo '❌ Derleme Hatası!';
            exit 1;
        fi
    "