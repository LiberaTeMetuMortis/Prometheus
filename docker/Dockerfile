# Temel İmaj: ROS2 Humble (Desktop sürümü, tüm kütüphaneler dahil)
FROM osrf/ros:humble-desktop

# Kurulum sırasında soru sormasını engelle
ENV DEBIAN_FRONTEND=noninteractive
ENV WORKSPACE=/root/prometheus_ws

# 1. Minimum Sistem Araçları
# Sadece derleme (colcon) ve paket yönetimi (pip) için gerekenler.
# Editörler (vim, nano) ve terminal araçları (tmux) ÇIKARILDI.
RUN apt-get update && apt-get install -y \
    python3-pip \
    python3-colcon-common-extensions \
    && rm -rf /var/lib/apt/lists/*

# 2. Proje Bağımlılıkları
# PDF'teki MQTT raporlama görevi için gerekli kütüphane.
RUN pip3 install paho-mqtt websocket-client

# 3. Çalışma Alanını Hazırla
WORKDIR $WORKSPACE

# 4. Çevre Değişkenleri
# Konteyner her çalıştığında ROS komutlarını otomatik tanıması için.
RUN echo "source /opt/ros/humble/setup.bash" >> /root/.bashrc

# Varsayılan komut
CMD ["/bin/bash"]