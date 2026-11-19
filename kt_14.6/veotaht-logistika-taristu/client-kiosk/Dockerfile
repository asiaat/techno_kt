FROM almalinux:9

RUN dnf install -y --setopt=install_weak_deps=False python3 python3-pip && \
    dnf clean all && \
    pip3 install --no-cache-dir flask requests

WORKDIR /opt/kiosk
COPY app.py /opt/kiosk/app.py

RUN useradd -m kioskuser && chown -R kioskuser:kioskuser /opt/kiosk
USER kioskuser

EXPOSE 8090
CMD ["python3", "/opt/kiosk/app.py"]
