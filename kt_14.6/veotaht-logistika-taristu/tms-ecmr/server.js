const http = require("http");

const orders = [
  { id: "ECMR-2026-101", client: "Baltic ColdChain OÜ", route: "Tallinn -> Helsingi", truck: "EE-999-VEO", status: "TEEL" },
  { id: "ECMR-2026-102", client: "Nordic Timber AB", route: "Tartu -> Stockholm", truck: "EE-450-VEO", status: "LAADIMISEL" },
  { id: "ECMR-2026-103", client: "Põhja Kaubandus AS", route: "Pärnu -> Riia", truck: "EE-112-VEO", status: "TERMINALIS" }
];

const server = http.createServer((req, res) => {
  res.setHeader("Content-Type", "application/json; charset=utf-8");

  if (req.url === "/orders" && req.method === "GET") {
    res.end(JSON.stringify({ service: "TähtKaart TMS & eCMR", os: "Debian 12 + Node.js 22", orders }));
    return;
  }

  if (req.url.startsWith("/orders/") && req.method === "GET") {
    const id = req.url.split("/")[2];
    const found = orders.find(o => o.id === id);
    if (!found) {
      res.statusCode = 404;
      res.end(JSON.stringify({ error: "Veoselehte ei leitud" }));
      return;
    }
    res.end(JSON.stringify(found));
    return;
  }

  res.end(JSON.stringify({
    service: "OÜ VeoTäht TMS & eCMR liides",
    dispatcher_lead: "Kristjan Põder",
    endpoints: ["/orders", "/orders/ECMR-2026-101"]
  }));
});

server.listen(4000, "0.0.0.0", () => {
  console.log("[TMS-eCMR] Kuulab pordil 4000");
});
