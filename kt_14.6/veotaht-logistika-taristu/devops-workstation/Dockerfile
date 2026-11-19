FROM debian:12-slim

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        curl iputils-ping dnsutils postgresql-client \
        mosquitto-clients jq vim git && \
    rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash rainer
USER rainer
WORKDIR /home/rainer

CMD ["/bin/bash"]
