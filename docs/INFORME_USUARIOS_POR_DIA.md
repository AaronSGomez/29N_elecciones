# Informe de Usuarios por Día — Elecciones 29N

- **Última auditoría SOC (Ciclo 24h)**: `2026-11-28 00:30:19 CET`
- **Inicio de contabilización de usuarios del test**: `2026-11-17 21:00:00 CET`
- **Total acumulado de usuarios únicos reales (Solo Humanos)**: **134 usuarios** (`115` con carga completa del Test de 12 Ejes y `19` aperturas parciales desde móvil)
- **Garantía de Privacidad**: El sistema **no almacena respuestas del test ni datos personales** (todo el cálculo se ejecuta en `localStorage` del navegador del usuario). En el traductor público (`frontend/data/soc_public.json`) **jamás se exponen las IPs de los visitantes humanos**.

---

## 1. Balance Diario: Usuarios Legítimos vs. Intentos de Ataque

| Fecha (CET) | Usuarios Humanos (Nuevos) | Carga Completa Test 12 Ejes | Uso Comparador / Promesas | IPs Atacantes Bloqueadas | Peticiones de Ataque Mitigadas |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **2026-11-28** | **0** | 0 | 0 | 1 IPs | 1 reqs |
| **2026-11-27** | **3** | 3 | 0 | 12 IPs | 139 reqs |
| **2026-11-26** | **5** | 2 | 0 | 94 IPs | 1341 reqs |
| **2026-11-25** | **9** | 9 | 0 | 92 IPs | 296 reqs |
| **2026-11-24** | **3** | 3 | 0 | 88 IPs | 161 reqs |
| **2026-11-23** | **2** | 2 | 0 | 103 IPs | 338 reqs |
| **2026-11-22** | **4** | 3 | 0 | 161 IPs | 282 reqs |
| **2026-11-21** | **13** | 9 | 2 | 104 IPs | 206 reqs |
| **2026-11-20** | **5** | 4 | 1 | 90 IPs | 1347 reqs |
| **2026-11-19** | **16** | 11 | 3 | 160 IPs | 437 reqs |
| **2026-11-18** | **58** | 53 | 3 | 179 IPs | 290 reqs |
| **2026-11-17** *(desde 21:00h)* | **16** | 16 | 2 | 208 IPs | 895 reqs |
| **2026-11-16** | **0** | 0 | 0 | 8 IPs | 61 reqs |
| **TOTAL ACUMULADO** | **134 humanos** | **115** | **11** | **1300 IPs** | **5794 reqs** |

---

## 2. Desglose de Usuarios por Día

### 📅 Día 2026-11-27 (3 usuarios humanos únicos)

| # | Red Usuario (IP Anonimizada) | Primera conexión (CET) | Última actividad (CET) | País (Ciudad) | Operador (ISP) | Dispositivo | Reqs | Módulos utilizados |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | `90.167.xxx.xxx` | `2026-11-27 22:46:43` | `2026-11-28 00:10:50` | Spain (Vitoria-Gasteiz) | Orange Espagne SA | iPhone (iOS) | 23 | Test 12 Ejes |
| 2 | `90.167.xxx.xxx` | `2026-11-27 22:46:55` | `2026-11-27 22:46:57` | Spain (Vitoria-Gasteiz) | Orange Espagne SA | iPhone (iOS) | 18 | Test 12 Ejes |
| 3 | `178.139.xxx.xxx` | `2026-11-27 21:38:23` | `2026-11-28 00:27:44` | Spain (Grandas de Salime) | Vodafone Espana S.A.U. | Android | 98 | Test 12 Ejes |

### 📅 Día 2026-11-26 (5 usuarios humanos únicos)

| # | Red Usuario (IP Anonimizada) | Primera conexión (CET) | Última actividad (CET) | País (Ciudad) | Operador (ISP) | Dispositivo | Reqs | Módulos utilizados |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | `79.116.xxx.xxx` | `2026-11-26 10:26:46` | `2026-11-26 10:28:22` | Spain (Seville) | Digi Spain Telecom S.A | Android | 37 | Test 12 Ejes |
| 2 | `212.230.xxx.xxx` | `2026-11-26 10:26:50` | `2026-11-26 10:26:52` | Spain (Manzanares el Real) | Global ISP by PriorityTelecom Spain | Android | 18 | Apertura parcial |
| 3 | `95.169.xxx.xxx` | `2026-11-26 10:27:30` | `2026-11-26 10:27:47` | Spain (Alcobendas) | Xtra Telecom S.A. | Android | 18 | Apertura parcial |
| 4 | `31.4.xxx.xxx` | `2026-11-26 11:31:56` | `2026-11-26 11:31:57` | Spain (Madrid) | Vodafone Espana S.A.U. | iPhone (iOS) | 17 | Test 12 Ejes |
| 5 | `74.7.xxx.xxx` | `2026-11-26 11:58:11` | `2026-11-26 11:58:32` | United States (Atlanta) | Microsoft Corporation | Desktop | 13 | Apertura parcial |

### 📅 Día 2026-11-25 (9 usuarios humanos únicos)

| # | Red Usuario (IP Anonimizada) | Primera conexión (CET) | Última actividad (CET) | País (Ciudad) | Operador (ISP) | Dispositivo | Reqs | Módulos utilizados |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | `69.91.xxx.xxx` | `2026-11-25 08:35:13` | `2026-11-25 08:35:14` | United Kingdom (Leeds) | WiredISP Inc. | Windows PC | 18 | Test 12 Ejes |
| 2 | `95.123.xxx.xxx` | `2026-11-25 09:09:53` | `2026-11-25 10:03:58` | Spain (León) | Telefonica de Espana SAU | iPhone (iOS) | 18 | Test 12 Ejes |
| 3 | `90.167.xxx.xxx` | `2026-11-25 06:00:04` | `2026-11-25 10:26:25` | Spain (Vitoria-Gasteiz) | Orange Espagne SA | iPhone (iOS) | 49 | Test 12 Ejes |
| 4 | `104.28.xxx.xxx` | `2026-11-25 10:32:54` | `2026-11-25 10:32:55` | Spain (Barcelona) | Cloudflare, Inc. | iPhone (iOS) | 18 | Test 12 Ejes |
| 5 | `83.53.xxx.xxx` | `2026-11-25 13:03:07` | `2026-11-25 13:03:08` | Spain (Gijón) | Telefonica de Espana SAU | iPhone (iOS) | 18 | Test 12 Ejes |
| 6 | `84.78.xxx.xxx` | `2026-11-25 13:40:17` | `2026-11-25 13:40:17` | Spain (Madrid) | YIF Network | iPhone (iOS) | 5 | Test 12 Ejes |
| 7 | `84.78.xxx.xxx` | `2026-11-25 15:06:30` | `2026-11-25 15:06:31` | Spain (Madrid) | YIF Network | iPhone (iOS) | 17 | Test 12 Ejes |
| 8 | `79.117.xxx.xxx` | `2026-11-25 21:45:38` | `2026-11-25 21:45:39` | Spain (San Cristóbal de La Laguna) | Digi Spain Telecom S.A | Android | 19 | Test 12 Ejes |
| 9 | `86.127.xxx.xxx` | `2026-11-25 22:10:06` | `2026-11-25 22:10:06` | Spain (Alcobendas) | DIGI SPAIN TELECOM | Android | 19 | Test 12 Ejes |

### 📅 Día 2026-11-24 (3 usuarios humanos únicos)

| # | Red Usuario (IP Anonimizada) | Primera conexión (CET) | Última actividad (CET) | País (Ciudad) | Operador (ISP) | Dispositivo | Reqs | Módulos utilizados |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | `80.58.xxx.xxx` | `2026-11-24 15:48:43` | `2026-11-24 15:48:47` | Spain (Montcada i Reixac) | Telefonica de Espana SAU | Windows PC | 18 | Test 12 Ejes |
| 2 | `85.61.xxx.xxx` | `2026-11-24 21:20:00` | `2026-11-24 21:20:01` | Spain (Tolosa) | UNI2 | iPhone (iOS) | 17 | Test 12 Ejes |
| 3 | `46.136.xxx.xxx` | `2026-11-24 21:20:55` | `2026-11-24 21:20:56` | Spain (Madrid) | Vodafone Espana S.A.U. | Android | 17 | Test 12 Ejes |

### 📅 Día 2026-11-23 (2 usuarios humanos únicos)

| # | Red Usuario (IP Anonimizada) | Primera conexión (CET) | Última actividad (CET) | País (Ciudad) | Operador (ISP) | Dispositivo | Reqs | Módulos utilizados |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | `212.231.xxx.xxx` | `2026-11-23 12:50:56` | `2026-11-23 12:50:57` | Spain (Barcelona) | Xtra Telecom S.A | iPhone (iOS) | 17 | Test 12 Ejes |
| 2 | `88.29.xxx.xxx` | `2026-11-23 14:31:07` | `2026-11-23 14:31:08` | Spain (León) | Telefonica De Espana S.A.U. | iPhone (iOS) | 17 | Test 12 Ejes |

### 📅 Día 2026-11-22 (4 usuarios humanos únicos)

| # | Red Usuario (IP Anonimizada) | Primera conexión (CET) | Última actividad (CET) | País (Ciudad) | Operador (ISP) | Dispositivo | Reqs | Módulos utilizados |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | `79.113.xxx.xxx` | `2026-11-22 01:57:47` | `2026-11-22 01:57:48` | Spain (Cubelles) | Digi Spain Telecom S.L | Android | 16 | Test 12 Ejes |
| 2 | `66.249.xxx.xxx` | `2026-11-22 02:03:40` | `2026-11-22 02:03:40` | United States (Mountain View) | Google LLC | Android | 9 | Test 12 Ejes |
| 3 | `66.249.xxx.xxx` | `2026-11-22 04:04:47` | `2026-11-22 04:04:47` | United States (Mountain View) | Google LLC | Android | 4 | Apertura parcial |
| 4 | `46.222.xxx.xxx` | `2026-11-22 14:11:05` | `2026-11-22 14:11:20` | Spain (Talamanca de Jarama) | XFERA Moviles S.A | Android | 22 | Test 12 Ejes |

### 📅 Día 2026-11-21 (13 usuarios humanos únicos)

| # | Red Usuario (IP Anonimizada) | Primera conexión (CET) | Última actividad (CET) | País (Ciudad) | Operador (ISP) | Dispositivo | Reqs | Módulos utilizados |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | `110.239.xxx.xxx` | `2026-11-21 03:14:35` | `2026-11-21 03:14:40` | United Kingdom (City of London) | HostRoyale Technologies Pvt Ltd | Linux PC | 18 | Apertura parcial |
| 2 | `205.188.xxx.xxx` | `2026-11-21 03:20:05` | `2026-11-21 03:20:08` | Canada (Toronto) | Datacamp Limited | iPhone (iOS) | 18 | Apertura parcial |
| 3 | `5.102.xxx.xxx` | `2026-11-21 06:46:30` | `2026-11-26 04:50:28` | United Kingdom (Maidstone) | CustodianDC Limited | Windows PC | 90 | Test 12 Ejes, Metodología |
| 4 | `5.102.xxx.xxx` | `2026-11-21 06:46:30` | `2026-11-26 04:50:19` | United Kingdom (Maidstone) | CustodianDC Limited | Windows PC | 42 | Test 12 Ejes |
| 5 | `5.102.xxx.xxx` | `2026-11-21 06:46:30` | `2026-11-26 04:50:28` | United Kingdom (Maidstone) | CustodianDC Limited | Windows PC | 33 | Test 12 Ejes, Metodología |
| 6 | `72.152.xxx.xxx` | `2026-11-21 12:34:45` | `2026-11-21 12:35:01` | United States (Des Moines) | Microsoft Corporation | Windows PC | 23 | Apertura parcial |
| 7 | `15.235.xxx.xxx` | `2026-11-21 13:12:51` | `2026-11-21 13:12:52` | Singapore (Singapore) | OVH SAS | Linux PC | 13 | Apertura parcial |
| 8 | `178.139.xxx.xxx` | `2026-11-21 14:10:02` | `2026-11-24 12:30:39` | Spain (Mieres) | Vodafone Espana S.A.U. | Android | 153 | Test 12 Ejes, Comparador, Promesas |
| 9 | `79.116.xxx.xxx` | `2026-11-21 15:32:51` | `2026-11-21 15:32:52` | Spain (Oviedo) | Digi Spain Telecom S.A | Android | 19 | Test 12 Ejes |
| 10 | `83.53.xxx.xxx` | `2026-11-21 16:06:25` | `2026-11-22 10:09:47` | Spain (Gijón) | Telefonica de Espana SAU | iPhone (iOS) | 61 | Test 12 Ejes, Comparador |
| 11 | `85.52.xxx.xxx` | `2026-11-21 16:28:53` | `2026-11-21 16:28:54` | Spain (Seville) | UNI2 | Android | 19 | Test 12 Ejes |
| 12 | `46.222.xxx.xxx` | `2026-11-21 18:20:58` | `2026-11-21 18:21:01` | Spain (Pontevedra) | XFERA Moviles S.A | Android | 17 | Test 12 Ejes |
| 13 | `85.87.xxx.xxx` | `2026-11-21 22:25:51` | `2026-11-21 22:25:54` | Spain (Barakaldo) | Euskaltel S.A. | Android | 19 | Test 12 Ejes |

### 📅 Día 2026-11-20 (5 usuarios humanos únicos)

| # | Red Usuario (IP Anonimizada) | Primera conexión (CET) | Última actividad (CET) | País (Ciudad) | Operador (ISP) | Dispositivo | Reqs | Módulos utilizados |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | `95.127.xxx.xxx` | `2026-11-20 10:58:33` | `2026-11-20 10:58:53` | Spain (Madrid) | Telefonica De Espana S.A.U. | Android | 21 | Test 12 Ejes, Comparador |
| 2 | `89.34.xxx.xxx` | `2026-11-20 11:25:26` | `2026-11-20 11:25:35` | United States (San Francisco) | HostRoyale Technologies Pvt Ltd | Linux PC | 18 | Test 12 Ejes |
| 3 | `79.117.xxx.xxx` | `2026-11-20 13:17:51` | `2026-11-20 13:17:51` | Spain (Guadalajara) | Digi Spain Telecom S.A | Windows PC | 8 | Apertura parcial |
| 4 | `90.160.xxx.xxx` | `2026-11-20 22:27:31` | `2026-11-20 22:27:31` | Spain (Valladolid) | UNI2 | iPhone (iOS) | 11 | Test 12 Ejes |
| 5 | `178.139.xxx.xxx` | `2026-11-20 23:51:59` | `2026-11-21 03:15:16` | Spain (Hellín) | Vodafone Espana S.A.U. | Android | 36 | Test 12 Ejes |

### 📅 Día 2026-11-19 (16 usuarios humanos únicos)

| # | Red Usuario (IP Anonimizada) | Primera conexión (CET) | Última actividad (CET) | País (Ciudad) | Operador (ISP) | Dispositivo | Reqs | Módulos utilizados |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | `5.40.xxx.xxx` | `2026-11-19 08:34:51` | `2026-11-19 08:36:57` | Spain (Gijón) | VODAFONE ONO, S.A. | Windows PC | 27 | Test 12 Ejes |
| 2 | `83.37.xxx.xxx` | `2026-11-19 08:38:15` | `2026-11-19 08:41:13` | Spain (Rois) | Telefonica de Espana SAU | iPhone (iOS) | 19 | Test 12 Ejes |
| 3 | `66.249.xxx.xxx` | `2026-11-19 09:12:30` | `2026-11-19 09:12:31` | United States (Mountain View) | Google LLC | Android | 3 | Apertura parcial |
| 4 | `66.249.xxx.xxx` | `2026-11-19 09:12:30` | `2026-11-19 09:12:31` | United States (Mountain View) | Google LLC | Android | 4 | Apertura parcial |
| 5 | `66.249.xxx.xxx` | `2026-11-19 09:12:31` | `2026-11-19 09:12:31` | United States (Mountain View) | Google LLC | Android | 7 | Apertura parcial |
| 6 | `95.60.xxx.xxx` | `2026-11-19 10:18:35` | `2026-11-19 10:37:18` | Spain (Lleida) | Comunitel Global | Android | 23 | Test 12 Ejes, Comparador |
| 7 | `188.26.xxx.xxx` | `2026-11-19 10:21:41` | `2026-11-19 10:21:59` | Spain (Madrid) | Digi Spain Telecom S.A | Mac | 23 | Test 12 Ejes, Comparador |
| 8 | `81.36.xxx.xxx` | `2026-11-19 10:45:42` | `2026-11-19 10:45:42` | Spain (Seville) | Telefonica de Espana SAU | Windows PC | 18 | Test 12 Ejes |
| 9 | `84.122.xxx.xxx` | `2026-11-19 11:06:07` | `2026-11-19 11:06:10` | Spain (Motril) | Ono | Linux PC | 21 | Test 12 Ejes |
| 10 | `83.53.xxx.xxx` | `2026-11-19 13:49:04` | `2026-11-19 15:05:58` | Spain (Gijón) | Telefonica de Espana SAU | Mac | 20 | Test 12 Ejes, Comparador |
| 11 | `79.117.xxx.xxx` | `2026-11-19 15:44:59` | `2026-11-19 16:09:20` | Spain (Santa Cruz de Tenerife) | Digi Spain Telecom S.A | Android | 26 | Test 12 Ejes |
| 12 | `37.29.xxx.xxx` | `2026-11-19 16:56:28` | `2026-11-19 16:56:48` | Spain (Benidorm) | XFERA Moviles S.A | Android | 23 | Test 12 Ejes |
| 13 | `66.249.xxx.xxx` | `2026-11-19 17:34:20` | `2026-11-24 12:30:31` | United States (Mountain View) | Google LLC | Android | 13 | Apertura parcial |
| 14 | `46.253.xxx.xxx` | `2026-11-19 23:57:01` | `2026-11-19 23:57:18` | Spain (Vic) | Gurbtec Iguana Telecom SL | iPhone (iOS) | 17 | Test 12 Ejes |
| 15 | `66.249.xxx.xxx` | `2026-11-19 17:34:21` | `2026-11-22 02:03:40` | United States (Mountain View) | Google LLC | Android | 9 | Test 12 Ejes |
| 16 | `66.249.xxx.xxx` | `2026-11-19 09:12:30` | `2026-11-22 04:04:47` | United States (Mountain View) | Google LLC | Android | 6 | Apertura parcial |

### 📅 Día 2026-11-18 (58 usuarios humanos únicos)

| # | Red Usuario (IP Anonimizada) | Primera conexión (CET) | Última actividad (CET) | País (Ciudad) | Operador (ISP) | Dispositivo | Reqs | Módulos utilizados |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | `79.116.xxx.xxx` | `2026-11-18 00:05:04` | `2026-11-18 00:06:27` | Spain (Oviedo) | Digi Spain Telecom S.A | Android | 18 | Test 12 Ejes |
| 2 | `135.136.xxx.xxx` | `2026-11-18 02:51:13` | `2026-11-18 02:51:14` | Spain (Madrid) | M247 Europe Madrid | Linux PC | 15 | Test 12 Ejes |
| 3 | `47.60.xxx.xxx` | `2026-11-18 07:57:51` | `2026-11-18 08:19:09` | Spain (Madrid) | Vodafone Global Enterprise Inc. | Android | 23 | Test 12 Ejes |
| 4 | `79.116.xxx.xxx` | `2026-11-18 08:18:26` | `2026-11-18 08:18:27` | Spain (Gijón) | Digi Spain Telecom S.A | Android | 16 | Test 12 Ejes |
| 5 | `213.98.xxx.xxx` | `2026-11-18 08:20:18` | `2026-11-23 13:44:38` | Spain (Torrejón de Ardoz) | Telefonica de Espana SAU | iPhone (iOS) | 16 | Test 12 Ejes |
| 6 | `31.4.xxx.xxx` | `2026-11-18 08:20:29` | `2026-11-18 08:20:29` | Spain (Camargo) | Vodafone Espana S.A.U. | iPhone (iOS) | 15 | Test 12 Ejes |
| 7 | `47.60.xxx.xxx` | `2026-11-18 08:20:34` | `2026-11-18 08:20:35` | Spain (Barcelona) | Vodafone Global Enterprise Inc. | Android | 16 | Test 12 Ejes |
| 8 | `79.116.xxx.xxx` | `2026-11-18 08:21:09` | `2026-11-18 09:31:05` | Spain (Alosno) | Digi Spain Telecom S.A | Android | 16 | Test 12 Ejes |
| 9 | `178.139.xxx.xxx` | `2026-11-18 08:24:41` | `2026-11-18 11:08:47` | Spain (Ferrol) | Vodafone Espana S.A.U. | iPhone (iOS) | 30 | Test 12 Ejes |
| 10 | `31.221.xxx.xxx` | `2026-11-18 08:25:18` | `2026-11-18 08:25:19` | Spain (Gaucín) | XFERA Moviles S.A | iPhone (iOS) | 3 | Apertura parcial |
| 11 | `79.113.xxx.xxx` | `2026-11-18 08:26:59` | `2026-11-18 08:27:00` | Spain (Valencia) | Digi Spain Telecom S.L | Android | 16 | Test 12 Ejes |
| 12 | `46.222.xxx.xxx` | `2026-11-18 08:27:13` | `2026-11-18 08:27:20` | Spain (Madrid) | XFERA Moviles S.A | Android | 16 | Test 12 Ejes |
| 13 | `178.139.xxx.xxx` | `2026-11-18 08:27:31` | `2026-11-18 08:27:36` | Spain (Carrión de los Céspedes) | Vodafone Espana S.A.U. | Android | 16 | Test 12 Ejes |
| 14 | `95.124.xxx.xxx` | `2026-11-18 08:27:36` | `2026-11-18 08:27:38` | Spain (Madrid) | Telefonica De Espana S.A.U. | iPhone (iOS) | 15 | Test 12 Ejes |
| 15 | `31.4.xxx.xxx` | `2026-11-18 08:31:10` | `2026-11-18 08:36:38` | Spain (Valdezorras) | Vodafone Espana S.A.U. | iPhone (iOS) | 16 | Test 12 Ejes |
| 16 | `79.117.xxx.xxx` | `2026-11-18 08:31:31` | `2026-11-18 08:31:37` | Spain (Castelló de la Plana) | Digi Spain Telecom S.A | iPhone (iOS) | 15 | Test 12 Ejes |
| 17 | `47.60.xxx.xxx` | `2026-11-18 08:35:25` | `2026-11-18 08:35:25` | Spain (Madrid) | Vodafone Global Enterprise Inc. | Android | 16 | Test 12 Ejes |
| 18 | `31.4.xxx.xxx` | `2026-11-18 08:35:38` | `2026-11-18 08:35:38` | Spain (Madrid) | Vodafone Espana S.A.U. | iPhone (iOS) | 15 | Test 12 Ejes |
| 19 | `79.113.xxx.xxx` | `2026-11-18 08:39:33` | `2026-11-18 08:39:36` | Spain (Segundo Ensanche) | Digi Spain Telecom S.L | iPhone (iOS) | 14 | Test 12 Ejes |
| 20 | `95.22.xxx.xxx` | `2026-11-18 08:41:01` | `2026-11-18 09:10:44` | Spain (Puertollano) | Orange Spain | Android | 17 | Test 12 Ejes |
| 21 | `46.222.xxx.xxx` | `2026-11-18 08:41:14` | `2026-11-18 09:10:21` | Spain (Madrid) | XFERA Moviles S.A | Android | 17 | Test 12 Ejes |
| 22 | `95.22.xxx.xxx` | `2026-11-18 09:00:22` | `2026-11-18 09:00:22` | Spain (Madrid) | Orange Spain | Android | 16 | Test 12 Ejes |
| 23 | `79.113.xxx.xxx` | `2026-11-18 09:00:57` | `2026-11-18 09:07:41` | Spain (Madrid) | Digi Spain Telecom S.L | Android | 13 | Test 12 Ejes |
| 24 | `80.29.xxx.xxx` | `2026-11-18 09:12:20` | `2026-11-18 09:12:25` | Spain (Madrid) | Telefonica De Espana S.A.U. | Android | 4 | Apertura parcial |
| 25 | `83.55.xxx.xxx` | `2026-11-18 09:12:48` | `2026-11-18 09:12:48` | Spain (Oviedo) | Telefonica de Espana SAU | Android | 16 | Test 12 Ejes |
| 26 | `46.222.xxx.xxx` | `2026-11-18 09:18:26` | `2026-11-18 09:18:26` | Spain (Vigo) | XFERA Moviles S.A | Android | 16 | Test 12 Ejes |
| 27 | `195.64.xxx.xxx` | `2026-11-18 09:35:10` | `2026-11-18 09:35:11` | Norway (Oslo) | Blix Solutions AS | Windows PC | 16 | Test 12 Ejes |
| 28 | `79.116.xxx.xxx` | `2026-11-18 09:44:35` | `2026-11-18 09:44:35` | Spain (Castellfollit de la Roca) | Digi Spain Telecom S.A | Android | 16 | Test 12 Ejes |
| 29 | `79.117.xxx.xxx` | `2026-11-18 10:15:21` | `2026-11-18 10:15:21` | Spain (Torre del Mar) | Digi Spain Telecom S.A | Linux PC | 15 | Test 12 Ejes |
| 30 | `77.224.xxx.xxx` | `2026-11-18 10:37:30` | `2026-11-18 10:37:30` | Spain (Gijón) | IPCOM | Android | 16 | Test 12 Ejes |
| 31 | `46.27.xxx.xxx` | `2026-11-18 10:39:58` | `2026-11-18 10:40:29` | Spain (Marchamalo) | Vodafone-BB Global | iPhone (iOS) | 19 | Test 12 Ejes, Comparador |
| 32 | `178.139.xxx.xxx` | `2026-11-18 10:47:03` | `2026-11-18 10:47:04` | Spain (Gijón) | Vodafone Espana S.A.U. | iPhone (iOS) | 15 | Test 12 Ejes |
| 33 | `81.9.xxx.xxx` | `2026-11-18 10:48:25` | `2026-11-18 10:48:26` | Spain (Barakaldo) | Euskaltel S.A. | Android | 14 | Test 12 Ejes |
| 34 | `35.89.xxx.xxx` | `2026-11-18 11:12:19` | `2026-11-18 11:12:25` | United States (Boardman) | Amazon.com, Inc. | Android | 30 | Test 12 Ejes |
| 35 | `83.43.xxx.xxx` | `2026-11-18 11:13:57` | `2026-11-18 11:13:57` | Spain (Tortosa) | Telefonica de Espana SAU | Android | 16 | Test 12 Ejes |
| 36 | `79.117.xxx.xxx` | `2026-11-18 11:19:48` | `2026-11-18 11:19:48` | Spain (Torremolinos) | Digi Spain Telecom S.A | Android | 16 | Test 12 Ejes |
| 37 | `104.28.xxx.xxx` | `2026-11-18 11:20:47` | `2026-11-18 11:20:47` | Spain (Bilbao) | Cloudflare, Inc. | iPhone (iOS) | 15 | Test 12 Ejes |
| 38 | `150.214.xxx.xxx` | `2026-11-18 11:43:18` | `2026-11-18 12:08:45` | Spain (Huelva) | Centro Informatico Cientifico de Andalucia - CICA | Windows PC | 30 | Test 12 Ejes |
| 39 | `79.116.xxx.xxx` | `2026-11-18 11:50:37` | `2026-11-18 11:50:38` | Spain (Barakaldo) | Digi Spain Telecom S.A | Android | 16 | Test 12 Ejes |
| 40 | `139.47.xxx.xxx` | `2026-11-18 11:55:09` | `2026-11-18 11:55:10` | Spain (Madrid) | Xtra Telecom S.A. | Android | 16 | Test 12 Ejes |
| 41 | `31.4.xxx.xxx` | `2026-11-18 12:02:00` | `2026-11-18 12:02:01` | Spain (Tarragona) | VODAFONE-NETWORK | Android | 16 | Test 12 Ejes |
| 42 | `31.4.xxx.xxx` | `2026-11-18 12:17:31` | `2026-11-18 12:17:32` | Spain (Ciudad Lineal) | Vodafone Espana S.A.U. | Windows PC | 23 | Test 12 Ejes |
| 43 | `213.94.xxx.xxx` | `2026-11-18 12:23:53` | `2026-11-18 12:24:39` | Spain (Madrid) | Ibercom Telecom | iPhone (iOS) | 18 | Test 12 Ejes, Comparador |
| 44 | `79.117.xxx.xxx` | `2026-11-18 12:50:11` | `2026-11-18 12:50:12` | Spain (Oviedo) | Digi Spain Telecom S.A | iPhone (iOS) | 14 | Test 12 Ejes |
| 45 | `79.117.xxx.xxx` | `2026-11-18 13:01:22` | `2026-11-18 13:01:22` | Spain (Gijón) | Digi Spain Telecom S.A | Android | 14 | Test 12 Ejes |
| 46 | `176.83.xxx.xxx` | `2026-11-18 13:25:33` | `2026-11-18 13:25:35` | Spain (Alcantarilla) | Telefonica De Espana S.A.U. | Android | 16 | Test 12 Ejes |
| 47 | `88.28.xxx.xxx` | `2026-11-18 15:04:55` | `2026-11-18 15:04:55` | Spain (Madrid) | Telefonica De Espana | Android | 16 | Test 12 Ejes |
| 48 | `212.106.xxx.xxx` | `2026-11-18 16:52:40` | `2026-11-18 16:52:42` | Spain (Alcobendas) | Jazz Telecom S.A. | Android | 10 | Apertura parcial |
| 49 | `84.78.xxx.xxx` | `2026-11-18 17:30:17` | `2026-11-18 17:31:08` | Spain (Madrid) | YIF Network | Android | 20 | Test 12 Ejes |
| 50 | `79.146.xxx.xxx` | `2026-11-18 19:03:30` | `2026-11-18 19:03:31` | Spain (Aranjuez) | RIMA (Red IP Multi Acceso) | Windows PC | 18 | Test 12 Ejes |
| 51 | `79.113.xxx.xxx` | `2026-11-18 19:41:19` | `2026-11-18 19:41:33` | Spain (Güimar) | Digi Spain Telecom S.L | Android | 22 | Test 12 Ejes, Comparador |
| 52 | `178.139.xxx.xxx` | `2026-11-18 19:25:16` | `2026-11-20 15:42:54` | Spain (Cuenca) | Vodafone Espana S.A.U. | Android | 179 | Test 12 Ejes |
| 53 | `146.70.xxx.xxx` | `2026-11-18 21:00:34` | `2026-11-25 14:22:32` | Switzerland (Zurich) | M247 Europe SRL | Android | 117 | Test 12 Ejes |
| 54 | `79.116.xxx.xxx` | `2026-11-18 21:06:28` | `2026-11-18 21:06:37` | Spain (Torrejón de Ardoz) | Digi Spain Telecom S.A | Linux PC | 21 | Test 12 Ejes |
| 55 | `47.60.xxx.xxx` | `2026-11-18 22:02:05` | `2026-11-18 22:02:06` | Spain (Castrillo del Val) | Vodafone Global Enterprise Inc. | Android | 18 | Apertura parcial |
| 56 | `79.116.xxx.xxx` | `2026-11-18 23:51:35` | `2026-11-19 13:14:10` | Spain (Madrid) | Digi Spain Telecom S.A | iPhone (iOS) | 22 | Test 12 Ejes |
| 57 | `66.249.xxx.xxx` | `2026-11-18 22:02:07` | `2026-11-22 04:04:47` | United States (Mountain View) | Google LLC | Android | 11 | Apertura parcial |
| 58 | `104.28.xxx.xxx` | `2026-11-18 14:17:06` | `2026-11-25 22:22:20` | Spain (Bilbao) | Cloudflare, Inc. | iPhone (iOS) | 16 | Test 12 Ejes |

### 📅 Día 2026-11-17 (16 usuarios humanos únicos)

| # | Red Usuario (IP Anonimizada) | Primera conexión (CET) | Última actividad (CET) | País (Ciudad) | Operador (ISP) | Dispositivo | Reqs | Módulos utilizados |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | `178.139.xxx.xxx` | `2026-11-17 21:05:39` | `2026-11-18 14:16:30` | Spain (Córdoba) | Vodafone Espana S.A.U. | Android | 183 | Test 12 Ejes, Comparador, Promesas |
| 2 | `83.54.xxx.xxx` | `2026-11-17 21:17:55` | `2026-11-23 06:04:00` | Spain (Oviedo) | Telefonica de Espana SAU | Android | 19 | Test 12 Ejes |
| 3 | `178.139.xxx.xxx` | `2026-11-17 21:22:09` | `2026-11-18 07:48:03` | Spain (Ibiza Town) | Vodafone Espana S.A.U. | Android | 46 | Test 12 Ejes, Comparador, Metodología |
| 4 | `81.9.xxx.xxx` | `2026-11-17 21:25:45` | `2026-11-17 21:25:47` | Spain (Oviedo) | Euskaltel S.A. | Android | 16 | Test 12 Ejes |
| 5 | `31.4.xxx.xxx` | `2026-11-17 21:26:12` | `2026-11-17 21:26:13` | Spain (Madrid) | Vodafone Espana S.A.U. | Android | 16 | Test 12 Ejes |
| 6 | `87.20.xxx.xxx` | `2026-11-17 21:28:39` | `2026-11-17 21:28:39` | Italy (Rome) | Telecom Italia S.p.A. TIN EASY LITE | Android | 16 | Test 12 Ejes |
| 7 | `151.5.xxx.xxx` | `2026-11-17 21:28:42` | `2026-11-17 21:28:44` | Italy (Rho) | INFOSTRADA | Android | 15 | Test 12 Ejes |
| 8 | `91.81.xxx.xxx` | `2026-11-17 21:28:58` | `2026-11-17 21:29:00` | Italy (Milan) | VODAFONE | Android | 15 | Test 12 Ejes |
| 9 | `85.152.xxx.xxx` | `2026-11-17 21:44:38` | `2026-11-17 23:18:53` | Spain (Gijón) | R Cable y Telecable Telecomunicaciones, S.A.U. | Android | 47 | Test 12 Ejes |
| 10 | `88.27.xxx.xxx` | `2026-11-17 21:52:05` | `2026-11-18 17:05:32` | Spain (El Escorial) | Telefonica de Espana SAU | iPhone (iOS) | 34 | Test 12 Ejes |
| 11 | `77.229.xxx.xxx` | `2026-11-17 21:59:46` | `2026-11-17 21:59:47` | Spain (Alicante) | Comunitel Global | Android | 16 | Test 12 Ejes |
| 12 | `83.54.xxx.xxx` | `2026-11-17 22:04:27` | `2026-11-18 07:18:03` | Spain (Oviedo) | Telefonica de Espana SAU | iPhone (iOS) | 17 | Test 12 Ejes |
| 13 | `79.116.xxx.xxx` | `2026-11-17 22:05:58` | `2026-11-18 08:19:04` | Spain (Sant Boi de Llobregat) | Digi Spain Telecom S.A | Android | 30 | Test 12 Ejes |
| 14 | `149.74.xxx.xxx` | `2026-11-17 22:23:20` | `2026-11-28 00:10:07` | Spain (Gijón) | Orange Espagne SA | iPhone (iOS) | 207 | Test 12 Ejes |
| 15 | `79.116.xxx.xxx` | `2026-11-17 22:41:45` | `2026-11-18 22:03:24` | Spain (Oviedo) | Digi Spain Telecom S.A | Android | 34 | Test 12 Ejes |
| 16 | `31.4.xxx.xxx` | `2026-11-17 23:05:30` | `2026-11-17 23:21:15` | Spain (Madrid) | Vodafone Espana S.A.U. | Android | 30 | Test 12 Ejes |

---

## 3. Bots Oficiales de Previsualización e Indexación (Excluidos del Contador Humano)

| IP | Fecha/Hora (CET) | Servicio / User-Agent | Función en la plataforma |
| :--- | :--- | :--- | :--- |
| `108.174.5.113` | `2026-11-18 09:35:27` | `LinkedInBot/1.0` | Generación de tarjeta OpenGraph al compartir en LinkedIn |
| `103.20.93.40` | `2026-11-18 09:35:29` | `LinkedInBot/1.0` | Descarga de imagen `/og-29n.png` para publicación en LinkedIn |
| `72.152.84.15` | `2026-11-18 09:37:23` | `Microsoft Corp (Azure)` | Verificación de enlace saliente de LinkedIn |
| `103.20.93.12` | `2026-11-18 09:45:36` | `LinkedInBot/1.0` | Refresco de tarjeta OpenGraph en LinkedIn |
| `34.145.33.117` | `2026-11-18 04:58:43` | `Google LLC` | Rastreo de portada y `metodologia.html` |

---

## 4. Bitácora de Auditorías SOC (Ciclo 24h)

| Fecha/Hora Corte (CET) | Usuarios Humanos | Atacantes Bloqueados | Acción Ejecutada |
| :--- | :---: | :---: | :--- |
| `2026-11-28 00:30:19` | **134** | **1300 IPs + 7 Subredes CIDR** | Sincronización de traductor JSON (`soc_public.json`), bloqueo en `BLOCKLIST_29N` + Nginx y actualización de informes. |
