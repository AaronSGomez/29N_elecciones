#!/usr/bin/env python3
"""
Notificador Automático de Cambio de IP Pública para Nginx e iptables
--------------------------------------------------------------------
Se ejecuta cada 5 minutos junto con DuckDNS.
1. Detecta la IP pública actual de la Raspberry Pi (api.ipify.org / ifconfig.me).
2. Si la IP pública ha cambiado (o no figura como `allow <IP>;` en Nginx):
   - Añade la nueva IP a ALLOWED_CLIENT_IPS en .env.
   - Escribe `allow <IP>;` en la cabecera de 00_blocklist_ips.conf y elimina cualquier `deny <IP>;`.
   - Elimina cualquier regla DROP para esa IP en iptables (BLOCKLIST_29N, DOCKER-USER, INPUT).
   - Recarga Nginx (`docker exec rpi_nginx_proxy nginx -s reload`).
"""

from datetime import datetime, timedelta, timezone
import os
from pathlib import Path
import subprocess
import urllib.request

ROOT_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = ROOT_DIR / ".env"
STATE_FILE = Path("/tmp/current_wan_ip_29n.txt")


def get_public_ip() -> str | None:
    for url in ("https://api.ipify.org", "https://ifconfig.me/ip"):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "curl/8.0"})
            with urllib.request.urlopen(req, timeout=5) as resp:
                ip = resp.read().decode("utf-8").strip()
                if ip and "." in ip and len(ip) <= 15:
                    return ip
        except Exception:
            continue
    return None


def resolve_nginx_conf_d() -> Path:
    proc = subprocess.run(
        "docker inspect rpi_nginx_proxy --format '{{range .Mounts}}{{if eq .Destination \"/etc/nginx/conf.d\"}}{{.Source}}{{end}}{{end}}'",
        shell=True,
        capture_output=True,
        text=True,
    )
    res = (proc.stdout or "").strip()
    return Path(res) if res else Path("/etc/nginx/conf.d")


def update_env_allowed_ips(new_ip: str) -> None:
    if not ENV_PATH.exists():
        return
    text = ENV_PATH.read_text(encoding="utf-8", errors="replace")
    if new_ip in text:
        return
    lines = []
    for line in text.splitlines():
        if line.startswith("ALLOWED_CLIENT_IPS="):
            line = line.strip() + f",{new_ip}"
        lines.append(line)
    ENV_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def ensure_nginx_and_iptables_allow(new_ip: str) -> bool:
    conf_dir = resolve_nginx_conf_d()
    blocklist_path = conf_dir / "00_blocklist_ips.conf"
    changed = False

    # 1. Remove any DROP rule in iptables for new_ip
    for chain in ("BLOCKLIST_29N", "DOCKER-USER", "INPUT"):
        subprocess.run(
            ["sudo", "iptables", "-D", chain, "-s", new_ip, "-j", "DROP"],
            capture_output=True,
            check=False,
        )

    # 2. Ensure `allow <new_ip>;` is at top of 00_blocklist_ips.conf and no `deny <new_ip>;` exists
    allow_line = f"allow {new_ip};"
    deny_line = f"deny {new_ip};"

    if blocklist_path.exists():
        raw_lines = blocklist_path.read_text(encoding="utf-8", errors="replace").splitlines()
        has_allow = allow_line in [l.strip() for l in raw_lines]
        has_deny = deny_line in [l.strip() for l in raw_lines]

        if not has_allow or has_deny:
            clean_lines = [l for l in raw_lines if l.strip() != deny_line]
            # Insert allow_line right after header comments
            insert_idx = 0
            for i, l in enumerate(clean_lines):
                if l.startswith("#"):
                    insert_idx = i + 1
                else:
                    break
            if not has_allow:
                clean_lines.insert(insert_idx, allow_line)
            blocklist_path.write_text("\n".join(clean_lines) + "\n", encoding="utf-8")
            changed = True
    else:
        blocklist_path.write_text(
            f"# 00_blocklist_ips.conf — Bloqueo Global SOC 29N\n{allow_line}\n",
            encoding="utf-8",
        )
        changed = True

    if changed:
        subprocess.run(
            ["docker", "exec", "rpi_nginx_proxy", "nginx", "-s", "reload"],
            capture_output=True,
            check=False,
        )
    return changed


def main() -> None:
    now_str = datetime.now(timezone(timedelta(hours=1))).strftime("%Y-%m-%d %H:%M:%S")
    new_ip = get_public_ip()
    if not new_ip:
        return

    old_ip = STATE_FILE.read_text(encoding="utf-8").strip() if STATE_FILE.exists() else ""
    update_env_allowed_ips(new_ip)
    nginx_reloaded = ensure_nginx_and_iptables_allow(new_ip)

    if new_ip != old_ip or nginx_reloaded:
        STATE_FILE.write_text(new_ip, encoding="utf-8")
        print(
            f"[{now_str}] [WAN-IP-SYNC] IP pública activa={new_ip} (anterior={old_ip or 'N/A'}) -> Sincronizada en .env, Nginx (allow) e iptables."
        )


if __name__ == "__main__":
    main()
