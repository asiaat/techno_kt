FROM opensuse/leap:15.6

RUN zypper --non-interactive install --no-recommends python311 && \
    zypper clean --all

RUN useradd -m dhsadmin && \
    mkdir -p /srv/dhs

COPY kontaktid.txt /srv/dhs/kontaktid.txt
COPY lepingute_register.csv /srv/dhs/lepingute_register.csv
RUN chown -R dhsadmin:dhsadmin /srv/dhs

WORKDIR /srv/dhs
EXPOSE 8081

USER dhsadmin
CMD ["python3.11", "-m", "http.server", "8081"]
