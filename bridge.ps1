$ContainerName = "prometheus_runner"

Write-Host "🌐 WebSocket Bridge Başlatılıyor..." -ForegroundColor Cyan

# 1. Konteyner çalışıyor mu kontrol et
$Running = docker ps -q -f name=$ContainerName

if (-not $Running) {
    Write-Host "❌ HATA: '$ContainerName' konteyneri çalışmıyor!" -ForegroundColor Red
    Write-Host "⚠️  Önce başka bir terminalde '.\run_docker.ps1' komutunu çalıştırmalısın." -ForegroundColor Yellow
    exit 1
}

# 2. Bridge komutunu konteyner içinde çalıştır
docker exec -it $ContainerName bash -c "source install/setup.bash && ros2 run prometheus_rover bridge"