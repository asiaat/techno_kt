FROM rockylinux:9

RUN dnf install -y --setopt=install_weak_deps=False python3 procps-ng && \
    dnf clean all

RUN useradd -m raamatupidaja && \
    mkdir -p /srv/finants

COPY arved.csv /srv/finants/arved.csv
COPY palgad_kokkuvote.txt /srv/finants/palgad_kokkuvote.txt
RUN chown -R raamatupidaja:raamatupidaja /srv/finants

WORKDIR /srv/finants
EXPOSE 8000

USER raamatupidaja
CMD ["python3", "-m", "http.server", "8000"]
