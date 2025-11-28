# Prometheus Autonomous Logistics Rover - Task Coordinator

Bu proje, **Prometheus Autonomous Logistics Rover** için geliştirilmiş bir görev yönetim modülüdür. Sistem, lojistik görevleri (Pickup, Delivery, Scan, Wait) öncelik sırasına göre yönetir, QR kodlarını işler ve robotun hareketlerini simüle eder.

## 📂 Proje Yapısı

Proje dosyaları, ROS2 standartlarına uygun olarak aşağıdaki gibi düzenlenmiştir:

```text
prometheus_rover/
├── docker/                 # Docker yapılandırma dosyaları
├── src/
│   └── prometheus_rover/   # Ana ROS2 Paketi
│       ├── prometheus_rover/
│       │   ├── mock_navigation.py  # Robot hareket simülasyonu
│       │   ├── task_coordinator.py # Ana Yönetici Node
│       │   ├── task_queue.py       # Görev ve kuyruk mantığı
│       │   └── test_publisher.py   # Test senaryosu oluşturucu
│       ├── package.xml     # Paket bağımlılıkları
│       └── setup.py        # Kurulum ayarları
├── environment.yml         # Micromamba/Conda ortam dosyası
├── build_docker.sh         # Docker build scripti (Linux)
├── requirements.txt        # Python bağımlılıkları
├── run_docker.sh           # Docker run scripti (Linux)
├── test.sh                 # Test scripti (Linux)
├── build_docker.ps1        # Docker build scripti (Windows)
├── run_docker.ps1          # Docker run scripti (Windows)
└── test.ps1                # Test scripti (Windows)
```

## 🚀 Modüller ve İşlevleri

1.  **`task_coordinator.py`**: Sistemin beynidir. Görevleri kuyruktan alır, navigasyonu başlatır ve durumları raporlar.
2.  **`task_queue.py`**: Görevlerin özelliklerini tanımlar, farklı görev tiplerini yönetir ve öncelik sırasına göre dizilmesini sağlar.
3.  **`mock_navigation.py`**: Gerçek bir robot olmadan hareketi simüle eder. Vektör matematiği kullanarak robotun koordinatlarını hesaplar.
4.  **`test_publisher.py`**: Sisteme dışarıdan sahte QR kod verileri göndererek test edilmesini sağlar.

## 🛠 Kurulum ve Çalıştırma

Projeyi çalıştırmak için iki yöntemden birini seçebilirsiniz.

### Yöntem 1: Docker ile (Önerilen)

Bilgisayarınıza ROS kurmadan projeyi izole bir konteyner içinde çalıştırır.

```bash
# 1. İmajı Oluştur
./build_docker.sh        # Linux
.\build_docker.ps1       # Windows (PowerShell)

# 2. Başlat (Coordinator)
./run_docker.sh          # Linux
.\run_docker.ps1         # Windows (PowerShell)

# 3. Bridge Node'u Başlat (Ayrı Terminal)
# Server'ı çalıştırmayı unutmayın!
./bridge.sh              # Linux
.\bridge.ps1             # Windows (PowerShell)
```

### Yöntem 2: Micromamba ile (Geliştirme)

Kendi bilgisayarınızda yerel olarak çalıştırmak için Micromamba gereklidir.
*(Kurulum: [RoboStack Kurulum Rehberi](https://robostack.github.io/GettingStarted.html#install-micromamba))*

```bash
# 1. Ortamı Kur
micromamba create -f environment.yml

# 2. Aktif Et ve Bağımlılıkları Yükle
micromamba activate prometheus_env
pip install -r requirements.txt

# 3. Çalıştır
colcon build --symlink-install
source install/setup.bash
ros2 run prometheus_rover coordinator
# 4. Bridge Node'u Başlat (Ayrı Terminal)
ros2 run prometheus_rover bridge
``` 

## 🧪 Test Etme

Sistemin doğru çalıştığını görmek için otomatik test senaryosunu kullanabilirsiniz.

1.  Bir terminalde **Coordinator**'ı başlatın (Yukarıdaki adımlarla).
2.  İkinci bir terminalde test scriptini çalıştırın:

<!-- end list -->

```bash
# Docker Kullanıyorsanız:
./test.sh                # Linux
.\test.ps1               # Windows (PowerShell)

# Yerel Çalışıyorsanız:
ros2 run prometheus_rover run_test
```

**Beklenen Sonuç:**
Terminalde görevlerin öncelik sırasına göre işlendiğini ve robotun simülasyon ortamında hareket ettiğini görmelisiniz.

-----

**Tarih:** Kasım 2025