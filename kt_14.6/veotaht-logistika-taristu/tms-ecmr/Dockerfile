FROM node:22-bookworm-slim

WORKDIR /app
COPY server.js /app/server.js

RUN useradd -m tmsuser && chown -R tmsuser:tmsuser /app
USER tmsuser

EXPOSE 4000
CMD ["node", "server.js"]
