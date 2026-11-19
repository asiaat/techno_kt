from flask import Flask, request, jsonify, render_template_string
from datetime import datetime
import os
import requests

app = Flask(__name__)
TMS_URL = os.environ.get("TMS_URL", "http://tms-ecmr:4000")

tickets = []
counters = {"K": 100, "A": 200, "E": 300}

KIOSK_HTML = """<!DOCTYPE html>
<html lang="et">
<head>
  <meta charset="UTF-8">
  <title>OÜ VeoTäht — Iseteeninduskiosk</title>
  <style>
    body { font-family: sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 2rem; }
    .box { max-width: 780px; margin: auto; background: #1e293b; padding: 2rem; border-radius: 12px; }
    h1 { margin-top: 0; color: #38bdf8; }
    .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin: 1.5rem 0; }
    button { padding: 1.2rem; font-size: 1rem; border: none; border-radius: 8px; cursor: pointer; background: #0284c7; color: white; font-weight: bold; }
    button:hover { background: #0369a1; }
    input { padding: 0.7rem; width: 65%; border-radius: 6px; border: 1px solid #475569; background: #0f172a; color: white; }
    .card { background: #0f172a; padding: 1rem; border-radius: 8px; margin-top: 1rem; border-left: 4px solid #38bdf8; }
    .meta { font-size: 0.85rem; color: #94a3b8; }
  </style>
</head>
<body>
  <div class="box">
    <h1>OÜ VeoTäht Logistika — Terminali ja kliendikiosk</h1>
    <p class="meta">Süsteem: AlmaLinux 9 | Asukoht: Tallinna peakontori ja lao fuajee</p>

    <h3>1. Võta järjekorrapilet</h3>
    <div class="grid">
      <button onclick="takeTicket('K', 'Klienditeenindus ja lepingud')">Klienditeenindus (K)</button>
      <button onclick="takeTicket('A', 'Autojuhtide registreerimine / laadimine')">Autojuht / Laadimine (A)</button>
      <button onclick="takeTicket('E', 'eCMR ja tollidokumendid')">eCMR / Toll (E)</button>
    </div>
    <div id="ticketResult"></div>

    <h3>2. Kontrolli saadetise staatust (eCMR)</h3>
    <input id="orderInput" placeholder="Sisesta nr (nt ECMR-2026-101)" value="ECMR-2026-101" />
    <button onclick="checkOrder()">Kontrolli</button>
    <div id="orderResult"></div>

    <h3>3. Viimased väljastatud piletid</h3>
    <div id="ticketList" class="meta">Laadin...</div>
  </div>

  <script>
    async function takeTicket(prefix, service) {
      const res = await fetch('/api/tickets', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({prefix, service})
      });
      const data = await res.json();
      document.getElementById('ticketResult').innerHTML =
        `<div class="card"><strong>Sinu pilet: ${data.ticket_number}</strong><br>${data.service} (${data.issued_at})</div>`;
      loadTickets();
    }

    async function checkOrder() {
      const id = document.getElementById('orderInput').value.trim();
      const res = await fetch('/api/track/' + encodeURIComponent(id));
      const data = await res.json();
      if (res.ok) {
        document.getElementById('orderResult').innerHTML =
          `<div class="card"><strong>${data.id}</strong> — ${data.client}<br>Marsruut: ${data.route} | Veok: ${data.truck} | Staatus: <strong>${data.status}</strong></div>`;
      } else {
        document.getElementById('orderResult').innerHTML = `<div class="card">${data.error}</div>`;
      }
    }

    async function loadTickets() {
      const res = await fetch('/api/tickets');
      const data = await res.json();
      if (!data.tickets.length) {
        document.getElementById('ticketList').innerText = 'Pileteid pole veel võetud.';
        return;
      }
      document.getElementById('ticketList').innerHTML = data.tickets.slice(-5).reverse()
        .map(t => `<div><strong>${t.ticket_number}</strong> — ${t.service} (${t.issued_at})</div>`).join('');
    }
    loadTickets();
  </script>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(KIOSK_HTML)


@app.route("/api/tickets", methods=["GET", "POST"])
def handle_tickets():
    if request.method == "POST":
        body = request.get_json(force=True)
        prefix = body.get("prefix", "K")
        if prefix not in counters:
            prefix = "K"
        counters[prefix] += 1
        ticket = {
            "ticket_number": f"{prefix}-{counters[prefix]}",
            "service": body.get("service", "Üldteenindus"),
            "issued_at": datetime.now().strftime("%H:%M:%S")
        }
        tickets.append(ticket)
        return jsonify(ticket), 201
    return jsonify({"os": "AlmaLinux 9", "total": len(tickets), "tickets": tickets})


@app.route("/api/track/<order_id>")
def track_order(order_id):
    try:
        r = requests.get(f"{TMS_URL}/orders/{order_id}", timeout=3)
        return (r.text, r.status_code, {"Content-Type": "application/json"})
    except Exception as e:
        return jsonify({"error": f"TMS teenus pole kättesaadav: {e}"}), 502


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8090)
