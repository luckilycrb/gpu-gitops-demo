from fastapi import FastAPI

app = FastAPI(title="GPU GitOps Demo", version="v1")


@app.get("/")
def root():
    return {"message": "GPU GitOps Demo", "version": app.version}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/api/v1/gpu")
def get_gpu():
    # 模拟 H100 数据；不是从真实 NVIDIA 驱动读取
    return {
        "gpu": "NVIDIA H100",
        "index": 0,
        "temperature_c": 42,
        "utilization_percent": 35,
        "memory_total_mb": 81920,
        "memory_used_mb": 24576,
        "power_w": 185,
        "ecc_errors": 0,
        "source": "mock",
    }
