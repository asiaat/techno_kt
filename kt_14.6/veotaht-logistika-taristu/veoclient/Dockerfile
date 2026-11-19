FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        curl mosquitto-clients jq ca-certificates && \
    rm -rf /var/lib/apt/lists/*

COPY veoclient.sh /usr/local/bin/veoclient.sh
RUN chmod +x /usr/local/bin/veoclient.sh

CMD ["/usr/local/bin/veoclient.sh"]
