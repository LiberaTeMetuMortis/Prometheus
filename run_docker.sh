#!/bin/bash

CONTAINER_NAME="prometheus_runner"

# Senin kullanıcı ID'ni ve Grup ID'ni alıyoruz
USER_ID=$(id -u)
GROUP_ID=$(id -g)

docker run --rm \
    --name $CONTAINER_NAME \
    --net=host \
    -v $(pwd)/src:/root/prometheus_ws/src:z \
    -v $(pwd)/build:/root/prometheus_ws/build:z \
    -v $(pwd)/install:/root/prometheus_ws/install:z \
    -v $(pwd)/log:/root/prometheus_ws/log:z \
    prometheus_rover_img \
    /bin/bash -c "
        echo '🔨 [1/3] Kod Derleniyor...';
        
        if [ -z \"\$(ls -A src)\" ]; then
           echo '⚠️  HATA: src klasörü boş!';
           exit 1;
        fi

        colcon build --symlink-install;
        BUILD_STATUS=\$?
        
        # --- KRİTİK KISIM: İŞ BİTİNCE DOSYALARI SANA GERİ VERİYORUZ ---
        # Konteyner root olduğu için sahipliği değiştirebilir.
        # || true diyerek hata olsa bile scriptin durmamasını sağlıyoruz.
        echo '🔧 Dosya izinleri düzeltiliyor...'
        chown -R $USER_ID:$GROUP_ID src/ build/ install/ log/ || true

        if [ \$BUILD_STATUS -eq 0 ]; then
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