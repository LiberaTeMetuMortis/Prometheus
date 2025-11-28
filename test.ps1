$ContainerName = "prometheus_runner"

Write-Host "🚀 Pub/Sub Testi Başlatılıyor..."

$Running = docker ps -q -f name=$ContainerName

if (-not $Running) {
    Write-Host "❌ HATA: '$ContainerName' konteyneri çalışmıyor!"
    Write-Host "⚠️  Önce başka bir terminalde '.\run_docker.ps1' komutunu çalıştırmalısın."
    exit 1
}

docker exec -it $ContainerName bash -c "source install/setup.bash && ros2 run prometheus_rover sub_test"