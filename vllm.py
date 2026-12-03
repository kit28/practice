podman run --name cohere-audio-build \
  --security-opt=label=disable \
  -it \
  --entrypoint /bin/bash \
  localhost/vllm-openai-cohere:latest


root@xxxxx:/workspace#

python -c "import vllm; print(vllm.__version__)"


uv pip install --system "vllm[audio]==0.19.0"


podman commit cohere-audio-build localhost/vllm-openai-cohere:audio

podman rm cohere-audio-build


podman run --rm \
  --name cohere-asr \
  --device nvidia.com/gpu=5 \
  --security-opt=label=disable \
  --shm-size=16g \
  -v "/data0/HDD-data/GENAI/cohere-transcribe-arabic-07-2026:/models/cohere:Z" \
  -p 8006:8000 \
  localhost/vllm-openai-cohere:audio \
  --model /models/cohere \
  --served-model-name cohere-transcribe-arabic-07-2026 \
  --trust-remote-code



podman run --rm \
  --name cohere-asr \
  --device nvidia.com/gpu=5 \
  --security-opt=label=disable \
  --shm-size=16g \
  -v "/data0/HDD-data/GENAI/cohere-transcribe-arabic-07-2026:/models/cohere:Z" \
  -p 8006:8000 \
  --entrypoint vllm \
  localhost/vllm-openai-cohere:audio \
  serve /models/cohere \
  --served-model-name cohere-transcribe-arabic-07-2026 \
  --trust-remote-code


tr '\0' ' ' < /proc/2346459/cmdline
echo


pip install "vllm[audio]==0.20.2" \
  --index-url "https://<YOUR_NEXUS_CREDENTIALS>@nexus302.systems.uk.hsbc:8081/nexus/repository/pypi-group/simple" \
  --trusted-host nexus302.systems.uk.hsbc


podman run --rm \
  --name cohere-asr \
  --device nvidia.com/gpu=0 \
  --security-opt=label=disable \
  --shm-size=8g \
  -v "/data0/HDD-data/GENAI/cohere-transcribe-arabic-07-2026:/models/cohere:Z" \
  -p 8006:8000 \
  --entrypoint vllm \
  localhost/vllm-openai-cohere:audio \
  serve /models/cohere \
  --served-model-name cohere-transcribe-arabic-07-2026 \
  --trust-remote-code \
  --gpu-memory-utilization 0.08
