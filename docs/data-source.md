# VGIAnalyzer — Catálogo de Fuentes de Datos

## Propósito
Documentar **todas** las fuentes de información gratuitas (o con tier gratuito
utilizable) de la industria del videojuego, con sus derechos, requisitos técnicos
y limitaciones. El principio de VGIAnalyzer es:

> Recopilar datos de **todas las fuentes posibles de forma gratuita**, aunque solo
> sea de manera **parcial**. Ninguna fuente gratuita queda fuera del alcance.

Uso previsto: **no comercial pero público** — se comparten datos y analíticas,
sin monetización ni rentabilidad directa. Esto habilita fuentes con licencia
"no-comercial" (IGDB, RAWG, GameBrain, GG.deals…) siempre que se cumpla la
atribución y los términos de cacheo/almacenamiento de cada una.

## Leyenda
- **API key**: necesita credenciales (registrar app/cuenta).
- **OAuth**: flujo de autenticación (p. ej. Twitch).
- **Keyless**: datos públicos sin credential (a veces con rate limit por IP).
- **Free tier**: capa gratuita con cuota.
- **NC**: solo no-comercial. **C**: comercial permitido (o con licencia).
- **Scrape**: sin API oficial; requiere HTML parsing (frágil, no recomendado en v1).

---

## Tabla resumen

| Fuente | Categoría | Auth | Free | Comercial | Rate limit |
|---|---|---|---|---|---|
| IGDB | Catálogo/relaciones | Twitch OAuth | Sí | NC | 4 req/s |
| RAWG | Catálogo | API key | Sí (atrib.) | NC/hobby | ~20k/mes |
| MobyGames | Catálogo/estudios | API key | Sí | Sí (planes) | por plan |
| TheGamesDB | Catálogo/artwork | API key | Sí | — | — |
| Giant Bomb | Catálogo/wiki | API key | Rota* | — | — |
| GameBrain | Catálogo/precio | API key | 50 tok/día | NC | — |
| FreeToGame | F2P | Keyless | Sí | — | fair use |
| GamerPower | Giveaways | Keyless | Sí | — | fair use |
| Wikidata SPARQL | Conocimiento | Keyless | Sí | Sí | por IP |
| OpenJobs | Empresas | Keyless (CSV) | Sí | MIT | — |
| PlayPile | Publishers | Keyless (web) | Sí | — | — |
| Crunchbase | Empresas/funding | API key | Limitado | — | — |
| Wikipedia/DBpedia | Conocimiento | Keyless | Sí | Sí | — |
| Steam Web API | Players/reviews/prec | API key | Sí | Sí | daily quota |
| SteamCharts | Concurrentes | Keyless | Sí | Sí | — |
| oanor SteamCharts API | Concurrentes | API key | 12k/mes | — | 3 req/s |
| SteamSpy | Owners/playtime | API key | Sí (degrad.)| — | — |
| Trends API | Players series | API key | 100/mes | — | — |
| Twitch Helix | Buzz/categoría | OAuth | Sí | Sí | — |
| StreamsCharts | Twitch stats | API key | Top100 free | — | créditos |
| OpenCritic | Críticas | API key | 200/mes | — | 5 req/min |
| Metacritic | Críticas | Scrape/Kaggle | Sí | — | — |
| IsThereAnyDeal | Precios | API key | Sí | Sí | por plan |
| GG.deals | Precios/histórico | API key | Sí (atrib.) | NC | 100/min |
| VGChartz | Ventas | Scrape | Sí | — | — |
| Sensor Tower VGI | Ventas/consola | Demo | No** | Contact | — |
| Gamalytic | Ventas Steam | API key | $25/mo | Sí | 2.5k/día |
| GG Insights | Ventas bulk | CSV | Sí | — | — |
| Kaggle (varios) | Ventas/ratings | Keyless | Sí | por dataset | — |
| Steam Dataset 2025 | PC completo | Keyless | Sí (CC BY) | Sí | — |
| YouTube Data API | Buzz/trailers | API key | Cuota | Sí | cuota |
| Reddit API | Comunidad | OAuth | Sí | Sí | — |
| AppBrain/Trends | Móvil Android | API key | 100/mes | — | — |
| Sensor Tower/AppMagic | Móvil | Demo/limit | Parcial | Contact | — |

\* Giant Bomb: API no disponible (dic. 2025, en rebuild).
\** vginsights.com redirige a Sensor Tower "Request Demo" (ya no free).

---

## A. Catálogos de juegos (metadatos)

### IGDB (Internet Game Database)
- **Datos**: juegos, compañías, franquicias, motores, modos de juego, temas,
  lanzamientos por región/plataforma, DLC, géneros, plataformas, ratings agregados.
- **Acceso**: `POST https://api.igdb.com/v4/<endpoint>`, headers `Client-ID` +
  `Authorization: Bearer <token>`. Auth vía Twitch Developer (OAuth client
  credentials). Lenguaje de consulta **Apicalypse** en el body.
- **Gratis**: Sí, **no-comercial** (Twitch Dev Service Agreement).
- **Rate**: 4 req/segundo.
- **Almacenamiento**: permitido bajo términos NC; cachear agresivamente.
- **Mejor para**: relaciones entre juegos/estudios/franquicias (analítica).

### RAWG
- **Datos**: 500k+ juegos; géneros, tags, developers, publishers, plataformas,
  stores, Metacritic, playtime medio de Steam, ratings, fechas.
- **Acceso**: `GET https://api.rawg.io/api/...?key=API_KEY`. REST simple.
- **Gratis**: Sí con **atribución** (hipervínculo activo). NC para personas;
  comercial hasta 100k MAU / 500k pageviews.
- **Rate**: ~20.000 req/mes (verificar estado actual).
- **Nota**: hubo outage en ago-2026; cachear y tener fallback (IGDB).

### MobyGames
- **Datos**: 327.958 juegos, **62.542 compañías**, 346 plataformas, 230 géneros,
  1.39M personas. Muy fuerte en estudios y metadata histórica.
- **Acceso**: `GET https://api.mobygames.com/v1/...?api_key=KEY`. Formatos id/brief/normal.
- **Gratis**: planes hobby y comercial (key requerida).
- **Mejor para**: grafo de empresas/estudios.

### TheGamesDB
- **Datos**: metadatos + artwork (boxart, screenshots) por juego/plataforma.
- **Acceso**: `api.thegamesdb.net`, `apikey` query param. OpenAPI disponible.
- **Gratis**: freemium, key gratis.
- **Mejor para**: retro, arte de carátula.

### Giant Bomb
- **Datos**: wiki de juegos, compañías, personas, franquicias (histórico).
- **Estado**: API **no disponible** tras independizarse de Fandom (dic. 2025);
  proyecto open-source de rebuild en marcha. Monitorizar para reactivar.

### GameBrain
- **Datos**: 800k títulos; precios multi-tienda, playtime, similar-games,
  sentiment de reviews (endpoint `/v1/games/review-box` por Steam app id).
- **Acceso**: API key header/query. REST.
- **Gratis**: 50 tokens/día, **NC + atribución**; cache 24h permitida, ids permanentes.

### FreeToGame / GamerPower
- **Datos**: solo free-to-play (FreeToGame) y giveaways (GamerPower).
- **Acceso**: Keyless, fair use.
- **Útil para**: enriquecer catálogo F2P y ofertas.

---

## B. Empresas / Estudios / Publishers

### MobyGames (companies)
Ver sección A. Es la fuente estructurada más amplia de estudios (62k+).

### IGDB (companies)
Endpoint `companies`: studios, publishers, engines como entidades ligadas a juegos.

### Wikidata (SPARQL)
- **Datos**: relaciones developer (P178), publisher (P123), país (P495),
  empleados, premios (P166), engine (P408), plataforma (P400), unidades vendidas
  (P2664). Esquema `EntitySchema:E272` para videojuegos.
- **Acceso**: `GET https://query.wikidata.org/sparql?query=...&format=json`.
  Sin auth, devuelve JSON/CSV/TSV.
- **Gratis**: Sí, **comercial permitido** (datos CC). Rate limit por IP.
- **Mejor para**: backfill y grafo de empresas/géneros/plataformas.

### OpenJobs (GitHub)
- **Datos**: 12.144 empresas gaming/tech (nombre, web, país de contratación,
  ATS). Licencia MIT.
- **Acceso**: JSON descargable (`companies_v2.json`). Keyless.

### PlayPile
- **Datos**: 51.571 publishers/estudios con catálogo y ratings (navegable).
- **Acceso**: web (no API oficial). Scraping si hace falta.

### Crunchbase
- **Datos**: funding, empleados, métricas de empresas gaming.
- **Acceso**: API key; free tier muy limitado. Útil como complemento, no core.

### Wikipedia / DBpedia dumps
- **Datos**: respaldos de empresas, franquicias, plataformas.
- **Acceso**: dumps Keyless; DBpedia vía SPARQL.

---

## C. Plataformas
- **IGDB**, **Wikidata** (P400 + manufacturer P176), **TheGamesDB**, **RAWG**,
  **MobyGames**. Cubren consolas, PC, móvil y retro.

## D. Géneros / taxonomía
- **IGDB**, **Wikidata** (P136 + EntitySchema E272), **RAWG** (tags),
  **MobyGames** (230 géneros). Fuente de verdad para normalización.

---

## E. Ventas / ingresos (estimaciones — todos son proxies)

### SteamSpy
- **Datos**: owners (bandas), playtime (mediano), precio, score, tags, top-100.
- **Acceso**: API key. **Estado 2026**: playtime devuelve 0 (degradado); owners
  siguen respondiendo. Es la opción keyless-free más directa por app.
- **Gratis**: Sí.

### VGChartz
- **Datos**: ventas por región (NA/EU/JP/Other) y plataforma, hardware.
- **Acceso**: **Scrape** (sin API). Frágil; usar datasets Kaggle derivados mejor.

### Sensor Tower — Video Game Insights
- **Datos**: ventas/ingresos estimados, wishlists, ratings, géneros; cubre
  Steam + consola. **Estado 2026**: redirige a "Request Demo / Contact Sales"
  (ya no free). → **Backlog** (requiere presupuesto).

### Gamalytic
- **Datos**: estimaciones de owners/ingresos por juego (boxleiter avanzado).
- **Acceso**: API desde Starter **$25/mes** (2.500 req/día). → Backlog comercial.

### GameRevenueData / Steamograph / Raijin
- **Datos**: estimaciones gratis en web (revenue, concurrentes, confianza).
- **Acceso**: **Sin API**; solo navegación. Útil como referencia manual.

### GG Insights
- **Datos**: descarga bulk CSV de 95k+ juegos (release, tags). Free tier sin tarjeta.

### Kaggle (datasets de ventas)
- "Video Game Sales 2024" (64k, VGChartz, ODC-By).
- "Video Game Sales & Metacritic Intelligence 1980–26" (50k, CC BY-SA).
- "Video Game Sales with Ratings" (Metacritic, completos ~6.9k).
- "Metacritic Video Games Reviews up to Sep 2025" (12k+ juegos).
- Licencias por dataset; todos descargables gratis.

---

## F. Jugadores / concurrencia

### SteamCharts + ISteamChartsService
- **Datos**: concurrentes históricos mensuales por app id; top most-played.
- **Acceso**: `ISteamChartsService/GetMostPlayedGames` (algunos keyless) y
  `steamcharts.com` (web). Steam Web API key para el resto.

### oanor SteamCharts API
- **Datos**: concurrentes actuales, leaderboard, most-played con WoW.
- **Acceso**: API key en header `x-oanor-key`. **Free 12k llamadas/mes, 3 req/s.**

### SteamSpy
Ver sección E (owners/playtime estimados).

### Trends API (trendsapi.ai)
- **Datos**: serie mensual de jugadores Steam + score normalizado 0–100,
  crecimiento 3M/6M/12M/5Y.
- **Acceso**: API key. **Free 100 req/mes**.

### StreamsCharts
- **Datos**: top 100 Twitch channels (7 días) gratis; resto por créditos.
- **Acceso**: API key; top-100 es free perpetuo.

### Twitch Helix API
- **Datos**: popularidad por categoría (juego), horas vistas, streamers.
- **Acceso**: OAuth (client id/secret). Key gratis.

---

## G. Reseñas / sentiment

### OpenCritic
- **Datos**: topCriticScore, % recomendado, tier, reviews por outlet.
- **Acceso**: API key (`X-API-Key`). **Free 200 créditos/mes, 5 req/min.**

### Metacritic
- **Datos**: metascore, user score, developer, publisher, género.
- **Acceso**: Scrape o datasets Kaggle (ver sección E). Sin API oficial.

### Steam user reviews
- **Datos**: reviews de usuarios (texto + votación) por app id.
- **Acceso**: Steam Web API `ISteamUserStats` + store endpoint. Base para NLP.

### RAWG / IGDB
- Ratings agregados incluidos en catálogo (ver A).

---

## H. Precios / ofertas

### IsThereAnyDeal (ITAD)
- **Datos**: precios actuales + historical low por tienda (Steam, GOG, Epic,
  Humble…), bundles activos.
- **Acceso**: API key (`/games/prices/v3`, `/games/history/v2`). Free para uso
  personal/hobby; atribución.

### GG.deals API
- **Datos**: precio actual + historical low (retail/keyshop) por Steam app/sub/
  bundle id; bundles. 300k juegos, 60+ stores, desde 2014.
- **Acceso**: API key (`api.gg.deals/v1/prices/by-steam-app-id`). **Free NC +
  atribución**; 100/min, 1000/h.

### Steam store API
- **Datos**: precio actual (keyless para datos públicos de store).

---

## I. Popularidad / buzz / comunidad

### Twitch Helix / StreamsCharts — ver F.
### YouTube Data API
- **Datos**: trailers, views, comentarios por juego.
- **Acceso**: API key; cuota gratis diaria.
### Reddit API
- **Datos**: tamaño de subreddits, posts (comunidad).
- **Acceso**: OAuth; free.
### Google Trends
- Sin API oficial; "Trends API" de terceros es de pago → **no en v1**.

---

## J. Datasets públicos descargables

### Steam Dataset 2025 (Zenodo)
- **Datos**: 239.664 apps Steam, 1.048.148 reviews, 54.321 developers,
  39.876 publishers (1997–2025). CC BY 4.0. PostgreSQL/CSV/Parquet + embeddings.
- **Mejor para**: bootstrap del catálogo PC completo.

### Kaggle / HuggingFace / data.world
- Ver secciones E y G. Descarga Keyless.

### indielist.games
- 7.083 juegos indie + 5.325 estudios + funding (estimaciones etiquetadas).

---

## K. Móvil (App Store / Google Play) — escaso en gratis

### AppBrain (vía Trends API)
- Rankings Android gratis (100 req/mes en Trends API).
### Sensor Tower / AppMagic
- Free tier muy limitado o demo. Datos reales de descargas/ingresos móviles
  exigen presupuesto → **Backlog**.
### AllInsights.ai / Alinea Analytics
- Multiplataforma (móvil+PC+consola) pero **de pago** → Backlog.

---

## L. Conocimiento abierto (enriquecimiento)

- **Wikidata SPARQL**, **Wikipedia dumps**, **DBpedia**, **PCGamingWiki** —
  backfill de empresas, géneros, plataformas y corrección de metadatos.

---

## Notas de integración (patrón adapter)
- Cada fuente → un adapter en `backend/src/ingestion/<source>.py` con
  `fetch()` + `normalize()` al esquema pydantic unificado.
- Validar todo payload externo con pydantic antes de storage.
- **Prioridad de implementación (accesibles y fiables primero)**:
  1. `igdb`, `rawg`, `mobygames` + enriquecimiento `wikidata` (núcleo).
  2. `steam`, `steamcharts`, `isthereanydeal`, `ggdeals`, `opencritic`,
     `steamspy` (engagement/precio/reviews).
  3. `twitch`, `youtube`, `reddit` (buzz).
  4. Datasets Kaggle/Zenodo + (presupuesto) Sensor Tower/Gamalytic (ventas/móvil).
- **Cumplimiento**: registrar por fuente si el tier gratis permite
  almacenar/cachear y si exige atribución; añadirla en la UI/docs.
