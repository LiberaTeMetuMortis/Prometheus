Prometheus Autonomous Logistics Rover - Task CoordinatorBu proje, Prometheus Autonomous Logistics Rover için geliştirilmiş bir görev yönetim modülüdür. Sistem, lojistik görevleri öncelik sırasına göre yönetir, QR kodlarını işler ve robotun hareketlerini simüle eder.📂 Proje YapısıProje dosyaları, ROS2 standartlarına uygun olarak aşağıdaki gibi düzenlenmiştir:prometheus_rover/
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
├── run_docker.sh           # Docker run scripti (Linux)
├── test.sh                 # Test scripti (Linux)
├── build_docker.ps1        # Docker build scripti (Windows)
├── run_docker.ps1          # Docker run scripti (Windows)
└── test.ps1                # Test scripti (Windows)
🚀 Modüller ve İşlevleriProje 4 temel Python dosyasından oluşur:task_coordinator.py: Sistemin beynidir. Görevleri kuyruktan alır, navigasyonu başlatır ve durumları raporlar.task_queue.py: Görevlerin (Pickup, Delivery vb.) özelliklerini tanımlar ve öncelik sırasına göre dizilmesini sağlar.mock_navigation.py: Gerçek bir robot olmadan hareketi simüle eder. Robotun koordinatlarını hesaplar.test_publisher.py: Sisteme dışarıdan sahte QR kod verileri göndererek test edilmesini sağlar.🛠 Kurulum ve ÇalıştırmaProjeyi çalıştırmak için iki yöntemden birini seçebilirsiniz.Yöntem 1: Docker ile (Önerilen)Bilgisayarınıza hiçbir şey kurmadan (ROS gerekmez) projeyi konteyner içinde çalıştırır.# 1. İmajı Oluştur
./build_docker.sh        # Linux
.\build_docker.ps1       # Windows (PowerShell)

# 2. Başlat (Coordinator)
./run_docker.sh          # Linux
.\run_docker.ps1         # Windows (PowerShell)
Yöntem 2: Micromamba ile (Geliştirme)Kendi bilgisayarınızda yerel olarak çalıştırmak için Micromamba/Conda gereklidir.(Kurulum detayı için: RoboStack Kurulum Rehberi)Ortamı Kur: micromamba create -f environment.ymlAktif Et: micromamba activate prometheus_envÇalıştır:colcon build --symlink-install
source install/setup.bash
ros2 run prometheus_rover coordinator
🧪 Test EtmeSistemin doğru çalıştığını görmek için otomatik test senaryosunu kullanabilirsiniz.Bir terminalde Coordinator'ı başlatın (Yukarıdaki adımlarla).İkinci bir terminalde test scriptini çalıştırın:# Docker Kullanıyorsanız:
./test.sh                # Linux
.\test.ps1               # Windows (PowerShell)

# Yerel Çalışıyorsanız:
ros2 run prometheus_rover run_test
Beklenen Sonuç:Terminalde görevlerin öncelik sırasına göre (Örn: Wait görevi en sona eklenmesine rağmen en başta) işlendiğini görmelisiniz.Tarih: Kasım 2025