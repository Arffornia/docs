# Website

**Repo:** [Arffornia_Website](https://github.com/Arffornia/Arffornia_Website) ·
**Stack:** Laravel 13, PHP 8.5, Vite, Postgres, Sanctum

The public site (home, news, rules, profiles, shop, votes, progression graph) **and the central
API**: the source of truth for players, progression, teams, shop and votes. It runs as one pod
with php-fpm and nginx, deployed by the `charts/arffornia-website` Helm chart through Argo CD.

## Authentication

| Who | How |
|---|---|
| Players (browser) | Microsoft → Xbox Live → Minecraft profile, via the `arffornia/minecraft-oauth` package; Laravel session |
| Browser JavaScript | `POST /api/auth/token/session` → Sanctum token |
| Game services (mod, proxy) | `POST /api/auth/token/svc` with `client_id`/`client_secret` → Sanctum token |

Authorization uses roles: `user`, `admin`, `progression_editor`, `user_editor`, `team_editor`,
`reward_service`, `nuvotifier_service`. The mod's service account needs the three editor roles and
`reward_service` (rewards, paths, wallet, problem reports); the proxy's has `nuvotifier_service`.

## API consumers

| Caller | Endpoints |
|---|---|
| Launcher | public reads: profiles, vote and point rankings, shop lists, launcher images; `POST /api/crash-reports` |
| Mod (server and clients) | public reads: profile by UUID, progression, stages, milestones, recipes; service writes: progression, teams, players, unlock capture, migration, paths and quests, problem reports |
| Proxy plugin | `POST /api/vote/nuvotifier` |
| Site JavaScript | shop item, progression editor (admin) |

The mod delivers shop and vote rewards through `/api/rewards/*`; it does not read Postgres. The
website still writes the legacy `pending_rewards.commands` column for older mod versions.

## Pages for players

| Page | What it holds |
|---|---|
| `/play` | How to ask for an invite, install and join |
| `/wiki` | The in-game guide, from the same Markdown files |
| `/progression` | The published graph |
| `/profile` | Path, level and open quests |
| `/shop` | Cosmetics, "coming soon" while the site lists no slot as drawn in game, and where the money goes |
| `/wardrobe` | The signed-in player's cosmetics, one per slot; says which slots are not visible in game yet |
| `/reports` | "My reports": problem and crash reports of the signed-in player, with a status and the team's answer. Deleted after 90 days |

Staging runs `main` and has them: it is the website of the private beta. The production website is off and answers
with a closed page ([infra#225](https://github.com/TheGostsniperfr/infra/pull/225)).

## Develop

```bash
composer install && npm ci
cp .env.example .env && php artisan key:generate
php artisan migrate --seed
npm run dev & php artisan serve
make check
```

`keycloak-theme-arffornia` is unrelated to player login: it is the login theme of the infra
Keycloak realm (Argo CD, Vault…).
