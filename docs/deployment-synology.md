# Local Development & Synology DS216+II Deployment

This guide covers developing and testing `monitor` locally without rebuilding Docker images on every change, previewing documentation locally, and deploying to a **Synology DS216+II** (`x86_64`, 8 GB RAM) via Container Manager.

---

## 1. Local Development Workflow (No Docker Required)

Run the application directly in a Python virtual environment against a gitignored `./data` directory.

### Initial Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e ".[dev,docs]"
cp .env.example .env
```

Generate a local Fernet master key and set `MONITOR_DATA_DIR=./data` in `.env`:

```bash
python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

Example `.env` for local development:

```ini
TZ=Asia/Ho_Chi_Minh
MONITOR_DATA_DIR=./data
MONITOR_PORT=8080
MONITOR_SECRET_KEY=<paste-generated-fernet-key>
```

### Fast Iterative Testing Loop

1. **Unit & Mock Integration Tests**:
   ```bash
   pytest
   ```
   *(Before installing external dependencies, stdlib smoke tests also run with `python3 -m unittest discover -s tests -v`.)*

2. **Live Web UI with Hot Reload**:
   ```bash
   uvicorn monitor.main:app --reload --port 8080
   ```
   - Dashboard: `http://localhost:8080`
   - Health check: `http://localhost:8080/health`

3. **Safe Local Email (SMTP) Testing**:
   To test monthly PDF email delivery without sending real emails, run [Mailpit](https://mailpit.axllent.org/) locally (SMTP on `localhost:1025`, web viewer on `http://localhost:8025`).

4. **Preview Documentation Site Locally**:
   ```bash
   mkdocs serve
   ```
   Opens a live-reloading preview of this documentation site at `http://127.0.0.1:8000`.

5. **Pre-Release Container Check**:
   Once a feature works natively, verify the container build locally:
   ```bash
   docker compose up --build
   ```

---

## 2. Deploying on Synology DS216+II

The **Synology DS216+II** runs an Intel Celeron N3060 (`x86_64` / `linux/amd64`) and supports DSM **Container Manager** natively. With 8 GB of RAM installed, `monitor` uses less than 2% of available memory (~70–90 MB).

### Directory Layout on Synology

Create a persistent folder in File Station or via SSH:

```text
/volume1/docker/monitor/
├── compose.yaml
├── .env                  # Host-only secrets (chmod 600)
└── data/                 # Bind-mounted to /data inside the container
    ├── monitor.db        # SQLite database (encrypted credentials + history)
    ├── reports/          # Archived Report_YYYY-MM.pdf files
    └── logs/
```

!!! warning "Container Permissions"
    The container runs as a non-root system user (`monitor`). Ensure `/volume1/docker/monitor/data` is writable by the container user (or adjust ownership after first directory creation).

### `compose.yaml` for Synology Container Manager

In DSM **Container Manager → Project → Create**, point to `/volume1/docker/monitor` with:

```yaml
services:
  monitor:
    image: ghcr.io/kreier/monitor:latest
    # Or from Docker Hub:
    # image: kreier/monitor:latest
    container_name: monitor
    restart: unless-stopped
    ports:
      - "8080:8080"
    env_file:
      - .env
    volumes:
      - /volume1/docker/monitor/data:/data
```

### Accessing the Web UI on Your LAN

- **Direct LAN URL**: `http://<ds216-lan-ip>:8080`
- **Optional HTTPS via Synology Reverse Proxy**:
  In DSM *Control Panel → Login Portal → Advanced → Reverse Proxy*, map `https://monitor.your-lan-domain` → `http://localhost:8080`. Keep the Web UI restricted to your local network or VPN (Tailscale/WireGuard).

### Backup Checklist

Back up two items together:

1. `/volume1/docker/monitor/data/` (via Synology Hyper Backup or snapshot)
2. `/volume1/docker/monitor/.env` (specifically `MONITOR_SECRET_KEY`, stored safely in your password manager)
