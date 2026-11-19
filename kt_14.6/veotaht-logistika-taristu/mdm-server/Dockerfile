FROM fedora:41

RUN dnf install -y --setopt=install_weak_deps=False python3 && \
    dnf clean all

RUN useradd -m mdmadmin && \
    mkdir -p /srv/mdm

COPY devices.json /srv/mdm/devices.json
RUN chown -R mdmadmin:mdmadmin /srv/mdm

WORKDIR /srv/mdm
EXPOSE 8082

USER mdmadmin
CMD ["python3", "-m", "http.server", "8082"]
