
const http = require("http");

const PORT = process.env.PORT || 3000;

const server = http.createServer((req, res) => {
    res.setHeader("Content-Type", "application/json");

    if (req.method === "GET" && req.url === "/") {
        res.writeHead(200);
        return res.end(JSON.stringify({
            message: "Docker and Nginx Hardening Lab API is running"
        }));
    }

    if (req.method === "GET" && req.url === "/health") {
        res.writeHead(200);
        return res.end(JSON.stringify({
            status: "healthy"
        }));
    }

    if (req.method === "POST" && req.url === "/api/auth/login") {
        let body = "";

        req.on("data", chunk => {
            body += chunk;

            if (body.length > 10000) {
                req.destroy();
            }
        });

        req.on("end", () => {
            res.writeHead(200);
            res.end(JSON.stringify({
                message: "Training login endpoint reached",
                note: "This is a demo endpoint, not real authentication."
            }));
        });

        return;
    }

    res.writeHead(404);
    res.end(JSON.stringify({
        error: "Not found"
    }));
});

server.listen(PORT, "0.0.0.0", () => {
    console.log(`Training API listening on port ${PORT}`);
});
