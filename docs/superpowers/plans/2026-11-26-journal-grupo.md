# Journal del grupo — plan de implementación

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Construir una app web privada donde tres personas llevan su propio journal de trading con plantilla personal, y comparten voluntariamente entradas con el grupo.

**Architecture:** Next.js 15 (App Router) en Vercel como única capa que habla con Supabase. El navegador nunca recibe la clave de servicio: toda lectura y escritura pasa por Route Handlers que verifican una cookie de sesión firmada. Los cuatro campos fijos (fecha, resultado, riesgo $, RR) viven en columnas para poder calcular; el resto de la plantilla de cada persona vive en una columna `jsonb`.

**Tech Stack:** Next.js 15 · TypeScript · Tailwind CSS · Supabase (Postgres + Storage) · `@supabase/supabase-js` · `jose` · `bcryptjs` · `zod` · `sharp` · `recharts` · Vitest

**Spec:** `docs/superpowers/specs/2026-11-26-journal-grupo-design.md`

## Global Constraints

- **La clave de servicio de Supabase nunca llega al navegador.** No se usan variables `NEXT_PUBLIC_SUPABASE_*`. El cliente se crea solo en el servidor (`src/lib/db.ts`), que lanza error si `typeof window !== "undefined"`.
- **Cookie de sesión:** nombre `journal_sesion`, `HttpOnly`, `Secure`, `SameSite=Lax`, `Path=/`, `Max-Age` 2 592 000 (30 días), firmada HS256 con `SESSION_SECRET` de al menos 32 caracteres.
- **PIN:** exactamente 4 dígitos. Hash bcrypt con coste 12. 5 fallos consecutivos → bloqueo de 60 s, que se duplica en cada tanda de 5 (60 s, 120 s, 240 s…).
- **Sin borrado de perfiles:** no existe endpoint ni consulta de borrado sobre `perfiles`.
- **Límites de plantilla:** 30 campos como máximo; 20 opciones como máximo por campo de selección.
- **Límites de imágenes:** 8 por entrada, 10 MB por archivo. Formatos aceptados: jpeg, png, webp, heic. Se validan por contenido, se re-codifican a webp y se descarta el EXIF.
- **Bucket privado** `capturas`. URLs firmadas de 60 segundos, generadas solo después de comprobar el derecho de acceso.
- **Mensajes de error neutros:** login y acceso a entradas ajenas no distinguen «no existe» de «no autorizado».
- **`robots: noindex`** en todas las páginas privadas.
- **Idioma de la interfaz:** español. Nombres de dominio del código en español (`entradas`, `perfiles`, `plantilla`), términos técnicos en inglés.
- **Nunca iniciar sesión en nombre del usuario.** La creación del proyecto Supabase y el despliegue a Vercel se piden al usuario; no se ejecutan `supabase login` ni `vercel login`.
- **Sin Docker en esta máquina.** Se trabaja contra un proyecto Supabase alojado; los tests de lógica pura no tocan la base.

## Review Focus

Las cinco cosas que romperían el uso diario y que la spec no detalla. Cada una tiene su test en la tarea dueña del código.

1. **Campo calculado con fórmula que divide entre cero o usa un campo vacío:** la entrada se guarda igual, el campo muestra «—», y el formulario nunca falla. (Tarea 6 y 12)
2. **Campo de plantilla borrado y luego recreado con la misma clave:** los valores antiguos reaparecen; no se pierden datos por editar la plantilla. (Tarea 7 y 12)
3. **Archivo con extensión de imagen pero contenido inválido o mayor de 10 MB:** error claro y nada a medias: sin fila en `imagenes` ni archivo en Storage. (Tarea 13)
4. **Pedir por id una entrada privada ajena, o una que no existe:** misma respuesta en los dos casos; no se revela si existe. (Tarea 11)
5. **Fecha cerca de medianoche y cambio de zona horaria:** se guarda el día que el usuario ve en el formulario, sin correrse un día. (Tarea 11)

---

## Estructura de archivos

```
JOURNAL-GRUPO/
├── .env.local.example
├── package.json
├── vitest.config.ts
├── supabase/migrations/0001_init.sql
├── scripts/verificar-esquema.mjs
├── scripts/humo-e2e.mjs
├── src/
│   ├── app/
│   │   ├── layout.tsx                  cáscara, cabecera, color del perfil
│   │   ├── globals.css
│   │   ├── page.tsx                    redirige a /grupo
│   │   ├── grupo/page.tsx
│   │   ├── entrar/page.tsx
│   │   ├── entrar/crear/page.tsx
│   │   ├── diario/page.tsx
│   │   ├── entradas/nueva/page.tsx
│   │   ├── entradas/[id]/page.tsx
│   │   ├── plantilla/page.tsx
│   │   ├── estadisticas/page.tsx
│   │   ├── perfiles/page.tsx
│   │   └── api/
│   │       ├── sesion/route.ts
│   │       ├── perfiles/route.ts
│   │       ├── perfiles/pin/route.ts
│   │       ├── plantilla/route.ts
│   │       ├── entradas/route.ts
│   │       ├── entradas/[id]/route.ts
│   │       ├── entradas/[id]/imagenes/route.ts
│   │       ├── imagenes/[id]/route.ts
│   │       ├── imagenes/[id]/url/route.ts
│   │       ├── grupo/route.ts
│   │       └── estadisticas/route.ts
│   ├── lib/
│   │   ├── db.ts                       cliente de servicio
│   │   ├── auth.ts                     sesión actual, exigirSesion
│   │   ├── session.ts                  firmar/leer token
│   │   ├── pin.ts                      hash, intentos, bloqueo
│   │   ├── invite.ts                   código de invitación
│   │   ├── formula.ts                  parser y evaluador restringido
│   │   ├── templates.ts                esquema zod y claves
│   │   ├── stats.ts                    métricas y curva
│   │   ├── fechas.ts                   fecha local → YYYY-MM-DD
│   │   └── imagenes.ts                 validación y re-codificación
│   └── components/
│       ├── Cabecera.tsx
│       ├── FormularioEntrada.tsx
│       ├── CampoDinamico.tsx
│       ├── ConstructorPlantilla.tsx
│       ├── ZonaCapturas.tsx
│       ├── CasillaCompartir.tsx
│       └── GraficaCurva.tsx
└── tests/
    ├── pin.test.ts
    ├── session.test.ts
    ├── invite.test.ts
    ├── formula.test.ts
    ├── templates.test.ts
    ├── stats.test.ts
    └── fechas.test.ts
```

---

### Task 1: Andamiaje del proyecto

**Files:**
- Create: `JOURNAL-GRUPO/` (proyecto completo), `vitest.config.ts`, `.env.local.example`, `tests/humo.test.ts`

**Interfaces:**
- Consumes: nada.
- Produces: scripts `npm run dev`, `npm test`, `npm run build`; alias de importación `@/*` → `src/*`.

- [ ] **Step 1: Crear el proyecto**

```bash
cd /c/Users/Asus/Documents
npx create-next-app@15 JOURNAL-GRUPO --typescript --tailwind --eslint --app --src-dir --import-alias "@/*" --use-npm --no-turbopack
cd JOURNAL-GRUPO
git init
```

- [ ] **Step 2: Instalar dependencias**

```bash
npm i @supabase/supabase-js jose bcryptjs zod recharts sharp
npm i -D vitest @types/bcryptjs
```

- [ ] **Step 3: Configurar Vitest**

Create `vitest.config.ts`:

```ts
import { defineConfig } from "vitest/config";
import path from "node:path";

export default defineConfig({
  resolve: { alias: { "@": path.resolve(__dirname, "src") } },
  test: {
    environment: "node",
    include: ["tests/**/*.test.ts"],
    env: { SESSION_SECRET: "x".repeat(48) },
  },
});
```

Add to `package.json` under `"scripts"`:

```json
"test": "vitest run",
"test:watch": "vitest"
```

- [ ] **Step 4: Escribir el test de humo**

Create `tests/humo.test.ts`:

```ts
import { describe, expect, it } from "vitest";

describe("entorno de pruebas", () => {
  it("ejecuta y tiene SESSION_SECRET", () => {
    expect(process.env.SESSION_SECRET?.length).toBeGreaterThanOrEqual(32);
  });
});
```

- [ ] **Step 5: Ejecutar el test**

Run: `npm test`
Expected: PASS, 1 test.

- [ ] **Step 6: Crear `.env.local.example`**

```
SUPABASE_URL=https://tuproyecto.supabase.co
SUPABASE_SERVICE_ROLE_KEY=pega_aqui_la_clave_de_servicio
SESSION_SECRET=cadena_aleatoria_de_al_menos_32_caracteres
INVITACION_CODIGO=el_codigo_que_daran_a_sus_amigos
```

Añadir a `.gitignore` (ya existe la línea de `.env*`, comprobar que esté; si no, añadir):

```
.env
.env.local
```

- [ ] **Step 7: Commit**

```bash
git add -A
git commit -m "Andamiaje del journal: Next.js, Tailwind, Vitest y entorno de ejemplo"
```

---

### Task 2: Esquema en Supabase

**Files:**
- Create: `supabase/migrations/0001_init.sql`, `scripts/verificar-esquema.mjs`

**Interfaces:**
- Consumes: `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY` del entorno.
- Produces: tablas `perfiles`, `plantillas`, `entradas`, `imagenes`; bucket privado `capturas`.

- [ ] **Step 1: Pedir al usuario el proyecto Supabase**

No iniciar sesión ni crear el proyecto en su nombre. Pedirle que:
1. Cree un proyecto en https://supabase.com/dashboard (región la más cercana, plan gratuito).
2. Copie `Project URL` y `service_role` key de *Settings → API* en `.env.local`.
3. Ejecute `npm run verificar-env` (creado en el paso 5) para confirmar que cargan.

Esperar su confirmación antes de seguir.

- [ ] **Step 2: Escribir la migración**

Create `supabase/migrations/0001_init.sql`:

```sql
create extension if not exists pgcrypto;

create table if not exists perfiles (
  id                uuid primary key default gen_random_uuid(),
  nombre            text not null unique check (char_length(nombre) between 2 and 20),
  color             text not null default '#f97316',
  pin_hash          text not null,
  token_version     integer not null default 0,
  intentos_fallidos integer not null default 0,
  bloqueado_hasta   timestamptz,
  creado_en         timestamptz not null default now()
);

create table if not exists plantillas (
  perfil_id      uuid primary key references perfiles(id) on delete restrict,
  campos         jsonb not null default '[]'::jsonb,
  actualizado_en timestamptz not null default now()
);

create table if not exists entradas (
  id             uuid primary key default gen_random_uuid(),
  perfil_id      uuid not null references perfiles(id) on delete restrict,
  fecha          date not null,
  resultado      text not null check (resultado in ('win','loss','be')),
  riesgo_usd     numeric(12,2) not null check (riesgo_usd > 0),
  riesgo_pct     smallint check (riesgo_pct in (1,2,4)),
  rr             numeric(6,2) not null check (rr > 0),
  datos          jsonb not null default '{}'::jsonb,
  compartida     boolean not null default false,
  creado_en      timestamptz not null default now(),
  actualizado_en timestamptz not null default now()
);

create index if not exists entradas_perfil_fecha on entradas (perfil_id, fecha desc);
create index if not exists entradas_compartidas on entradas (fecha desc) where compartida;

create table if not exists imagenes (
  id         uuid primary key default gen_random_uuid(),
  entrada_id uuid not null references entradas(id) on delete cascade,
  campo_id   uuid,
  ruta       text not null,
  orden      smallint not null default 0,
  ancho      integer,
  alto       integer,
  creado_en  timestamptz not null default now()
);

create index if not exists imagenes_por_entrada on imagenes (entrada_id, orden);

alter table perfiles  enable row level security;
alter table plantillas enable row level security;
alter table entradas  enable row level security;
alter table imagenes  enable row level security;

insert into storage.buckets (id, name, public)
values ('capturas', 'capturas', false)
on conflict (id) do nothing;
```

Nota: con RLS activado y sin políticas, ningún cliente anónimo lee nada. La clave de servicio
salta RLS, y solo vive en el servidor.

- [ ] **Step 3: Aplicar la migración**

Instruir al usuario a abrir *SQL Editor* en el panel de Supabase, pegar el contenido de
`supabase/migrations/0001_init.sql` y ejecutarlo. (Alternativa con CLI:
`supabase link --project-ref <ref> && supabase db push`, que requiere su propio login.)

Esperar confirmación.

- [ ] **Step 4: Escribir el verificador**

Create `scripts/verificar-esquema.mjs`:

```js
import { createClient } from "@supabase/supabase-js";
import { readFileSync } from "node:fs";

const env = Object.fromEntries(
  readFileSync(new URL("../.env.local", import.meta.url), "utf8")
    .split("\n")
    .filter((l) => l.includes("=") && !l.trim().startsWith("#"))
    .map((l) => {
      const i = l.indexOf("=");
      return [l.slice(0, i).trim(), l.slice(i + 1).trim()];
    }),
);

const db = createClient(env.SUPABASE_URL, env.SUPABASE_SERVICE_ROLE_KEY, {
  auth: { persistSession: false },
});

let fallos = 0;
for (const tabla of ["perfiles", "plantillas", "entradas", "imagenes"]) {
  const { error, count } = await db.from(tabla).select("*", { count: "exact", head: true });
  if (error) {
    console.log(`FALLO ${tabla}: ${error.message}`);
    fallos++;
  } else {
    console.log(`ok    ${tabla} (${count} filas)`);
  }
}

const { data: buckets, error: errBuckets } = await db.storage.listBuckets();
if (errBuckets) {
  console.log(`FALLO storage: ${errBuckets.message}`);
  fallos++;
} else {
  const cap = buckets.find((b) => b.name === "capturas");
  console.log(cap ? `ok    bucket capturas (public=${cap.public})` : "FALLO bucket capturas no existe");
  if (!cap || cap.public) fallos++;
}

process.exit(fallos === 0 ? 0 : 1);
```

Añadir a `package.json`: `"verificar-esquema": "node scripts/verificar-esquema.mjs"`.

- [ ] **Step 5: Ejecutar el verificador**

Run: `npm run verificar-esquema`
Expected: cuatro líneas `ok` y `ok bucket capturas (public=false)`, código de salida 0.

- [ ] **Step 6: Commit**

```bash
git add supabase scripts/verificar-esquema.mjs package.json
git commit -m "Añadir el esquema de base de datos y su verificador"
```

---

### Task 3: PIN — hash, intentos y bloqueo

**Files:**
- Create: `src/lib/pin.ts`, `tests/pin.test.ts`

**Interfaces:**
- Consumes: `bcryptjs`.
- Produces:
  - `validarPin(pin: string): string | null` — null si es válido, mensaje si no.
  - `hashPin(pin: string): Promise<string>`, `verificarPin(pin: string, hash: string): Promise<boolean>`
  - `puedeIntentar(p: EstadoIntentos, ahora: Date): { ok: boolean; esperarMs: number }`
  - `trasFallo(intentosFallidos: number, ahora: Date): EstadoIntentos`
  - `trasExito(): EstadoIntentos`
  - `interface EstadoIntentos { intentosFallidos: number; bloqueadoHasta: Date | null }`

- [ ] **Step 1: Escribir el test**

Create `tests/pin.test.ts`:

```ts
import { describe, expect, it } from "vitest";
import {
  puedeIntentar,
  trasExito,
  trasFallo,
  validarPin,
  hashPin,
  verificarPin,
  MAX_INTENTOS,
} from "@/lib/pin";

describe("validarPin", () => {
  it("acepta cuatro dígitos", () => {
    expect(validarPin("1234")).toBeNull();
  });

  it("rechaza longitudes distintas", () => {
    expect(validarPin("123")).not.toBeNull();
    expect(validarPin("12345")).not.toBeNull();
    expect(validarPin("")).not.toBeNull();
  });

  it("rechaza caracteres que no son dígitos", () => {
    expect(validarPin("12a4")).not.toBeNull();
    expect(validarPin("12 4")).not.toBeNull();
  });
});

describe("hash", () => {
  it("verifica el pin correcto y rechaza el incorrecto", async () => {
    const h = await hashPin("4321");
    expect(h).not.toContain("4321");
    expect(await verificarPin("4321", h)).toBe(true);
    expect(await verificarPin("1234", h)).toBe(false);
  });
});

describe("intentos", () => {
  const ahora = new Date("2026-11-26T10:00:00Z");

  it("permite intentar mientras no se alcance el máximo", () => {
    expect(puedeIntentar({ intentosFallidos: 4, bloqueadoHasta: null }, ahora).ok).toBe(true);
  });

  it("al quinto fallo bloquea 60 segundos", () => {
    const estado = trasFallo(MAX_INTENTOS, ahora);
    expect(estado.intentosFallidos).toBe(5);
    expect(estado.bloqueadoHasta?.getTime()).toBe(ahora.getTime() + 60_000);
  });

  it("doubles the lock on each additional block", () => {
    const estado = trasFallo(10, ahora);
    expect(estado.bloqueadoHasta!.getTime() - ahora.getTime()).toBe(120_000);
  });

  it("no deja intentar mientras dura el bloqueo", () => {
    const estado = { intentosFallidos: 5, bloqueadoHasta: new Date(ahora.getTime() + 30_000) };
    const r = puedeIntentar(estado, ahora);
    expect(r.ok).toBe(false);
    expect(r.esperarMs).toBe(30_000);
  });

  it("vuelve a permitir intentar al expirar el bloqueo", () => {
    const estado = { intentosFallidos: 5, bloqueadoHasta: new Date(ahora.getTime() - 1) };
    expect(puedeIntentar(estado, ahora).ok).toBe(true);
  });

  it("un acierto limpia el contador", () => {
    expect(trasExito()).toEqual({ intentosFallidos: 0, bloqueadoHasta: null });
  });
});
```

- [ ] **Step 2: Ejecutar el test para verlo fallar**

Run: `npm test -- tests/pin.test.ts`
Expected: FAIL con «Failed to resolve import "@/lib/pin"».

- [ ] **Step 3: Implementar**

Create `src/lib/pin.ts`:

```ts
import bcrypt from "bcryptjs";

export const MAX_INTENTOS = 5;
export const BLOQUEO_BASE_MS = 60_000;
export const COSTE_BCRYPT = 12;

export interface EstadoIntentos {
  intentosFallidos: number;
  bloqueadoHasta: Date | null;
}

export function validarPin(pin: string): string | null {
  if (!/^\d{4}$/.test(pin)) return "El PIN debe tener exactamente 4 dígitos.";
  return null;
}

export async function hashPin(pin: string): Promise<string> {
  const error = validarPin(pin);
  if (error) throw new Error(error);
  return bcrypt.hash(pin, COSTE_BCRYPT);
}

export async function verificarPin(pin: string, hash: string): Promise<boolean> {
  return bcrypt.compare(pin, hash);
}

/** 5 fallos → 60 s, 10 → 120 s, 15 → 240 s, … */
export function duracionBloqueo(intentosFallidos: number): number {
  if (intentosFallidos < MAX_INTENTOS) return 0;
  const tandas = Math.floor(intentosFallidos / MAX_INTENTOS);
  return BLOQUEO_BASE_MS * 2 ** (tandas - 1);
}

export function puedeIntentar(
  estado: EstadoIntentos,
  ahora: Date,
): { ok: boolean; esperarMs: number } {
  if (estado.bloqueadoHasta && estado.bloqueadoHasta.getTime() > ahora.getTime()) {
    return { ok: false, esperarMs: estado.bloqueadoHasta.getTime() - ahora.getTime() };
  }
  return { ok: true, esperarMs: 0 };
}

export function trasFallo(intentosFallidos: number, ahora: Date): EstadoIntentos {
  const total = intentosFallidos + 1;
  const ms = duracionBloqueo(total);
  return {
    intentosFallidos: total,
    bloqueadoHasta: ms > 0 ? new Date(ahora.getTime() + ms) : null,
  };
}

export function trasExito(): EstadoIntentos {
  return { intentosFallidos: 0, bloqueadoHasta: null };
}
```

- [ ] **Step 4: Ejecutar y comprobar**

Run: `npm test -- tests/pin.test.ts`
Expected: PASS, todos los casos.

- [ ] **Step 5: Commit**

```bash
git add src/lib/pin.ts tests/pin.test.ts
git commit -m "Añadir el manejo de PIN: validación, hash, intentos y bloqueo"
```

---

### Task 4: Sesión firmada

**Files:**
- Create: `src/lib/session.ts`, `tests/session.test.ts`

**Interfaces:**
- Consumes: `jose`, `SESSION_SECRET`.
- Produces:
  - `SESSION_COOKIE = "journal_sesion"`, `SESSION_MAX_AGE` (segundos).
  - `interface SesionPayload { pid: string; tv: number }`
  - `firmarSesion(p: SesionPayload): Promise<string>`
  - `leerSesion(token: string): Promise<SesionPayload | null>`

- [ ] **Step 1: Escribir el test**

Create `tests/session.test.ts`:

```ts
import { describe, expect, it } from "vitest";
import { firmarSesion, leerSesion, SESSION_MAX_AGE } from "@/lib/session";

describe("sesión firmada", () => {
  it("ida y vuelta devuelve el mismo perfil", async () => {
    const token = await firmarSesion({ pid: "11111111-1111-1111-1111-111111111111", tv: 3 });
    const leido = await leerSesion(token);
    expect(leido).toEqual({ pid: "11111111-1111-1111-1111-111111111111", tv: 3 });
  });

  it("rechaza un token manipulado", async () => {
    const token = await firmarSesion({ pid: "abc", tv: 0 });
    const roto = token.slice(0, -3) + "zzz";
    expect(await leerSesion(roto)).toBeNull();
  });

  it("rechaza basura", async () => {
    expect(await leerSesion("no-es-un-token")).toBeNull();
    expect(await leerSesion("")).toBeNull();
  });

  it("dura 30 días", () => {
    expect(SESSION_MAX_AGE).toBe(60 * 60 * 24 * 30);
  });
});
```

- [ ] **Step 2: Ejecutar para verlo fallar**

Run: `npm test -- tests/session.test.ts`
Expected: FAIL «Failed to resolve import "@/lib/session"».

- [ ] **Step 3: Implementar**

Create `src/lib/session.ts`:

```ts
import { SignJWT, jwtVerify } from "jose";

export const SESSION_COOKIE = "journal_sesion";
export const SESSION_MAX_AGE = 60 * 60 * 24 * 30;
export const MIN_SECRETO = 32;

export interface SesionPayload {
  pid: string;
  tv: number;
}

function clave(): Uint8Array {
  const s = process.env.SESSION_SECRET;
  if (!s || s.length < MIN_SECRETO) {
    throw new Error(`SESSION_SECRET debe tener al menos ${MIN_SECRETO} caracteres.`);
  }
  return new TextEncoder().encode(s);
}

export async function firmarSesion(p: SesionPayload): Promise<string> {
  return new SignJWT({ pid: p.pid, tv: p.tv })
    .setProtectedHeader({ alg: "HS256" })
    .setIssuedAt()
    .setExpirationTime(`${SESSION_MAX_AGE}s`)
    .sign(clave());
}

export async function leerSesion(token: string): Promise<SesionPayload | null> {
  if (!token) return null;
  try {
    const { payload } = await jwtVerify(token, clave(), { algorithms: ["HS256"] });
    if (typeof payload.pid !== "string" || typeof payload.tv !== "number") return null;
    return { pid: payload.pid, tv: payload.tv };
  } catch {
    return null;
  }
}
```

- [ ] **Step 4: Ejecutar y comprobar**

Run: `npm test -- tests/session.test.ts`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/session.ts tests/session.test.ts
git commit -m "Añadir la firma y lectura de la sesión"
```

---

### Task 5: Código de invitación

**Files:**
- Create: `src/lib/invite.ts`, `tests/invite.test.ts`

**Interfaces:**
- Consumes: `node:crypto`.
- Produces: `codigoValido(entrada: string, esperado: string | undefined): boolean`

- [ ] **Step 1: Escribir el test**

Create `tests/invite.test.ts`:

```ts
import { describe, expect, it } from "vitest";
import { codigoValido } from "@/lib/invite";

describe("código de invitación", () => {
  it("acepta el código exacto", () => {
    expect(codigoValido("amigos-2026", "amigos-2026")).toBe(true);
  });

  it("rechaza cualquier variante", () => {
    expect(codigoValido("amigos-2025", "amigos-2026")).toBe(false);
    expect(codigoValido("AMIGOS-2026", "amigos-2026")).toBe(false);
    expect(codigoValido("", "amigos-2026")).toBe(false);
  });

  it("falla cerrado si no hay código configurado", () => {
    expect(codigoValido("cualquiera", undefined)).toBe(false);
    expect(codigoValido("cualquiera", "")).toBe(false);
  });
});
```

- [ ] **Step 2: Ejecutar para verlo fallar**

Run: `npm test -- tests/invite.test.ts`
Expected: FAIL «Failed to resolve import "@/lib/invite"».

- [ ] **Step 3: Implementar**

Create `src/lib/invite.ts`:

```ts
import { createHash, timingSafeEqual } from "node:crypto";

function huella(s: string): Buffer {
  return createHash("sha256").update(s, "utf8").digest();
}

export function codigoValido(entrada: string, esperado: string | undefined): boolean {
  if (!esperado) return false;
  return timingSafeEqual(huella(entrada ?? ""), huella(esperado));
}
```

- [ ] **Step 4: Ejecutar y comprobar**

Run: `npm test -- tests/invite.test.ts`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/invite.ts tests/invite.test.ts
git commit -m "Añadir la comprobación del código de invitación"
```

---

### Task 6: Fórmulas de los campos calculados

**Files:**
- Create: `src/lib/formula.ts`, `tests/formula.test.ts`

**Interfaces:**
- Consumes: nada.
- Produces:
  - `class FormulaError extends Error`
  - `MAX_FORMULA = 200`
  - `interface RefFormula { clave: string; numerico: boolean }`
  - `validarFormula(fuente: string, refs: RefFormula[]): void` — lanza `FormulaError`.
  - `evaluarFormula(fuente: string, scope: Record<string, number | null | undefined>, refs: RefFormula[]): number | null` — lanza `FormulaError` si falta un valor o divide entre cero.

- [ ] **Step 1: Escribir el test**

Create `tests/formula.test.ts`:

```ts
import { describe, expect, it } from "vitest";
import { FormulaError, evaluarFormula, validarFormula } from "@/lib/formula";

const refs = [
  { clave: "riesgo_usd", numerico: true },
  { clave: "rr", numerico: true },
  { clave: "resultado", numerico: false },
];

describe("validarFormula", () => {
  it("acepta aritmética sobre campos numéricos", () => {
    expect(() => validarFormula("riesgo_usd * rr + 1", refs)).not.toThrow();
  });

  it("acepta si() y max()", () => {
    expect(() => validarFormula("si(rr > 1, max(riesgo_usd, 10), 0)", refs)).not.toThrow();
    expect(() => validarFormula("si(rr-1, 1, 0)", refs)).not.toThrow();
  });

  it("rechaza un campo desconocido", () => {
    expect(() => validarFormula("cuenta_secreta * 2", refs)).toThrow(FormulaError);
  });

  it("rechaza un campo no numérico", () => {
    expect(() => validarFormula("resultado + 1", refs)).toThrow(/no numérico/);
  });

  it("rechaza funciones desconocidas", () => {
    expect(() => validarFormula("suma(1, 2)", refs)).toThrow(/Función no permitida/);
  });

  it("rechaza aridad incorrecta", () => {
    expect(() => validarFormula("si(1, 2)", refs)).toThrow(/argumentos/);
  });

  it("rechaza texto sobrante y paréntesis sin cerrar", () => {
    expect(() => validarFormula("1 2", refs)).toThrow(FormulaError);
    expect(() => validarFormula("(1 + 2", refs)).toThrow(FormulaError);
  });

  it("rechaza caracteres no permitidos", () => {
    expect(() => validarFormula("riesgo_usd; drop table", refs)).toThrow(FormulaError);
  });

  it("rechaza fórmulas demasiado largas", () => {
    expect(() => validarFormula("1+".repeat(120) + "1", refs)).toThrow(/demasiado larga/);
  });
});

describe("evaluarFormula", () => {
  const scope = { riesgo_usd: 100, rr: 1.5 };

  it("calcula aritmética y precedencia", () => {
    expect(evaluarFormula("riesgo_usd * rr", scope, refs)).toBe(150);
    expect(evaluarFormula("2 + 3 * 4", scope, refs)).toBe(14);
    expect(evaluarFormula("(2 + 3) * 4", scope, refs)).toBe(20);
    expect(evaluarFormula("-riesgo_usd", scope, refs)).toBe(-100);
  });

  it("calcula si() y max()", () => {
    expect(evaluarFormula("si(rr > 1, 1, 0)", scope, refs)).toBe(1);
    expect(evaluarFormula("max(riesgo_usd, 500)", scope, refs)).toBe(500);
  });

  it("lanza si falta el valor de un campo", () => {
    expect(() => evaluarFormula("riesgo_usd + rr", { riesgo_usd: 100 }, refs)).toThrow(/Falta el valor/);
    expect(() => evaluarFormula("riesgo_usd + rr", { riesgo_usd: 100, rr: null }, refs)).toThrow(/Falta el valor/);
  });

  it("lanza al dividir entre cero", () => {
    expect(() => evaluarFormula("riesgo_usd / 0", scope, refs)).toThrow(/División entre cero/);
  });
});
```

- [ ] **Step 2: Ejecutar para verlo fallar**

Run: `npm test -- tests/formula.test.ts`
Expected: FAIL «Failed to resolve import "@/lib/formula"».

- [ ] **Step 3: Implementar**

Create `src/lib/formula.ts`:

```ts
export const MAX_FORMULA = 200;

export class FormulaError extends Error {
  constructor(mensaje: string) {
    super(mensaje);
    this.name = "FormulaError";
  }
}

export interface RefFormula {
  clave: string;
  numerico: boolean;
}

type Token = { t: "num"; v: number } | { t: "id"; v: string } | { t: "op"; v: string };

type Nodo =
  | { k: "num"; v: number }
  | { k: "ref"; clave: string }
  | { k: "llamada"; nombre: string; args: Nodo[] }
  | { k: "bin"; op: "+" | "-" | "*" | "/"; izq: Nodo; der: Nodo }
  | { k: "neg"; e: Nodo };

const FUNCIONES: Record<string, [number, number]> = { si: [3, 3], max: [2, 8] };

function tokenizar(fuente: string): Token[] {
  const out: Token[] = [];
  let i = 0;
  while (i < fuente.length) {
    const c = fuente[i];
    if (/\s/.test(c)) {
      i++;
      continue;
    }
    if (/[0-9.]/.test(c)) {
      let j = i;
      while (j < fuente.length && /[0-9.]/.test(fuente[j])) j++;
      const bruto = fuente.slice(i, j);
      const n = Number(bruto);
      if (!Number.isFinite(n)) throw new FormulaError(`Número inválido: ${bruto}`);
      out.push({ t: "num", v: n });
      i = j;
      continue;
    }
    if (/[a-zA-Z_]/.test(c)) {
      let j = i;
      while (j < fuente.length && /[a-zA-Z0-9_]/.test(fuente[j])) j++;
      out.push({ t: "id", v: fuente.slice(i, j).toLowerCase() });
      i = j;
      continue;
    }
    if ("+-*/(),<>".includes(c)) {
      if (c === ">" || c === "<") throw new FormulaError("Usa la resta para comparar: si(a-b, x, y)");
      out.push({ t: "op", v: c });
      i++;
      continue;
    }
    throw new FormulaError(`Carácter no permitido: ${c}`);
  }
  return out;
}

class Parser {
  private i = 0;
  constructor(private readonly ts: Token[]) {}

  private ver(): Token | undefined {
    return this.ts[this.i];
  }

  private comerOp(v: string): boolean {
    const t = this.ver();
    if (t && t.t === "op" && t.v === v) {
      this.i++;
      return true;
    }
    return false;
  }

  parse(): Nodo {
    const n = this.expr();
    if (this.i < this.ts.length) throw new FormulaError("Sobra texto al final de la fórmula");
    return n;
  }

  private expr(): Nodo {
    let izq = this.termino();
    for (;;) {
      if (this.comerOp("+")) izq = { k: "bin", op: "+", izq, der: this.termino() };
      else if (this.comerOp("-")) izq = { k: "bin", op: "-", izq, der: this.termino() };
      else return izq;
    }
  }

  private termino(): Nodo {
    let izq = this.unario();
    for (;;) {
      if (this.comerOp("*")) izq = { k: "bin", op: "*", izq, der: this.unario() };
      else if (this.comerOp("/")) izq = { k: "bin", op: "/", izq, der: this.unario() };
      else return izq;
    }
  }

  private unario(): Nodo {
    if (this.comerOp("-")) return { k: "neg", e: this.unario() };
    return this.primario();
  }

  private primario(): Nodo {
    const t = this.ver();
    if (!t) throw new FormulaError("La fórmula termina antes de tiempo");
    if (t.t === "num") {
      this.i++;
      return { k: "num", v: t.v };
    }
    if (t.t === "id") {
      this.i++;
      if (this.comerOp("(")) {
        const args: Nodo[] = [];
        if (!this.comerOp(")")) {
          args.push(this.expr());
          while (this.comerOp(",")) args.push(this.expr());
          if (!this.comerOp(")")) throw new FormulaError("Falta cerrar el paréntesis");
        }
        return { k: "llamada", nombre: t.v, args };
      }
      return { k: "ref", clave: t.v };
    }
    if (t.t === "op" && t.v === "(") {
      this.i++;
      const n = this.expr();
      if (!this.comerOp(")")) throw new FormulaError("Falta cerrar el paréntesis");
      return n;
    }
    throw new FormulaError(`Símbolo inesperado: ${t.v}`);
  }
}

function compilar(fuente: string, refs: RefFormula[]): Nodo {
  if (!fuente || !fuente.trim()) throw new FormulaError("La fórmula está vacía");
  if (fuente.length > MAX_FORMULA) throw new FormulaError("La fórmula es demasiado larga");
  const arbol = new Parser(tokenizar(fuente)).parse();
  const permitidas = new Set(refs.filter((r) => r.numerico).map((r) => r.clave));

  const visitar = (n: Nodo): void => {
    switch (n.k) {
      case "num":
        return;
      case "ref":
        if (!permitidas.has(n.clave)) {
          throw new FormulaError(`Campo desconocido o no numérico: ${n.clave}`);
        }
        return;
      case "neg":
        visitar(n.e);
        return;
      case "bin":
        visitar(n.izq);
        visitar(n.der);
        return;
      case "llamada": {
        const aridad = FUNCIONES[n.nombre];
        if (!aridad) throw new FormulaError(`Función no permitida: ${n.nombre}`);
        if (n.args.length < aridad[0] || n.args.length > aridad[1]) {
          throw new FormulaError(`Número de argumentos incorrecto en ${n.nombre}`);
        }
        n.args.forEach(visitar);
        return;
      }
    }
  };

  visitar(arbol);
  return arbol;
}

export function validarFormula(fuente: string, refs: RefFormula[]): void {
  compilar(fuente, refs);
}

export function evaluarFormula(
  fuente: string,
  scope: Record<string, number | null | undefined>,
  refs: RefFormula[],
): number | null {
  const arbol = compilar(fuente, refs);

  const valor = (n: Nodo): number => {
    switch (n.k) {
      case "num":
        return n.v;
      case "ref": {
        const v = scope[n.clave];
        if (v === null || v === undefined || !Number.isFinite(v)) {
          throw new FormulaError(`Falta el valor de ${n.clave}`);
        }
        return v;
      }
      case "neg":
        return -valor(n.e);
      case "bin": {
        const a = valor(n.izq);
        const b = valor(n.der);
        if (n.op === "+") return a + b;
        if (n.op === "-") return a - b;
        if (n.op === "*") return a * b;
        if (b === 0) throw new FormulaError("División entre cero");
        return a / b;
      }
      case "llamada": {
        if (n.nombre === "si") {
          return valor(n.args[0]) !== 0 ? valor(n.args[1]) : valor(n.args[2]);
        }
        return Math.max(...n.args.map(valor));
      }
    }
  };

  const r = valor(arbol);
  return Number.isFinite(r) ? r : null;
}
```

- [ ] **Step 4: Ejecutar y comprobar**

Run: `npm test -- tests/formula.test.ts`
Expected: PASS. Si algún caso falla, corregir el parser, no el test.

- [ ] **Step 5: Commit**

```bash
git add src/lib/formula.ts tests/formula.test.ts
git commit -m "Añadir el parser y evaluador restringido de fórmulas"
```

---

### Task 7: Plantillas — claves, tipos y validación

**Files:**
- Create: `src/lib/templates.ts`, `tests/templates.test.ts`

**Interfaces:**
- Consumes: `validarFormula`, `FormulaError` de `@/lib/formula`; `zod`.
- Produces:
  - `TIPOS`, `TipoCampo`, `MAX_CAMPOS = 30`, `MAX_OPCIONES = 20`
  - `interface CampoDef { id: string; clave: string; tipo: TipoCampo; etiqueta: string; ayuda?: string; requerido: boolean; opciones?: string[]; min?: number; max?: number; formula?: string }`
  - `claveDesde(etiqueta: string): string`
  - `asignarClaves(campos: { etiqueta: string }[]): string[]`
  - `refsFormula(campos: CampoDef[]): RefFormula[]`
  - `validarPlantilla(campos: unknown): { ok: true; campos: CampoDef[] } | { ok: false; errores: { indice: number; mensaje: string }[] }`
  - `valoresVisibles(campos: CampoDef[], datos: Record<string, unknown>): Record<string, unknown>` — filtra los valores que corresponden a campos existentes.

- [ ] **Step 1: Escribir el test**

Create `tests/templates.test.ts`:

```ts
import { describe, expect, it } from "vitest";
import {
  MAX_CAMPOS,
  asignarClaves,
  claveDesde,
  refsFormula,
  validarPlantilla,
  valoresVisibles,
  type CampoDef,
} from "@/lib/templates";

const base = (extra: Partial<CampoDef> = {}): CampoDef => ({
  id: "00000000-0000-0000-0000-000000000001",
  clave: "campo",
  tipo: "texto_corto",
  etiqueta: "Campo",
  requerido: false,
  ...extra,
});

describe("claveDesde", () => {
  it("quita acentos y espacios", () => {
    expect(claveDesde("Riesgo en dólares")).toBe("riesgo_en_dolares");
    expect(claveDesde("  ¿Qué tal?  ")).toBe("que_tal");
  });

  it("nunca devuelve vacío", () => {
    expect(claveDesde("???")).toBe("campo");
  });
});

describe("asignarClaves", () => {
  it("desambigua repetidas", () => {
    expect(asignarClaves([{ etiqueta: "Setup" }, { etiqueta: "Setup" }, { etiqueta: "setup" }])).toEqual([
      "setup",
      "setup_2",
      "setup_3",
    ]);
  });
});

describe("validarPlantilla", () => {
  it("acepta una plantilla correcta", () => {
    const r = validarPlantilla([base(), base({ id: "2", clave: "nota", tipo: "parrafo", etiqueta: "Nota" })]);
    expect(r.ok).toBe(true);
  });

  it("acepta plantilla vacía", () => {
    expect(validarPlantilla([]).ok).toBe(true);
  });

  it("rechaza claves repetidas", () => {
    const r = validarPlantilla([base(), base({ id: "2" })]);
    expect(r.ok).toBe(false);
  });

  it("rechaza tipo desconocido", () => {
    const r = validarPlantilla([base({ tipo: "video" as never })]);
    expect(r.ok).toBe(false);
  });

  it("rechaza selección sin opciones", () => {
    const r = validarPlantilla([base({ tipo: "seleccion", opciones: [] })]);
    expect(r.ok).toBe(false);
  });

  it("rechaza más de 20 opciones", () => {
    const r = validarPlantilla([
      base({ tipo: "seleccion", opciones: Array.from({ length: 21 }, (_, i) => `o${i}`) }),
    ]);
    expect(r.ok).toBe(false);
  });

  it("rechaza escala con min >= max", () => {
    const r = validarPlantilla([base({ tipo: "escala", min: 5, max: 5 })]);
    expect(r.ok).toBe(false);
  });

  it("rechaza más de 30 campos", () => {
    const campos = Array.from({ length: MAX_CAMPOS + 1 }, (_, i) =>
      base({ id: String(i), clave: `c${i}`, etiqueta: `C${i}` }),
    );
    expect(validarPlantilla(campos).ok).toBe(false);
  });

  it("rechaza un calculado que usa un campo no numérico", () => {
    const r = validarPlantilla([
      base({ id: "1", clave: "nota", tipo: "parrafo", etiqueta: "Nota" }),
      base({ id: "2", clave: "calc", tipo: "calculado", etiqueta: "Calc", formula: "nota * 2" }),
    ]);
    expect(r.ok).toBe(false);
  });

  it("acepta un calculado que usa un número y un fijo", () => {
    const r = validarPlantilla([
      base({ id: "1", clave: "entrada", tipo: "numero", etiqueta: "Entrada" }),
      base({ id: "2", clave: "calc", tipo: "calculado", etiqueta: "Calc", formula: "entrada * rr" }),
    ]);
    expect(r.ok).toBe(true);
  });

  it("rechaza un calculado que usa otro calculado", () => {
    const r = validarPlantilla([
      base({ id: "1", clave: "entrada", tipo: "numero", etiqueta: "Entrada" }),
      base({ id: "2", clave: "a", tipo: "calculado", etiqueta: "A", formula: "entrada * 2" }),
      base({ id: "3", clave: "b", tipo: "calculado", etiqueta: "B", formula: "a + 1" }),
    ]);
    expect(r.ok).toBe(false);
  });
});

describe("refsFormula", () => {
  it("marca numéricos y escala, y añade los fijos", () => {
    const campos = [
      base({ id: "1", clave: "n", tipo: "numero" }),
      base({ id: "2", clave: "e", tipo: "escala", min: 1, max: 5 }),
      base({ id: "3", clave: "t", tipo: "texto_corto" }),
    ];
    const refs = refsFormula(campos);
    expect(refs).toContainEqual({ clave: "n", numerico: true });
    expect(refs).toContainEqual({ clave: "e", numerico: true });
    expect(refs).toContainEqual({ clave: "t", numerico: false });
    expect(refs).toContainEqual({ clave: "riesgo_usd", numerico: true });
    expect(refs).toContainEqual({ clave: "rr", numerico: true });
  });
});

describe("valoresVisibles", () => {
  it("conserva los valores de campos existentes y oculta los demás", () => {
    const campos = [base({ id: "1", clave: "a" })];
    expect(valoresVisibles(campos, { a: 1, b: 2 })).toEqual({ a: 1 });
  });

  it("si el campo se vuelve a crear con la misma clave, el valor reaparece", () => {
    const datos = { a: 1, b: 2 };
    const conB = [base({ id: "1", clave: "a" }), base({ id: "2", clave: "b" })];
    expect(valoresVisibles(conB, datos)).toEqual({ a: 1, b: 2 });
  });
});
```

- [ ] **Step 2: Ejecutar para verlo fallar**

Run: `npm test -- tests/templates.test.ts`
Expected: FAIL «Failed to resolve import "@/lib/templates"».

- [ ] **Step 3: Implementar**

Create `src/lib/templates.ts`:

```ts
import { z } from "zod";
import { FormulaError, validarFormula, type RefFormula } from "@/lib/formula";

export const TIPOS = [
  "texto_corto",
  "parrafo",
  "numero",
  "fecha",
  "hora",
  "seleccion",
  "si_no",
  "escala",
  "imagen",
  "calculado",
] as const;

export type TipoCampo = (typeof TIPOS)[number];

export const MAX_CAMPOS = 30;
export const MAX_OPCIONES = 20;

export interface CampoDef {
  id: string;
  clave: string;
  tipo: TipoCampo;
  etiqueta: string;
  ayuda?: string;
  requerido: boolean;
  opciones?: string[];
  min?: number;
  max?: number;
  formula?: string;
}

export const CAMPOS_FIJOS: RefFormula[] = [
  { clave: "riesgo_usd", numerico: true },
  { clave: "riesgo_pct", numerico: true },
  { clave: "rr", numerico: true },
];

export function claveDesde(etiqueta: string): string {
  const base = etiqueta
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "_")
    .replace(/^_+|_+$/g, "");
  return base || "campo";
}

export function asignarClaves(campos: { etiqueta: string }[]): string[] {
  const usadas = new Map<string, number>();
  return campos.map((c) => {
    const base = claveDesde(c.etiqueta);
    const n = usadas.get(base) ?? 0;
    usadas.set(base, n + 1);
    return n === 0 ? base : `${base}_${n + 1}`;
  });
}

export function refsFormula(campos: CampoDef[]): RefFormula[] {
  const propias = campos.map<RefFormula>((c) => ({
    clave: c.clave,
    numerico: c.tipo === "numero" || c.tipo === "escala",
  }));
  return [...propias, ...CAMPOS_FIJOS];
}

const campoSchema = z.object({
  id: z.string().uuid("Cada campo necesita un identificador válido."),
  clave: z
    .string()
    .regex(/^[a-z][a-z0-9_]*$/, "La clave solo admite minúsculas, números y guion bajo."),
  tipo: z.enum(TIPOS, { message: "Tipo de campo desconocido." }),
  etiqueta: z.string().trim().min(1, "La etiqueta no puede estar vacía.").max(60),
  ayuda: z.string().max(200).optional(),
  requerido: z.boolean(),
  opciones: z.array(z.string().trim().min(1)).min(1).max(MAX_OPCIONES).optional(),
  min: z.number().optional(),
  max: z.number().optional(),
  formula: z.string().max(200).optional(),
});

export type ResultadoPlantilla =
  | { ok: true; campos: CampoDef[] }
  | { ok: false; errores: { indice: number; mensaje: string }[] };

export function validarPlantilla(entrada: unknown): ResultadoPlantilla {
  const lista = z.array(z.unknown()).safeParse(entrada);
  if (!lista.success) {
    return { ok: false, errores: [{ indice: -1, mensaje: "La plantilla debe ser una lista." }] };
  }
  if (lista.data.length > MAX_CAMPOS) {
    return { ok: false, errores: [{ indice: -1, mensaje: `Máximo ${MAX_CAMPOS} campos.` }] };
  }

  const errores: { indice: number; mensaje: string }[] = [];
  const campos: CampoDef[] = [];

  lista.data.forEach((bruto, indice) => {
    const r = campoSchema.safeParse(bruto);
    if (!r.success) {
      errores.push({ indice, mensaje: r.error.issues[0]?.message ?? "Campo inválido." });
      return;
    }
    const c = r.data as CampoDef;
    if (["texto_corto", "parrafo", "numero", "fecha", "hora", "si_no", "imagen", "calculado"].includes(c.tipo)) {
      if (c.opciones) errores.push({ indice, mensaje: "Solo las selecciones llevan opciones." });
    }
    if (c.tipo === "seleccion" && (!c.opciones || c.opciones.length === 0)) {
      errores.push({ indice, mensaje: "Una selección necesita al menos una opción." });
    }
    if (c.tipo === "escala") {
      if (c.min === undefined || c.max === undefined || c.min >= c.max) {
        errores.push({ indice, mensaje: "La escala necesita un mínimo menor que el máximo." });
      }
    }
    if (c.tipo === "calculado" && !c.formula) {
      errores.push({ indice, mensaje: "Un campo calculado necesita una fórmula." });
    }
    campos.push(c);
  });

  const claves = new Map<string, number>();
  campos.forEach((c, indice) => {
    if (claves.has(c.clave)) {
      errores.push({ indice, mensaje: `La clave «${c.clave}» está repetida.` });
    }
    claves.set(c.clave, indice);
  });

  // Los calculados solo pueden leer campos numéricos de la plantilla y los fijos,
  // nunca otros calculados: evita cadenas y ciclos.
  const refs = refsFormula(campos.filter((c) => c.tipo !== "calculado"));
  campos.forEach((c, indice) => {
    if (c.tipo !== "calculado" || !c.formula) return;
    try {
      validarFormula(c.formula, refs);
    } catch (e) {
      if (e instanceof FormulaError) errores.push({ indice, mensaje: e.message });
      else errores.push({ indice, mensaje: "Fórmula inválida." });
    }
  });

  if (errores.length > 0) return { ok: false, errores };
  return { ok: true, campos };
}

/** Devuelve solo los valores que corresponden a campos que existen hoy. */
export function valoresVisibles(
  campos: CampoDef[],
  datos: Record<string, unknown>,
): Record<string, unknown> {
  const claves = new Set(campos.map((c) => c.clave));
  const out: Record<string, unknown> = {};
  for (const [k, v] of Object.entries(datos ?? {})) {
    if (claves.has(k)) out[k] = v;
  }
  return out;
}
```

- [ ] **Step 4: Ejecutar y comprobar**

Run: `npm test -- tests/templates.test.ts`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/templates.ts tests/templates.test.ts
git commit -m "Añadir el esquema y la validación de plantillas"
```

---

### Task 8: Métricas y curva de resultados

**Files:**
- Create: `src/lib/stats.ts`, `tests/stats.test.ts`

**Interfaces:**
- Consumes: nada.
- Produces:
  - `type Resultado = "win" | "loss" | "be"`
  - `interface EntradaParaStats { fecha: string; resultado: Resultado; riesgo_usd: number; rr: number }`
  - `interface Metricas { total; wins; losses; be; winRate: number | null; rrMedio: number | null; neto: number; racha: { tipo: "win" | "loss" | "ninguna"; n: number } }`
  - `calcularMetricas(e: EntradaParaStats[]): Metricas`
  - `curvaResultados(e: EntradaParaStats[]): { indice: number; fecha: string; acumulado: number }[]`
  - `ordenarPorFecha(e: EntradaParaStats[]): EntradaParaStats[]`

- [ ] **Step 1: Escribir el test**

Create `tests/stats.test.ts`:

```ts
import { describe, expect, it } from "vitest";
import { calcularMetricas, curvaResultados, type EntradaParaStats } from "@/lib/stats";

const e = (fecha: string, resultado: EntradaParaStats["resultado"], riesgo = 100, rr = 1): EntradaParaStats => ({
  fecha,
  resultado,
  riesgo_usd: riesgo,
  rr,
});

describe("calcularMetricas", () => {
  it("cuenta resultados y calcula el win rate sobre las decididas", () => {
    const m = calcularMetricas([e("2026-01-01", "win"), e("2026-01-02", "loss"), e("2026-01-03", "be")]);
    expect(m.total).toBe(3);
    expect(m.wins).toBe(1);
    expect(m.losses).toBe(1);
    expect(m.be).toBe(1);
    expect(m.winRate).toBe(0.5);
  });

  it("devuelve winRate null si no hay operaciones decididas", () => {
    expect(calcularMetricas([e("2026-01-01", "be")]).winRate).toBeNull();
    expect(calcularMetricas([]).winRate).toBeNull();
  });

  it("calcula el neto según la regla de la spec", () => {
    const m = calcularMetricas([e("2026-01-01", "win", 100, 1.5), e("2026-01-02", "loss", 100), e("2026-01-03", "be", 100, 2)]);
    expect(m.neto).toBe(50);
  });

  it("no arrastra ruido de coma flotante", () => {
    const m = calcularMetricas([e("2026-01-01", "win", 33.33, 1.1), e("2026-01-02", "loss", 0.1)]);
    expect(m.neto).toBe(36.56);
  });

  it("redondea la suma de dos centavos sin arrastrar 0.30000000000000004", () => {
    const m = calcularMetricas([e("2026-01-01", "win", 0.1, 1), e("2026-01-02", "win", 0.2, 1)]);
    expect(m.neto).toBe(0.3);
  });

  it("calcula la media de RR sobre todas las entradas", () => {
    const m = calcularMetricas([e("2026-01-01", "win", 100, 1), e("2026-01-02", "loss", 100, 2)]);
    expect(m.rrMedio).toBe(1.5);
  });

  it("la racha cuenta las últimas iguales desde la más reciente", () => {
    const m = calcularMetricas([
      e("2026-01-01", "loss"),
      e("2026-01-02", "win"),
      e("2026-01-03", "win"),
      e("2026-01-04", "win"),
    ]);
    expect(m.racha).toEqual({ tipo: "win", n: 3 });
  });

  it("un break-even rompe la racha", () => {
    const m = calcularMetricas([e("2026-01-01", "win"), e("2026-01-02", "be")]);
    expect(m.racha).toEqual({ tipo: "ninguna", n: 0 });
  });

  it("sin entradas todo a cero", () => {
    const m = calcularMetricas([]);
    expect(m.total).toBe(0);
    expect(m.neto).toBe(0);
    expect(m.racha).toEqual({ tipo: "ninguna", n: 0 });
  });
});

describe("curvaResultados", () => {
  it("ordena por fecha y acumula", () => {
    const c = curvaResultados([e("2026-01-03", "loss"), e("2026-01-01", "win", 100, 1.5), e("2026-01-02", "be")]);
    expect(c.map((p) => p.acumulado)).toEqual([150, 150, 50]);
    expect(c.map((p) => p.indice)).toEqual([1, 2, 3]);
  });

  it("vacía devuelve lista vacía", () => {
    expect(curvaResultados([])).toEqual([]);
  });
});
```

- [ ] **Step 2: Ejecutar para verlo fallar**

Run: `npm test -- tests/stats.test.ts`
Expected: FAIL «Failed to resolve import "@/lib/stats"».

- [ ] **Step 3: Implementar**

Create `src/lib/stats.ts`:

```ts
export type Resultado = "win" | "loss" | "be";

export interface EntradaParaStats {
  fecha: string;
  resultado: Resultado;
  riesgo_usd: number;
  rr: number;
}

export interface Metricas {
  total: number;
  wins: number;
  losses: number;
  be: number;
  winRate: number | null;
  rrMedio: number | null;
  neto: number;
  racha: { tipo: "win" | "loss" | "ninguna"; n: number };
}

const dosDecimales = (n: number) => Math.round(n * 100) / 100;

export function ordenarPorFecha(entradas: EntradaParaStats[]): EntradaParaStats[] {
  return [...entradas].sort((a, b) => a.fecha.localeCompare(b.fecha));
}

function aportacion(x: EntradaParaStats): number {
  if (x.resultado === "win") return x.riesgo_usd * x.rr;
  if (x.resultado === "loss") return -x.riesgo_usd;
  return 0;
}

export function calcularMetricas(entradas: EntradaParaStats[]): Metricas {
  const e = ordenarPorFecha(entradas);
  const wins = e.filter((x) => x.resultado === "win").length;
  const losses = e.filter((x) => x.resultado === "loss").length;
  const be = e.filter((x) => x.resultado === "be").length;
  const decididas = wins + losses;

  let tipo: "win" | "loss" | "ninguna" = "ninguna";
  let n = 0;
  for (let i = e.length - 1; i >= 0; i--) {
    const r = e[i].resultado;
    if (r === "be") break;
    if (tipo === "ninguna") {
      tipo = r;
      n = 1;
    } else if (r === tipo) {
      n++;
    } else {
      break;
    }
  }

  const neto = e.reduce((s, x) => s + aportacion(x), 0);

  return {
    total: e.length,
    wins,
    losses,
    be,
    winRate: decididas === 0 ? null : dosDecimales(wins / decididas),
    rrMedio: e.length === 0 ? null : dosDecimales(e.reduce((s, x) => s + x.rr, 0) / e.length),
    neto: dosDecimales(neto),
    racha: { tipo, n: tipo === "ninguna" ? 0 : n },
  };
}

export function curvaResultados(
  entradas: EntradaParaStats[],
): { indice: number; fecha: string; acumulado: number }[] {
  const e = ordenarPorFecha(entradas);
  let acc = 0;
  return e.map((x, i) => {
    acc += aportacion(x);
    return { indice: i + 1, fecha: x.fecha, acumulado: dosDecimales(acc) };
  });
}
```

- [ ] **Step 4: Ejecutar y comprobar**

Run: `npm test -- tests/stats.test.ts`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/stats.ts tests/stats.test.ts
git commit -m "Añadir las métricas y la curva de resultados"
```

---

### Task 9: Fecha local

**Files:**
- Create: `src/lib/fechas.ts`, `tests/fechas.test.ts`

**Interfaces:**
- Consumes: nada.
- Produces: `fechaLocal(d?: Date, zona?: string): string` — devuelve `YYYY-MM-DD` en la zona dada (por defecto `Europe/Madrid`).
- `esFechaISO(s: string): boolean`

- [ ] **Step 1: Escribir el test**

Create `tests/fechas.test.ts`:

```ts
import { describe, expect, it } from "vitest";
import { esFechaISO, fechaLocal } from "@/lib/fechas";

describe("fechaLocal", () => {
  it("no se corre de día a las 23:30 hora de Madrid", () => {
    // 23:30 del 26 de noviembre en Madrid = 22:30 UTC (invierno)
    expect(fechaLocal(new Date("2026-11-26T22:30:00Z"), "Europe/Madrid")).toBe("2026-11-26");
  });

  it("a las 00:30 hora de Madrid ya es el día siguiente", () => {
    expect(fechaLocal(new Date("2026-11-26T23:30:00Z"), "Europe/Madrid")).toBe("2026-11-27");
  });

  it("respeta otra zona", () => {
    expect(fechaLocal(new Date("2026-11-26T23:30:00Z"), "America/Mexico_City")).toBe("2026-11-26");
  });
});

describe("esFechaISO", () => {
  it("acepta el formato correcto", () => {
    expect(esFechaISO("2026-11-26")).toBe(true);
  });
  it("rechaza otros formatos y fechas imposibles", () => {
    expect(esFechaISO("26/11/2026")).toBe(false);
    expect(esFechaISO("2026-13-01")).toBe(false);
    expect(esFechaISO("2026-02-30")).toBe(false);
  });
});
```

- [ ] **Step 2: Ejecutar para verlo fallar**

Run: `npm test -- tests/fechas.test.ts`
Expected: FAIL «Failed to resolve import "@/lib/fechas"».

- [ ] **Step 3: Implementar**

Create `src/lib/fechas.ts`:

```ts
export const ZONA_POR_DEFECTO = "Europe/Madrid";

export function fechaLocal(d: Date = new Date(), zona: string = ZONA_POR_DEFECTO): string {
  const partes = new Intl.DateTimeFormat("en-CA", {
    timeZone: zona,
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
  }).formatToParts(d);
  const get = (t: string) => partes.find((p) => p.type === t)?.value ?? "";
  return `${get("year")}-${get("month")}-${get("day")}`;
}

export function esFechaISO(s: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(s)) return false;
  const [a, m, d] = s.split("-").map(Number);
  const fecha = new Date(Date.UTC(a, m - 1, d));
  return (
    fecha.getUTCFullYear() === a && fecha.getUTCMonth() === m - 1 && fecha.getUTCDate() === d
  );
}
```

- [ ] **Step 4: Ejecutar y comprobar**

Run: `npm test -- tests/fechas.test.ts`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/fechas.ts tests/fechas.test.ts
git commit -m "Añadir el manejo de la fecha local sin corrimiento de día"
```

---

### Task 10: Perfiles, sesión y acceso

**Files:**
- Create: `src/lib/db.ts`, `src/lib/auth.ts`, `src/app/api/perfiles/route.ts`, `src/app/api/perfiles/pin/route.ts`, `src/app/api/sesion/route.ts`, `src/app/entrar/page.tsx`, `src/app/entrar/crear/page.tsx`, `src/app/perfiles/page.tsx`, `src/components/Cabecera.tsx`, `src/app/layout.tsx` (sustituir)

**Interfaces:**
- Consumes: `pin.ts`, `session.ts`, `invite.ts`, esquema de la Tarea 2.
- Produces:
  - `db(): SupabaseClient`
  - `interface Perfil { id: string; nombre: string; color: string; token_version: number }`
  - `sesionActual(): Promise<Perfil | null>`
  - `exigirSesion(): Promise<Perfil>` — lanza `RespuestaError(401)`.
  - `class RespuestaError extends Error { constructor(status: number, mensaje: string) }`
  - `respuestaError(e: unknown): Response`

- [ ] **Step 1: Crear el cliente de base de datos**

Create `src/lib/db.ts`:

```ts
import { createClient, type SupabaseClient } from "@supabase/supabase-js";

let cliente: SupabaseClient | null = null;

export function db(): SupabaseClient {
  if (typeof window !== "undefined") {
    throw new Error("El cliente de Supabase solo puede usarse en el servidor.");
  }
  if (cliente) return cliente;
  const url = process.env.SUPABASE_URL;
  const clave = process.env.SUPABASE_SERVICE_ROLE_KEY;
  if (!url || !clave) {
    throw new Error("Faltan SUPABASE_URL o SUPABASE_SERVICE_ROLE_KEY en el entorno.");
  }
  cliente = createClient(url, clave, {
    auth: { persistSession: false, autoRefreshToken: false },
  });
  return cliente;
}
```

- [ ] **Step 2: Crear la capa de sesión**

Create `src/lib/auth.ts`:

```ts
import { cookies } from "next/headers";
import { SESSION_COOKIE, leerSesion, type SesionPayload } from "@/lib/session";
import { db } from "@/lib/db";

export interface Perfil {
  id: string;
  nombre: string;
  color: string;
  token_version: number;
}

export class RespuestaError extends Error {
  constructor(
    readonly status: number,
    mensaje: string,
  ) {
    super(mensaje);
    this.name = "RespuestaError";
  }
}

export function respuestaError(e: unknown): Response {
  if (e instanceof RespuestaError) {
    return Response.json({ error: e.message }, { status: e.status });
  }
  console.error(e);
  return Response.json({ error: "Algo falló en el servidor." }, { status: 500 });
}

export async function sesionPayload(): Promise<SesionPayload | null> {
  const jar = await cookies();
  const token = jar.get(SESSION_COOKIE)?.value;
  if (!token) return null;
  return leerSesion(token);
}

export async function sesionActual(): Promise<Perfil | null> {
  const payload = await sesionPayload();
  if (!payload) return null;
  const { data, error } = await db()
    .from("perfiles")
    .select("id, nombre, color, token_version")
    .eq("id", payload.pid)
    .maybeSingle();
  if (error || !data) return null;
  // Si el PIN se reinició, el token viejo deja de valer.
  if (data.token_version !== payload.tv) return null;
  return data as Perfil;
}

export async function exigirSesion(): Promise<Perfil> {
  const p = await sesionActual();
  if (!p) throw new RespuestaError(401, "Necesitas entrar con tu perfil.");
  return p;
}
```

- [ ] **Step 3: Crear la API de perfiles**

Create `src/app/api/perfiles/route.ts`:

```ts
import { z } from "zod";
import { db } from "@/lib/db";
import { hashPin, validarPin } from "@/lib/pin";
import { codigoValido } from "@/lib/invite";
import { firmarSesion, SESSION_COOKIE, SESSION_MAX_AGE } from "@/lib/session";
import { RespuestaError, respuestaError } from "@/lib/auth";

const esquema = z.object({
  nombre: z.string().trim().min(2, "El nombre necesita al menos 2 letras.").max(20),
  color: z.string().regex(/^#[0-9a-fA-F]{6}$/, "Color inválido."),
  pin: z.string(),
  pinRepetido: z.string(),
  codigo: z.string(),
});

const COLORES = ["#f97316", "#22c55e", "#3b82f6", "#a855f7", "#ef4444", "#14b8a6"];

export async function GET() {
  const { data, error } = await db().from("perfiles").select("id, nombre, color").order("nombre");
  if (error) return Response.json({ error: "No se pudieron leer los perfiles." }, { status: 500 });
  return Response.json({ perfiles: data });
}

export async function POST(req: Request) {
  try {
    const cuerpo = esquema.safeParse(await req.json());
    if (!cuerpo.success) {
      throw new RespuestaError(400, cuerpo.error.issues[0]?.message ?? "Datos inválidos.");
    }
    const { nombre, color, pin, pinRepetido, codigo } = cuerpo.data;

    if (pin !== pinRepetido) throw new RespuestaError(400, "Los dos PIN no coinciden.");
    const errorPin = validarPin(pin);
    if (errorPin) throw new RespuestaError(400, errorPin);
    if (!COLORES.includes(color.toLowerCase())) throw new RespuestaError(400, "Elige uno de los colores disponibles.");
    if (!codigoValido(codigo, process.env.INVITACION_CODIGO)) {
      throw new RespuestaError(400, "No se pudo crear el perfil con esos datos.");
    }

    const pin_hash = await hashPin(pin);
    const { data, error } = await db()
      .from("perfiles")
      .insert({ nombre, color: color.toLowerCase(), pin_hash })
      .select("id, nombre, color, token_version")
      .single();

    // Nombre repetido: mismo mensaje genérico que un código incorrecto.
    if (error || !data) throw new RespuestaError(400, "No se pudo crear el perfil con esos datos.");

    await db().from("plantillas").insert({ perfil_id: data.id, campos: [] });

    const token = await firmarSesion({ pid: data.id, tv: data.token_version });
    const res = Response.json({ perfil: { id: data.id, nombre: data.nombre, color: data.color } });
    res.headers.append(
      "Set-Cookie",
      `${SESSION_COOKIE}=${token}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${SESSION_MAX_AGE}`,
    );
    return res;
  } catch (e) {
    return respuestaError(e);
  }
}
```

- [ ] **Step 4: Crear el reinicio de PIN**

Create `src/app/api/perfiles/pin/route.ts`:

```ts
import { z } from "zod";
import { db } from "@/lib/db";
import { hashPin, validarPin } from "@/lib/pin";
import { RespuestaError, exigirSesion, respuestaError } from "@/lib/auth";
import { verificarPin } from "@/lib/pin";

const esquema = z.object({
  perfilObjetivo: z.string().uuid(),
  miPin: z.string(),
  pinNuevo: z.string(),
});

export async function POST(req: Request) {
  try {
    const yo = await exigirSesion();
    const cuerpo = esquema.safeParse(await req.json());
    if (!cuerpo.success) throw new RespuestaError(400, "Datos inválidos.");
    const { perfilObjetivo, miPin, pinNuevo } = cuerpo.data;

    const errorPin = validarPin(pinNuevo);
    if (errorPin) throw new RespuestaError(400, errorPin);

    const { data: mio } = await db().from("perfiles").select("pin_hash").eq("id", yo.id).maybeSingle();
    if (!mio || !(await verificarPin(miPin, mio.pin_hash))) {
      throw new RespuestaError(400, "Tu PIN no es correcto.");
    }

    const { data: objetivo } = await db()
      .from("perfiles")
      .select("id, token_version")
      .eq("id", perfilObjetivo)
      .maybeSingle();
    if (!objetivo) throw new RespuestaError(404, "No se pudo reiniciar ese PIN.");

    const pin_hash = await hashPin(pinNuevo);
    const { error } = await db()
      .from("perfiles")
      .update({
        pin_hash,
        token_version: objetivo.token_version + 1,
        intentos_fallidos: 0,
        bloqueado_hasta: null,
      })
      .eq("id", perfilObjetivo);
    if (error) throw new RespuestaError(500, "No se pudo reiniciar el PIN.");

    return Response.json({ ok: true });
  } catch (e) {
    return respuestaError(e);
  }
}
```

- [ ] **Step 5: Crear el login y el logout**

Create `src/app/api/sesion/route.ts`:

```ts
import { z } from "zod";
import { db } from "@/lib/db";
import { puedeIntentar, trasExito, trasFallo, verificarPin } from "@/lib/pin";
import { firmarSesion, SESSION_COOKIE, SESSION_MAX_AGE } from "@/lib/session";
import { RespuestaError, respuestaError } from "@/lib/auth";

const esquema = z.object({
  perfilId: z.string().uuid(),
  pin: z.string().max(12),
});

const GENÉRICO = "Perfil o PIN incorrectos.";

export async function POST(req: Request) {
  try {
    const cuerpo = esquema.safeParse(await req.json());
    if (!cuerpo.success) throw new RespuestaError(400, GENÉRICO);
    const { perfilId, pin } = cuerpo.data;

    const { data: perfil } = await db()
      .from("perfiles")
      .select("id, nombre, color, pin_hash, token_version, intentos_fallidos, bloqueado_hasta")
      .eq("id", perfilId)
      .maybeSingle();

    if (!perfil) throw new RespuestaError(400, GENÉRICO);

    const ahora = new Date();
    const estado = {
      intentosFallidos: perfil.intentos_fallidos,
      bloqueadoHasta: perfil.bloqueado_hasta ? new Date(perfil.bloqueado_hasta) : null,
    };
    const permiso = puedeIntentar(estado, ahora);
    if (!permiso.ok) {
      throw new RespuestaError(
        429,
        `Demasiados intentos. Espera ${Math.ceil(permiso.esperarMs / 1000)} segundos.`,
      );
    }

    if (!(await verificarPin(pin, perfil.pin_hash))) {
      const siguiente = trasFallo(perfil.intentos_fallidos, ahora);
      await db()
        .from("perfiles")
        .update({
          intentos_fallidos: siguiente.intentosFallidos,
          bloqueado_hasta: siguiente.bloqueadoHasta?.toISOString() ?? null,
        })
        .eq("id", perfil.id);
      throw new RespuestaError(400, GENÉRICO);
    }

    const limpio = trasExito();
    await db()
      .from("perfiles")
      .update({ intentos_fallidos: limpio.intentosFallidos, bloqueado_hasta: null })
      .eq("id", perfil.id);

    const token = await firmarSesion({ pid: perfil.id, tv: perfil.token_version });
    const res = Response.json({ perfil: { id: perfil.id, nombre: perfil.nombre, color: perfil.color } });
    res.headers.append(
      "Set-Cookie",
      `${SESSION_COOKIE}=${token}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${SESSION_MAX_AGE}`,
    );
    return res;
  } catch (e) {
    return respuestaError(e);
  }
}

export async function DELETE() {
  const res = Response.json({ ok: true });
  res.headers.append(
    "Set-Cookie",
    `${SESSION_COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`,
  );
  return res;
}

// Un enlace normal no puede enviar DELETE, así que /api/sesion?salir=1
// borra la cookie y redirige al inicio.
export async function GET(req: Request) {
  const url = new URL(req.url);
  if (url.searchParams.get("salir") !== "1") {
    return Response.json({ error: "Uso: /api/sesion?salir=1" }, { status: 400 });
  }
  const res = Response.redirect(new URL("/grupo", url.origin), 303);
  res.headers.append(
    "Set-Cookie",
    `${SESSION_COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`,
  );
  return res;
}
```

- [ ] **Step 6: Crear la cabecera**

Create `src/components/Cabecera.tsx`:

```tsx
import Link from "next/link";
import { sesionActual } from "@/lib/auth";

export default async function Cabecera() {
  const perfil = await sesionActual();
  return (
    <header className="border-b border-neutral-800 bg-neutral-950/80 backdrop-blur">
      <nav className="mx-auto flex max-w-4xl items-center gap-4 px-4 py-3 text-sm">
        <Link href="/grupo" className="font-semibold text-neutral-100">
          Journal
        </Link>
        {perfil ? (
          <>
            <Link href="/diario" className="text-neutral-400 hover:text-neutral-100">
              Mi diario
            </Link>
            <Link href="/plantilla" className="text-neutral-400 hover:text-neutral-100">
              Plantilla
            </Link>
            <Link href="/estadisticas" className="text-neutral-400 hover:text-neutral-100">
              Estadísticas
            </Link>
          </>
        ) : null}
        <Link href="/grupo" className="text-neutral-400 hover:text-neutral-100">
          Grupo
        </Link>
        <span className="ml-auto flex items-center gap-2">
          {perfil ? (
            <>
              <span className="h-2.5 w-2.5 rounded-full" style={{ background: perfil.color }} />
              <span className="text-neutral-300">{perfil.nombre}</span>
              <Link href="/perfiles" className="text-neutral-400 hover:text-neutral-100">
                Perfiles
              </Link>
              <Link href="/api/sesion?salir=1" className="text-neutral-500 hover:text-neutral-300">
                Salir
              </Link>
            </>
          ) : (
            <Link href="/entrar" className="rounded bg-neutral-100 px-3 py-1.5 font-medium text-neutral-900">
              Entrar
            </Link>
          )}
        </span>
      </nav>
    </header>
  );
}
```

Sustituir `src/app/layout.tsx`:

```tsx
import type { Metadata, Viewport } from "next";
import "./globals.css";
import Cabecera from "@/components/Cabecera";

export const metadata: Metadata = {
  title: "Journal del grupo",
  description: "Diario de trading privado",
  robots: { index: false, follow: false },
};

export const viewport: Viewport = {
  themeColor: "#0a0a0a",
  width: "device-width",
  initialScale: 1,
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="es">
      <body className="min-h-dvh bg-neutral-950 text-neutral-100">
        <Cabecera />
        <main className="mx-auto max-w-4xl px-4 py-6">{children}</main>
      </body>
    </html>
  );
}
```

- [ ] **Step 7: Crear las páginas de entrar y crear perfil**

Create `src/app/entrar/page.tsx`:

```tsx
"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";

type PerfilResumen = { id: string; nombre: string; color: string };

export default function Entrar() {
  const router = useRouter();
  const [perfiles, setPerfiles] = useState<PerfilResumen[]>([]);
  const [elegido, setElegido] = useState<PerfilResumen | null>(null);
  const [pin, setPin] = useState("");
  const [error, setError] = useState("");
  const [cargando, setCargando] = useState(false);

  useEffect(() => {
    fetch("/api/perfiles")
      .then((r) => r.json())
      .then((d) => setPerfiles(d.perfiles ?? []));
  }, []);

  async function entrar(e: React.FormEvent) {
    e.preventDefault();
    if (!elegido) return;
    setCargando(true);
    setError("");
    const r = await fetch("/api/sesion", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ perfilId: elegido.id, pin }),
    });
    setCargando(false);
    if (!r.ok) {
      const d = await r.json().catch(() => ({}));
      setError(d.error ?? "No se pudo entrar.");
      setPin("");
      return;
    }
    router.push("/diario");
    router.refresh();
  }

  if (!elegido) {
    return (
      <div className="space-y-4">
        <h1 className="text-xl font-semibold">¿Quién eres?</h1>
        <ul className="grid gap-2 sm:grid-cols-2">
          {perfiles.map((p) => (
            <li key={p.id}>
              <button
                onClick={() => setElegido(p)}
                className="flex w-full items-center gap-3 rounded-lg border border-neutral-800 bg-neutral-900 px-4 py-3 text-left hover:border-neutral-600"
              >
                <span className="h-3 w-3 rounded-full" style={{ background: p.color }} />
                {p.nombre}
              </button>
            </li>
          ))}
        </ul>
        <a href="/entrar/crear" className="inline-block text-sm text-neutral-400 underline">
          Crear un perfil nuevo
        </a>
      </div>
    );
  }

  return (
    <form onSubmit={entrar} className="mx-auto max-w-xs space-y-4">
      <h1 className="text-xl font-semibold">
        PIN de <span style={{ color: elegido.color }}>{elegido.nombre}</span>
      </h1>
      <input
        inputMode="numeric"
        autoComplete="off"
        autoFocus
        maxLength={4}
        value={pin}
        onChange={(e) => setPin(e.target.value.replace(/\D/g, ""))}
        className="w-full rounded-lg border border-neutral-700 bg-neutral-900 px-4 py-3 text-center text-2xl tracking-[0.5em]"
        placeholder="••••"
      />
      {error ? <p className="text-sm text-red-400">{error}</p> : null}
      <button
        disabled={pin.length !== 4 || cargando}
        className="w-full rounded-lg bg-neutral-100 py-3 font-medium text-neutral-900 disabled:opacity-40"
      >
        Entrar
      </button>
      <button type="button" onClick={() => setElegido(null)} className="w-full text-sm text-neutral-500">
        No soy yo
      </button>
    </form>
  );
}
```

Create `src/app/entrar/crear/page.tsx`:

```tsx
"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";

const COLORES = ["#f97316", "#22c55e", "#3b82f6", "#a855f7", "#ef4444", "#14b8a6"];

export default function CrearPerfil() {
  const router = useRouter();
  const [form, setForm] = useState({ nombre: "", color: COLORES[0], pin: "", pinRepetido: "", codigo: "" });
  const [error, setError] = useState("");
  const [cargando, setCargando] = useState(false);

  async function enviar(e: React.FormEvent) {
    e.preventDefault();
    setCargando(true);
    setError("");
    const r = await fetch("/api/perfiles", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    });
    setCargando(false);
    if (!r.ok) {
      const d = await r.json().catch(() => ({}));
      setError(d.error ?? "No se pudo crear el perfil.");
      return;
    }
    router.push("/plantilla");
    router.refresh();
  }

  const campo = "w-full rounded-lg border border-neutral-700 bg-neutral-900 px-3 py-2";

  return (
    <form onSubmit={enviar} className="mx-auto max-w-sm space-y-4">
      <h1 className="text-xl font-semibold">Crear perfil</h1>
      <label className="block text-sm">
        Nombre
        <input className={campo} maxLength={20} value={form.nombre}
          onChange={(e) => setForm({ ...form, nombre: e.target.value })} />
      </label>
      <div className="text-sm">
        Color
        <div className="mt-2 flex gap-2">
          {COLORES.map((c) => (
            <button key={c} type="button" onClick={() => setForm({ ...form, color: c })}
              className={`h-8 w-8 rounded-full ${form.color === c ? "ring-2 ring-neutral-100" : ""}`}
              style={{ background: c }} aria-label={`Color ${c}`} />
          ))}
        </div>
      </div>
      <label className="block text-sm">
        PIN de 4 dígitos
        <input className={campo} inputMode="numeric" maxLength={4} value={form.pin}
          onChange={(e) => setForm({ ...form, pin: e.target.value.replace(/\D/g, "") })} />
      </label>
      <label className="block text-sm">
        Repite el PIN
        <input className={campo} inputMode="numeric" maxLength={4} value={form.pinRepetido}
          onChange={(e) => setForm({ ...form, pinRepetido: e.target.value.replace(/\D/g, "") })} />
      </label>
      <label className="block text-sm">
        Código de invitación
        <input className={campo} value={form.codigo}
          onChange={(e) => setForm({ ...form, codigo: e.target.value })} />
      </label>
      {error ? <p className="text-sm text-red-400">{error}</p> : null}
      <button disabled={cargando}
        className="w-full rounded-lg bg-neutral-100 py-2.5 font-medium text-neutral-900 disabled:opacity-40">
        Crear perfil y entrar
      </button>
    </form>
  );
}
```

- [ ] **Step 8: Crear la página de reinicio de PIN**

Create `src/app/perfiles/page.tsx`:

```tsx
"use client";

import { useEffect, useState } from "react";

type PerfilResumen = { id: string; nombre: string; color: string };

export default function Perfiles() {
  const [perfiles, setPerfiles] = useState<PerfilResumen[]>([]);
  const [form, setForm] = useState({ perfilObjetivo: "", miPin: "", pinNuevo: "" });
  const [aviso, setAviso] = useState("");

  useEffect(() => {
    fetch("/api/perfiles").then((r) => r.json()).then((d) => setPerfiles(d.perfiles ?? []));
  }, []);

  async function reiniciar(e: React.FormEvent) {
    e.preventDefault();
    setAviso("");
    const r = await fetch("/api/perfiles/pin", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    });
    const d = await r.json().catch(() => ({}));
    setAviso(r.ok ? "PIN reiniciado. La sesión del otro perfil se cerró." : (d.error ?? "No se pudo reiniciar."));
    if (r.ok) setForm({ perfilObjetivo: "", miPin: "", pinNuevo: "" });
  }

  const campo = "w-full rounded-lg border border-neutral-700 bg-neutral-900 px-3 py-2";

  return (
    <form onSubmit={reiniciar} className="mx-auto max-w-sm space-y-4">
      <h1 className="text-xl font-semibold">Reiniciar un PIN</h1>
      <p className="text-sm text-neutral-400">
        Sirve cuando alguien olvida su PIN. Necesitas tu propio PIN para hacerlo.
      </p>
      <label className="block text-sm">
        Perfil a reiniciar
        <select className={campo} value={form.perfilObjetivo}
          onChange={(e) => setForm({ ...form, perfilObjetivo: e.target.value })}>
          <option value="">Elige un perfil…</option>
          {perfiles.map((p) => (
            <option key={p.id} value={p.id}>{p.nombre}</option>
          ))}
        </select>
      </label>
      <label className="block text-sm">
        Tu PIN
        <input className={campo} inputMode="numeric" maxLength={4} value={form.miPin}
          onChange={(e) => setForm({ ...form, miPin: e.target.value.replace(/\D/g, "") })} />
      </label>
      <label className="block text-sm">
        PIN nuevo
        <input className={campo} inputMode="numeric" maxLength={4} value={form.pinNuevo}
          onChange={(e) => setForm({ ...form, pinNuevo: e.target.value.replace(/\D/g, "") })} />
      </label>
      {aviso ? <p className="text-sm text-neutral-300">{aviso}</p> : null}
      <button className="w-full rounded-lg bg-neutral-100 py-2.5 font-medium text-neutral-900">
        Reiniciar PIN
      </button>
    </form>
  );
}
```

Añadir el enlace `Perfiles` a la cabecera ya está hecho en el paso 6. La página `/perfiles` queda
accesible desde arriba cuando hay sesión.

- [ ] **Step 9: Comprobar en el navegador**

Run: `npm run dev`
Abrir `http://localhost:3000/entrar/crear`, crear un perfil con el código de `INVITACION_CODIGO`.
Expected: entra y llega a `/plantilla` (aún vacía). Cerrar sesión y volver a entrar con el PIN.
Probar un PIN erróneo cinco veces: a la quinta aparece el mensaje de espera.

- [ ] **Step 10: Commit**

```bash
git add src/lib/db.ts src/lib/auth.ts src/app/api/perfiles src/app/api/sesion src/app/entrar src/app/perfiles src/components/Cabecera.tsx src/app/layout.tsx
git commit -m "Añadir perfiles, PIN, sesión y código de invitación"
```

---

### Task 11: Constructor de plantilla

**Files:**
- Create: `src/app/api/plantilla/route.ts`, `src/app/plantilla/page.tsx`, `src/components/ConstructorPlantilla.tsx`

**Interfaces:**
- Consumes: `exigirSesion`, `validarPlantilla`, `asignarClaves`, `db()`.
- Produces:
  - `GET /api/plantilla` → `{ campos: CampoDef[] }` del perfil en sesión.
  - `PUT /api/plantilla` con `{ campos: CampoDef[] }` → `{ campos: CampoDef[] }` normalizado; 400 con `{ errores: { indice, mensaje }[] }` si no valida.

- [ ] **Step 1: Crear la API de plantilla**

Create `src/app/api/plantilla/route.ts`:

```ts
import { z } from "zod";
import { db } from "@/lib/db";
import { exigirSesion, RespuestaError, respuestaError } from "@/lib/auth";
import { asignarClaves, refsFormula, validarPlantilla, type CampoDef } from "@/lib/templates";

export async function GET() {
  try {
    const yo = await exigirSesion();
    const { data, error } = await db()
      .from("plantillas")
      .select("campos")
      .eq("perfil_id", yo.id)
      .maybeSingle();
    if (error) throw new RespuestaError(500, "No se pudo leer tu plantilla.");
    return Response.json({ campos: (data?.campos ?? []) as CampoDef[] });
  } catch (e) {
    return respuestaError(e);
  }
}

const cuerpoSchema = z.object({ campos: z.array(z.unknown()) });

export async function PUT(req: Request) {
  try {
    const yo = await exigirSesion();
    const cuerpo = cuerpoSchema.safeParse(await req.json());
    if (!cuerpo.success) throw new RespuestaError(400, "La plantilla debe ser una lista de campos.");

    const r = validarPlantilla(cuerpo.data.campos);
    if (!r.ok) {
      return Response.json({ errores: r.errores }, { status: 400 });
    }

    // Renumerar claves repetidas y recalcular los calculados ya validados.
    const claves = asignarClaves(r.campos);
    const normalizados: CampoDef[] = r.campos.map((c, i) => {
      const clon = { ...c, clave: claves[i] };
      return clon;
    });
    const revalidado = validarPlantilla(normalizados);
    if (!revalidado.ok) {
      return Response.json({ errores: revalidado.errores }, { status: 400 });
    }

    const { error } = await db()
      .from("plantillas")
      .upsert(
        { perfil_id: yo.id, campos: revalidado.campos, actualizado_en: new Date().toISOString() },
        { onConflict: "perfil_id" },
      );
    if (error) throw new RespuestaError(500, "No se pudo guardar tu plantilla.");

    return Response.json({ campos: revalidado.campos, refs: refsFormula(revalidado.campos) });
  } catch (e) {
    return respuestaError(e);
  }
}
```

Nota: `asignarClaves` recalcula desde la etiqueta, así que un campo que el usuario renombró cambia
de clave y sus valores antiguos dejan de mostrarse. Es intencionado: la clave es la etiqueta
normalizada, y renombrar es explícito. El constructor advierte de ello antes de guardar si detecta
claves distintas para el mismo `id`.

- [ ] **Step 2: Crear el constructor**

Create `src/components/ConstructorPlantilla.tsx`:

```tsx
"use client";

import { useState } from "react";
import { TIPOS, type CampoDef, type TipoCampo } from "@/lib/templates";

const ETIQUETAS_TIPO: Record<TipoCampo, string> = {
  texto_corto: "Texto corto",
  parrafo: "Párrafo",
  numero: "Número",
  fecha: "Fecha",
  hora: "Hora",
  seleccion: "Selección",
  si_no: "Sí / No",
  escala: "Escala 1–5",
  imagen: "Imagen",
  calculado: "Calculado",
};

const nuevoId = () => crypto.randomUUID();

export default function ConstructorPlantilla({ inicial }: { inicial: CampoDef[] }) {
  const [campos, setCampos] = useState<CampoDef[]>(inicial);
  const [errores, setErrores] = useState<{ indice: number; mensaje: string }[]>([]);
  const [guardado, setGuardado] = useState(false);

  const cambiar = (i: number, parche: Partial<CampoDef>) =>
    setCampos((cs) => cs.map((c, j) => (j === i ? { ...c, ...parche } : c)));

  const mover = (i: number, d: number) =>
    setCampos((cs) => {
      const j = i + d;
      if (j < 0 || j >= cs.length) return cs;
      const copia = [...cs];
      [copia[i], copia[j]] = [copia[j], copia[i]];
      return copia;
    });

  const anadir = () =>
    setCampos((cs) => [
      ...cs,
      { id: nuevoId(), clave: "", tipo: "texto_corto", etiqueta: "", requerido: false },
    ]);

  async function guardar() {
    setErrores([]);
    setGuardado(false);
    const r = await fetch("/api/plantilla", {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ campos }),
    });
    const d = await r.json().catch(() => ({}));
    if (!r.ok) {
      setErrores(d.errores ?? [{ indice: -1, mensaje: d.error ?? "No se pudo guardar." }]);
      return;
    }
    setCampos(d.campos);
    setGuardado(true);
  }

  const errorEn = (i: number) => errores.find((e) => e.indice === i)?.mensaje;

  return (
    <div className="space-y-4">
      {errores.some((e) => e.indice === -1) ? (
        <p className="text-sm text-red-400">{errores.find((e) => e.indice === -1)!.mensaje}</p>
      ) : null}

      <ol className="space-y-3">
        {campos.map((c, i) => (
          <li key={c.id} className="rounded-lg border border-neutral-800 bg-neutral-900 p-3">
            <div className="flex flex-wrap items-center gap-2">
              <input
                className="min-w-0 flex-1 rounded border border-neutral-700 bg-neutral-950 px-2 py-1.5"
                placeholder="Etiqueta del campo"
                value={c.etiqueta}
                onChange={(e) => cambiar(i, { etiqueta: e.target.value })}
              />
              <select
                className="rounded border border-neutral-700 bg-neutral-950 px-2 py-1.5"
                value={c.tipo}
                onChange={(e) => cambiar(i, { tipo: e.target.value as TipoCampo })}
              >
                {TIPOS.map((t) => (
                  <option key={t} value={t}>{ETIQUETAS_TIPO[t]}</option>
                ))}
              </select>
              <button type="button" onClick={() => mover(i, -1)} className="px-1 text-neutral-500">↑</button>
              <button type="button" onClick={() => mover(i, 1)} className="px-1 text-neutral-500">↓</button>
              <button
                type="button"
                onClick={() => setCampos((cs) => cs.filter((_, j) => j !== i))}
                className="px-1 text-red-400"
              >
                Quitar
              </button>
            </div>

            {c.tipo === "seleccion" ? (
              <input
                className="mt-2 w-full rounded border border-neutral-700 bg-neutral-950 px-2 py-1.5 text-sm"
                placeholder="Opciones separadas por comas"
                value={(c.opciones ?? []).join(", ")}
                onChange={(e) =>
                  cambiar(i, { opciones: e.target.value.split(",").map((s) => s.trim()).filter(Boolean) })
                }
              />
            ) : null}

            {c.tipo === "calculado" ? (
              <div className="mt-2 space-y-1">
                <input
                  className="w-full rounded border border-neutral-700 bg-neutral-950 px-2 py-1.5 font-mono text-sm"
                  placeholder="riesgo_usd * rr"
                  value={c.formula ?? ""}
                  onChange={(e) => cambiar(i, { formula: e.target.value })}
                />
                <p className="text-xs text-neutral-500">
                  Solo números, paréntesis, + − × ÷, si(cond, a, b) y max(a, b). Los campos propios se
                  nombran por su etiqueta en minúsculas con guiones bajos.
                </p>
              </div>
            ) : null}

            <label className="mt-2 flex items-center gap-2 text-xs text-neutral-400">
              <input
                type="checkbox"
                checked={c.requerido}
                onChange={(e) => cambiar(i, { requerido: e.target.checked })}
              />
              Obligatorio
            </label>

            {errorEn(i) ? <p className="mt-1 text-sm text-red-400">{errorEn(i)}</p> : null}
          </li>
        ))}
      </ol>

      <div className="flex flex-wrap gap-2">
        <button onClick={anadir} type="button" className="rounded border border-neutral-700 px-3 py-2 text-sm">
          Añadir campo
        </button>
        <button onClick={guardar} className="rounded bg-neutral-100 px-4 py-2 text-sm font-medium text-neutral-900">
          Guardar plantilla
        </button>
        {guardado ? <span className="self-center text-sm text-green-400">Guardada</span> : null}
      </div>
    </div>
  );
}
```

Create `src/app/plantilla/page.tsx`:

```tsx
import { redirect } from "next/navigation";
import { exigirSesion, RespuestaError } from "@/lib/auth";
import { db } from "@/lib/db";
import type { CampoDef } from "@/lib/templates";
import ConstructorPlantilla from "@/components/ConstructorPlantilla";

export const dynamic = "force-dynamic";

export default async function Plantilla() {
  let perfil;
  try {
    perfil = await exigirSesion();
  } catch (e) {
    if (e instanceof RespuestaError) redirect("/entrar");
    throw e;
  }
  const { data } = await db()
    .from("plantillas")
    .select("campos")
    .eq("perfil_id", perfil.id)
    .maybeSingle();

  return (
    <div className="space-y-5">
      <div>
        <h1 className="text-xl font-semibold">Mi plantilla</h1>
        <p className="text-sm text-neutral-400">
          Los campos que añadas aquí aparecen en cada entrada nueva. Los cuatro fijos
          (fecha, resultado, riesgo y RR) están siempre y no hace falta añadirlos.
        </p>
      </div>
      <ConstructorPlantilla inicial={(data?.campos ?? []) as CampoDef[]} />
    </div>
  );
}
```

- [ ] **Step 3: Comprobar a mano**

Run: `npm run dev`
Entrar, ir a `/plantilla`, añadir un campo de texto y uno calculado con `riesgo_usd * rr`.
Expected: al guardar, la respuesta devuelve `clave` rellenada. Añadir un calculado con
`no_existe * 2`: aparece el error en ese campo y no se guarda nada.

- [ ] **Step 4: Commit**

```bash
git add src/app/api/plantilla src/app/plantilla src/components/ConstructorPlantilla.tsx
git commit -m "Añadir el constructor de plantillas con validación en el servidor"
```

---

### Task 12: Entradas — API y formulario con los campos fijos

**Files:**
- Create: `src/app/api/entradas/route.ts`, `src/app/api/entradas/[id]/route.ts`, `src/app/diario/page.tsx`, `src/app/entradas/nueva/page.tsx`, `src/app/entradas/[id]/page.tsx`, `src/components/FormularioEntrada.tsx`

**Interfaces:**
- Consumes: `exigirSesion`, `validarPlantilla`, `valoresVisibles`, `evaluarFormula`, `refsFormula`, `esFechaISO`, `db()`.
- Produces:
  - `GET /api/entradas` → `{ entradas: EntradaResumen[] }` del perfil en sesión, más recientes primero.
  - `POST /api/entradas` → `{ entrada }` (201).
  - `GET /api/entradas/[id]` → `{ entrada, imagenes }` si es del perfil; `{ entrada }` si está compartida; **404 igual** en otro caso.
  - `PATCH /api/entradas/[id]` → `{ entrada }`; solo el autor.
  - `DELETE /api/entradas/[id]` → `{ ok: true }`; solo el autor.
  - `interface EntradaFila { id; perfil_id; fecha; resultado; riesgo_usd; riesgo_pct; rr; datos; compartida; creado_en }`

- [ ] **Step 1: Escribir el test del esquema**

Create `tests/entradas.test.ts`:

```ts
import { describe, expect, it } from "vitest";
import { esquemaEntrada } from "@/lib/entradas";

const valida = (extra: Record<string, unknown> = {}) =>
  esquemaEntrada.safeParse({
    fecha: "2026-11-26",
    resultado: "win",
    riesgo_usd: 100,
    rr: 1.5,
    ...extra,
  });

describe("esquemaEntrada", () => {
  it("acepta lo mínimo", () => {
    expect(valida().success).toBe(true);
  });

  it("normaliza números que llegan como texto", () => {
    const r = valida({ riesgo_usd: "100.50", rr: "2" });
    expect(r.success && r.data.riesgo_usd).toBe(100.5);
  });

  it("rechaza riesgo cero o negativo", () => {
    expect(valida({ riesgo_usd: 0 }).success).toBe(false);
    expect(valida({ riesgo_usd: -5 }).success).toBe(false);
  });

  it("rechaza RR cero", () => {
    expect(valida({ rr: 0 }).success).toBe(false);
  });

  it("acepta solo los porcentajes permitidos", () => {
    expect(valida({ riesgo_pct: 2 }).success).toBe(true);
    expect(valida({ riesgo_pct: 3 }).success).toBe(false);
    expect(valida({ riesgo_pct: null }).success).toBe(true);
  });

  it("rechaza resultados desconocidos", () => {
    expect(valida({ resultado: "empate" }).success).toBe(false);
  });

  it("rechaza fechas imposibles", () => {
    expect(valida({ fecha: "2026-02-30" }).success).toBe(false);
    expect(valida({ fecha: "26/11/2026" }).success).toBe(false);
  });

  it("no rellena datos ni compartida cuando no vienen (PATCH parcial)", () => {
    const r = valida();
    expect(r.success && r.data.datos).toBeUndefined();
    expect(r.success && r.data.compartida).toBeUndefined();
  });
});
```

- [ ] **Step 2: Ejecutar para verlo fallar**

Run: `npm test -- tests/entradas.test.ts`
Expected: FAIL «Failed to resolve import "@/lib/entradas"».

- [ ] **Step 3: Crear el esquema compartido de entrada**

Create `src/lib/entradas.ts`:

```ts
import { z } from "zod";
import { esFechaISO } from "@/lib/fechas";

// Sin valores por defecto: un PATCH parcial con `.partial()` no debe rellenar
// `datos` con `{}` y borrar los campos variables que no venían en la petición.
export const esquemaEntrada = z.object({
  fecha: z.string().refine(esFechaISO, "La fecha no es válida."),
  resultado: z.enum(["win", "loss", "be"]),
  riesgo_usd: z.coerce.number().positive("El riesgo debe ser mayor que cero.").max(1_000_000),
  riesgo_pct: z.coerce.number().int().refine((v) => [1, 2, 4].includes(v), "Solo 1, 2 o 4.").nullable().optional(),
  rr: z.coerce.number().positive("El RR debe ser mayor que cero.").max(100),
  datos: z.record(z.string(), z.unknown()).optional(),
  compartida: z.boolean().optional(),
});

export interface EntradaFila {
  id: string;
  perfil_id: string;
  fecha: string;
  resultado: "win" | "loss" | "be";
  riesgo_usd: number;
  riesgo_pct: number | null;
  rr: number;
  datos: Record<string, unknown>;
  compartida: boolean;
  creado_en: string;
}
```

- [ ] **Step 4: Ejecutar y comprobar**

Run: `npm test -- tests/entradas.test.ts`
Expected: PASS, ocho casos.

- [ ] **Step 5: Crear la API de entradas**

Create `src/app/api/entradas/route.ts`:

```ts
import { db } from "@/lib/db";
import { exigirSesion, RespuestaError, respuestaError } from "@/lib/auth";
import { esquemaEntrada, type EntradaFila } from "@/lib/entradas";
import { validarPlantilla, valoresVisibles, type CampoDef } from "@/lib/templates";

async function plantillaDe(perfilId: string): Promise<CampoDef[]> {
  const { data } = await db().from("plantillas").select("campos").eq("perfil_id", perfilId).maybeSingle();
  const r = validarPlantilla(data?.campos ?? []);
  return r.ok ? r.campos : [];
}

export async function GET() {
  try {
    const yo = await exigirSesion();
    const { data, error } = await db()
      .from("entradas")
      .select("id, perfil_id, fecha, resultado, riesgo_usd, riesgo_pct, rr, datos, compartida, creado_en")
      .eq("perfil_id", yo.id)
      .order("fecha", { ascending: false })
      .order("creado_en", { ascending: false });
    if (error) throw new RespuestaError(500, "No se pudieron leer tus entradas.");
    return Response.json({ entradas: (data ?? []) as EntradaFila[] });
  } catch (e) {
    return respuestaError(e);
  }
}

export async function POST(req: Request) {
  try {
    const yo = await exigirSesion();
    const cuerpo = esquemaEntrada.safeParse(await req.json());
    if (!cuerpo.success) {
      throw new RespuestaError(400, cuerpo.error.issues[0]?.message ?? "Datos inválidos.");
    }
    const campos = await plantillaDe(yo.id);
    const datos = valoresVisibles(campos, cuerpo.data.datos ?? {});

    // Campos obligatorios de la plantilla: se exige que tengan valor.
    const faltan = campos
      .filter((c) => c.requerido)
      .filter((c) => {
        const v = datos[c.clave];
        return v === undefined || v === null || v === "" || (Array.isArray(v) && v.length === 0);
      })
      .map((c) => c.etiqueta);
    if (faltan.length > 0) {
      throw new RespuestaError(400, `Faltan campos obligatorios: ${faltan.join(", ")}.`);
    }

    // Los calculados no se guardan: son derivados y se evalúan al pintar el formulario,
    // así un cambio de fórmula recalcula las entradas antiguas.
    const { data, error } = await db()
      .from("entradas")
      .insert({
        perfil_id: yo.id,
        fecha: cuerpo.data.fecha,
        resultado: cuerpo.data.resultado,
        riesgo_usd: cuerpo.data.riesgo_usd,
        riesgo_pct: cuerpo.data.riesgo_pct ?? null,
        rr: cuerpo.data.rr,
        datos,
        compartida: cuerpo.data.compartida ?? false,
      })
      .select("id, perfil_id, fecha, resultado, riesgo_usd, riesgo_pct, rr, datos, compartida, creado_en")
      .single();
    if (error || !data) throw new RespuestaError(500, "No se pudo guardar la entrada.");
    return Response.json({ entrada: data }, { status: 201 });
  } catch (e) {
    return respuestaError(e);
  }
}
```

Create `src/app/api/entradas/[id]/route.ts`:

```ts
import { db } from "@/lib/db";
import { exigirSesion, sesionActual, RespuestaError, respuestaError } from "@/lib/auth";
import { esquemaEntrada } from "@/lib/entradas";
import { validarPlantilla, valoresVisibles } from "@/lib/templates";

const NO_ENCONTRADA = "No encontramos esa entrada.";

async function cargar(id: string) {
  const { data } = await db()
    .from("entradas")
    .select("id, perfil_id, fecha, resultado, riesgo_usd, riesgo_pct, rr, datos, compartida, creado_en")
    .eq("id", id)
    .maybeSingle();
  return data;
}

export async function GET(_: Request, { params }: { params: Promise<{ id: string }> }) {
  try {
    const { id } = await params;
    const entrada = await cargar(id);
    if (!entrada) throw new RespuestaError(404, NO_ENCONTRADA);

    const yo = await sesionActual();
    const esAutor = yo?.id === entrada.perfil_id;

    // Mismo mensaje para «no existe», «es privada» y «está anulada».
    if (!esAutor && !entrada.compartida) throw new RespuestaError(404, NO_ENCONTRADA);

    const { data: imagenes } = await db()
      .from("imagenes")
      .select("id, campo_id, orden, ancho, alto")
      .eq("entrada_id", id)
      .order("orden");

    return Response.json({ entrada, imagenes: imagenes ?? [] });
  } catch (e) {
    return respuestaError(e);
  }
}

export async function PATCH(req: Request, { params }: { params: Promise<{ id: string }> }) {
  try {
    const yo = await exigirSesion();
    const { id } = await params;
    const entrada = await cargar(id);
    if (!entrada || entrada.perfil_id !== yo.id) throw new RespuestaError(404, NO_ENCONTRADA);

    const cuerpo = esquemaEntrada.partial().safeParse(await req.json());
    if (!cuerpo.success) {
      throw new RespuestaError(400, cuerpo.error.issues[0]?.message ?? "Datos inválidos.");
    }

    const parche: Record<string, unknown> = { actualizado_en: new Date().toISOString() };
    for (const k of ["fecha", "resultado", "riesgo_usd", "riesgo_pct", "rr", "compartida"] as const) {
      if (cuerpo.data[k] !== undefined) parche[k] = cuerpo.data[k];
    }
    if (cuerpo.data.datos) {
      const { data } = await db().from("plantillas").select("campos").eq("perfil_id", yo.id).maybeSingle();
      const r = validarPlantilla(data?.campos ?? []);
      parche.datos = valoresVisibles(r.ok ? r.campos : [], cuerpo.data.datos);
    }

    const { data, error } = await db()
      .from("entradas")
      .update(parche)
      .eq("id", id)
      .select("id, perfil_id, fecha, resultado, riesgo_usd, riesgo_pct, rr, datos, compartida, creado_en")
      .single();
    if (error || !data) throw new RespuestaError(500, "No se pudo actualizar la entrada.");
    return Response.json({ entrada: data });
  } catch (e) {
    return respuestaError(e);
  }
}

export async function DELETE(_: Request, { params }: { params: Promise<{ id: string }> }) {
  try {
    const yo = await exigirSesion();
    const { id } = await params;
    const entrada = await cargar(id);
    if (!entrada || entrada.perfil_id !== yo.id) throw new RespuestaError(404, NO_ENCONTRADA);

    // Borrar los archivos del almacén antes que la fila, para no dejar huérfanos.
    const { data: imagenes } = await db().from("imagenes").select("ruta").eq("entrada_id", id);
    if (imagenes && imagenes.length > 0) {
      await db().storage.from("capturas").remove(imagenes.map((i) => i.ruta));
    }

    const { error } = await db().from("entradas").delete().eq("id", id);
    if (error) throw new RespuestaError(500, "No se pudo borrar la entrada.");
    return Response.json({ ok: true });
  } catch (e) {
    return respuestaError(e);
  }
}
```

- [ ] **Step 6: Crear el formulario**

Create `src/components/FormularioEntrada.tsx`:

```tsx
"use client";

import { useRouter } from "next/navigation";
import { useMemo, useState } from "react";
import { evaluarFormula, FormulaError } from "@/lib/formula";
import { refsFormula, type CampoDef } from "@/lib/templates";
import { fechaLocal } from "@/lib/fechas";
import CampoDinamico from "@/components/CampoDinamico";

export interface EntradaInicial {
  id?: string;
  fecha?: string;
  resultado?: "win" | "loss" | "be";
  riesgo_usd?: number;
  riesgo_pct?: number | null;
  rr?: number;
  datos?: Record<string, unknown>;
  compartida?: boolean;
}

const RESULTADOS = [
  { v: "win", t: "Win", c: "bg-green-600" },
  { v: "loss", t: "Loss", c: "bg-red-600" },
  { v: "be", t: "Break-even", c: "bg-neutral-600" },
] as const;

export default function FormularioEntrada({
  campos,
  inicial = {},
}: {
  campos: CampoDef[];
  inicial?: EntradaInicial;
}) {
  const router = useRouter();
  const editando = Boolean(inicial.id);
  const [fecha, setFecha] = useState(inicial.fecha ?? fechaLocal());
  const [resultado, setResultado] = useState<"win" | "loss" | "be">(inicial.resultado ?? "win");
  const [riesgoUsd, setRiesgoUsd] = useState(String(inicial.riesgo_usd ?? ""));
  const [riesgoPct, setRiesgoPct] = useState<number | null>(inicial.riesgo_pct ?? null);
  const [rr, setRr] = useState(String(inicial.rr ?? ""));
  const [datos, setDatos] = useState<Record<string, unknown>>(inicial.datos ?? {});
  const [compartida, setCompartida] = useState(Boolean(inicial.compartida));
  const [error, setError] = useState("");
  const [cargando, setCargando] = useState(false);

  const refs = useMemo(() => refsFormula(campos), [campos]);

  const scope = useMemo(
    () => ({
      ...Object.fromEntries(
        campos
          .filter((c) => c.tipo === "numero" || c.tipo === "escala")
          .map((c) => [c.clave, typeof datos[c.clave] === "number" ? (datos[c.clave] as number) : null]),
      ),
      riesgo_usd: riesgoUsd ? Number(riesgoUsd) : null,
      riesgo_pct: riesgoPct ?? null,
      rr: rr ? Number(rr) : null,
    }),
    [campos, datos, riesgoUsd, riesgoPct, rr],
  );

  function calculado(clave: string, formula: string): string {
    try {
      const v = evaluarFormula(formula, scope, refs);
      return v === null ? "—" : String(Math.round(v * 100) / 100);
    } catch (e) {
      if (e instanceof FormulaError) return "—";
      return "—";
    }
  }

  async function guardar(e?: React.FormEvent) {
    e?.preventDefault();
    setError("");
    setCargando(true);
    const cuerpo = {
      fecha,
      resultado,
      riesgo_usd: riesgoUsd,
      riesgo_pct: riesgoPct,
      rr,
      datos,
      compartida,
    };
    const r = await fetch(editando ? `/api/entradas/${inicial.id}` : "/api/entradas", {
      method: editando ? "PATCH" : "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(cuerpo),
    });
    const d = await r.json().catch(() => ({}));
    setCargando(false);
    if (!r.ok) {
      setError(d.error ?? "No se pudo guardar.");
      return;
    }
    router.push(`/entradas/${d.entrada.id}`);
    router.refresh();
  }

  const campoCls = "w-full rounded-lg border border-neutral-700 bg-neutral-900 px-3 py-2";

  return (
    <form onSubmit={guardar} className="space-y-5">
      <div className="grid gap-4 sm:grid-cols-2">
        <label className="block text-sm">
          Fecha
          <input type="date" className={campoCls} value={fecha} onChange={(e) => setFecha(e.target.value)} />
        </label>
        <div className="text-sm">
          Resultado
          <div className="mt-2 flex gap-2">
            {RESULTADOS.map((r) => (
              <button key={r.v} type="button" onClick={() => setResultado(r.v)}
                className={`flex-1 rounded-lg py-2 text-sm font-medium ${resultado === r.v ? `${r.c} text-white` : "border border-neutral-700 text-neutral-300"}`}>
                {r.t}
              </button>
            ))}
          </div>
        </div>
        <label className="block text-sm">
          Riesgo ($)
          <input inputMode="decimal" className={campoCls} value={riesgoUsd}
            onChange={(e) => setRiesgoUsd(e.target.value)} placeholder="100" />
        </label>
        <label className="block text-sm">
          RR
          <input inputMode="decimal" className={campoCls} value={rr}
            onChange={(e) => setRr(e.target.value)} placeholder="1.5" />
        </label>
        <div className="text-sm">
          Riesgo % (opcional)
          <div className="mt-2 flex gap-2">
            {[1, 2, 4].map((p) => (
              <button key={p} type="button" onClick={() => setRiesgoPct(riesgoPct === p ? null : p)}
                className={`flex-1 rounded-lg border py-2 text-sm ${riesgoPct === p ? "border-neutral-100 bg-neutral-100 text-neutral-900" : "border-neutral-700 text-neutral-300"}`}>
                {p} %
              </button>
            ))}
          </div>
        </div>
      </div>

      {campos.length > 0 ? (
        <div className="space-y-4 border-t border-neutral-800 pt-4">
          {campos.map((c) => (
            <CampoDinamico
              key={c.id}
              campo={c}
              valor={c.tipo === "calculado" ? calculado(c.clave, c.formula ?? "") : datos[c.clave]}
              onChange={(v) => setDatos((d) => ({ ...d, [c.clave]: v }))}
            />
          ))}
        </div>
      ) : null}

      <label className="flex items-center gap-2 text-sm text-neutral-300">
        <input type="checkbox" checked={compartida} onChange={(e) => setCompartida(e.target.checked)} />
        Compartir esta entrada con el grupo
      </label>

      {error ? <p className="text-sm text-red-400">{error}</p> : null}

      <button disabled={cargando}
        className="w-full rounded-lg bg-neutral-100 py-3 font-medium text-neutral-900 disabled:opacity-40">
        {editando ? "Guardar cambios" : "Guardar entrada"}
      </button>
    </form>
  );
}
```

- [ ] **Step 7: Crear el campo dinámico**

Create `src/components/CampoDinamico.tsx`:

```tsx
"use client";

import type { CampoDef } from "@/lib/templates";

export default function CampoDinamico({
  campo,
  valor,
  onChange,
}: {
  campo: CampoDef;
  valor: unknown;
  onChange: (v: unknown) => void;
}) {
  const cls = "w-full rounded-lg border border-neutral-700 bg-neutral-900 px-3 py-2";
  const etiqueta = (
    <span className="mb-1 block text-sm text-neutral-300">
      {campo.etiqueta}
      {campo.requerido ? <span className="text-red-400"> *</span> : null}
    </span>
  );
  const ayuda = campo.ayuda ? <span className="mt-1 block text-xs text-neutral-500">{campo.ayuda}</span> : null;

  switch (campo.tipo) {
    case "parrafo":
      return (
        <label className="block">
          {etiqueta}
          <textarea rows={4} className={cls} value={String(valor ?? "")}
            onChange={(e) => onChange(e.target.value)} />
          {ayuda}
        </label>
      );
    case "numero":
      return (
        <label className="block">
          {etiqueta}
          <input inputMode="decimal" className={cls} value={String(valor ?? "")}
            onChange={(e) => onChange(e.target.value === "" ? null : Number(e.target.value))} />
          {ayuda}
        </label>
      );
    case "fecha":
      return (
        <label className="block">
          {etiqueta}
          <input type="date" className={cls} value={String(valor ?? "")}
            onChange={(e) => onChange(e.target.value)} />
          {ayuda}
        </label>
      );
    case "hora":
      return (
        <label className="block">
          {etiqueta}
          <input type="time" className={cls} value={String(valor ?? "")}
            onChange={(e) => onChange(e.target.value)} />
          {ayuda}
        </label>
      );
    case "seleccion":
      return (
        <label className="block">
          {etiqueta}
          <select className={cls} value={String(valor ?? "")} onChange={(e) => onChange(e.target.value)}>
            <option value="">Elige…</option>
            {(campo.opciones ?? []).map((o) => (
              <option key={o} value={o}>{o}</option>
            ))}
          </select>
          {ayuda}
        </label>
      );
    case "si_no":
      return (
        <label className="flex items-center gap-2 text-sm text-neutral-300">
          <input type="checkbox" checked={Boolean(valor)} onChange={(e) => onChange(e.target.checked)} />
          {campo.etiqueta}
        </label>
      );
    case "escala": {
      const min = campo.min ?? 1;
      const max = campo.max ?? 5;
      return (
        <div>
          {etiqueta}
          <div className="flex gap-2">
            {Array.from({ length: max - min + 1 }, (_, i) => min + i).map((n) => (
              <button key={n} type="button" onClick={() => onChange(n)}
                className={`h-9 w-9 rounded-lg border text-sm ${valor === n ? "border-neutral-100 bg-neutral-100 text-neutral-900" : "border-neutral-700 text-neutral-300"}`}>
                {n}
              </button>
            ))}
          </div>
          {ayuda}
        </div>
      );
    }
    case "calculado":
      return (
        <div>
          {etiqueta}
          <output className="block rounded-lg border border-dashed border-neutral-700 px-3 py-2 font-mono text-neutral-200">
            {String(valor ?? "—")}
          </output>
          {ayuda}
        </div>
      );
    case "imagen":
      return (
        <div>
          {etiqueta}
          <p className="text-xs text-neutral-500">Las imágenes se añaden después de guardar la entrada.</p>
          {ayuda}
        </div>
      );
    default:
      return (
        <label className="block">
          {etiqueta}
          <input className={cls} value={String(valor ?? "")} onChange={(e) => onChange(e.target.value)} />
          {ayuda}
        </label>
      );
  }
}
```

- [ ] **Step 8: Crear las páginas de diario, nueva y detalle**

Create `src/app/diario/page.tsx`:

```tsx
import Link from "next/link";
import { redirect } from "next/navigation";
import { exigirSesion, RespuestaError } from "@/lib/auth";
import { db } from "@/lib/db";
import type { EntradaFila } from "@/lib/entradas";

export const dynamic = "force-dynamic";

const COLOR: Record<string, string> = { win: "text-green-400", loss: "text-red-400", be: "text-neutral-400" };
const TEXTO: Record<string, string> = { win: "Win", loss: "Loss", be: "BE" };

export default async function Diario() {
  let perfil;
  try {
    perfil = await exigirSesion();
  } catch (e) {
    if (e instanceof RespuestaError) redirect("/entrar");
    throw e;
  }

  const { data } = await db()
    .from("entradas")
    .select("id, perfil_id, fecha, resultado, riesgo_usd, riesgo_pct, rr, datos, compartida, creado_en")
    .eq("perfil_id", perfil.id)
    .order("fecha", { ascending: false })
    .order("creado_en", { ascending: false });
  const entradas = (data ?? []) as EntradaFila[];

  return (
    <div className="space-y-5">
      <div className="flex items-center justify-between">
        <h1 className="text-xl font-semibold">Mi diario</h1>
        <Link href="/entradas/nueva" className="rounded bg-neutral-100 px-3 py-2 text-sm font-medium text-neutral-900">
          Nueva entrada
        </Link>
      </div>

      {entradas.length === 0 ? (
        <p className="text-sm text-neutral-400">Todavía no hay entradas. Empieza por la primera.</p>
      ) : (
        <ul className="divide-y divide-neutral-800">
          {entradas.map((e) => (
            <li key={e.id}>
              <Link href={`/entradas/${e.id}`} className="flex items-center gap-3 py-3 hover:bg-neutral-900">
                <span className="w-24 text-sm text-neutral-400">{e.fecha}</span>
                <span className={`w-12 text-sm font-medium ${COLOR[e.resultado]}`}>{TEXTO[e.resultado]}</span>
                <span className="text-sm text-neutral-300">${e.riesgo_usd}</span>
                <span className="text-sm text-neutral-500">RR {e.rr}</span>
                {e.compartida ? <span className="ml-auto text-xs text-neutral-500">compartida</span> : null}
              </Link>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
```

Create `src/app/entradas/nueva/page.tsx`:

```tsx
import { redirect } from "next/navigation";
import { exigirSesion, RespuestaError } from "@/lib/auth";
import { db } from "@/lib/db";
import { validarPlantilla, type CampoDef } from "@/lib/templates";
import FormularioEntrada from "@/components/FormularioEntrada";

export const dynamic = "force-dynamic";

export default async function NuevaEntrada() {
  let perfil;
  try {
    perfil = await exigirSesion();
  } catch (e) {
    if (e instanceof RespuestaError) redirect("/entrar");
    throw e;
  }
  const { data } = await db().from("plantillas").select("campos").eq("perfil_id", perfil.id).maybeSingle();
  const r = validarPlantilla(data?.campos ?? []);
  const campos = r.ok ? r.campos : ([] as CampoDef[]);

  return (
    <div className="space-y-5">
      <h1 className="text-xl font-semibold">Nueva entrada</h1>
      <FormularioEntrada campos={campos} />
    </div>
  );
}
```

Create `src/app/entradas/[id]/page.tsx`:

```tsx
import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { sesionActual } from "@/lib/auth";
import { db } from "@/lib/db";
import { validarPlantilla, valoresVisibles, type CampoDef } from "@/lib/templates";
import type { EntradaFila } from "@/lib/entradas";
import CampoDinamico from "@/components/CampoDinamico";
import FormularioEntrada from "@/components/FormularioEntrada";

export const dynamic = "force-dynamic";

export default async function VerEntrada({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const { data } = await db()
    .from("entradas")
    .select("id, perfil_id, fecha, resultado, riesgo_usd, riesgo_pct, rr, datos, compartida, creado_en")
    .eq("id", id)
    .maybeSingle();
  const entrada = data as EntradaFila | null;
  if (!entrada) notFound();

  const yo = await sesionActual();
  const esAutor = yo?.id === entrada.perfil_id;
  if (!esAutor && !entrada.compartida) notFound();

  if (esAutor) {
    const { data: plantilla } = await db().from("plantillas").select("campos").eq("perfil_id", yo!.id).maybeSingle();
    const r = validarPlantilla(plantilla?.campos ?? []);
    const campos = r.ok ? r.campos : ([] as CampoDef[]);
    const visibles = valoresVisibles(campos, entrada.datos);

    return (
      <div className="space-y-5">
        <div className="flex items-center justify-between">
          <h1 className="text-xl font-semibold">Editar entrada</h1>
          <Link href="/diario" className="text-sm text-neutral-400">Volver</Link>
        </div>
        <FormularioEntrada
          campos={campos}
          inicial={{
            id: entrada.id,
            fecha: entrada.fecha,
            resultado: entrada.resultado,
            riesgo_usd: entrada.riesgo_usd,
            riesgo_pct: entrada.riesgo_pct,
            rr: entrada.rr,
            datos: visibles,
            compartida: entrada.compartida,
          }}
        />
      </div>
    );
  }

  // Vista de solo lectura para una entrada compartida por otro.
  return (
    <div className="space-y-5">
      <h1 className="text-lg font-semibold">Entrada compartida</h1>
      <dl className="grid grid-cols-2 gap-3 text-sm sm:grid-cols-4">
        <div><dt className="text-neutral-500">Fecha</dt><dd>{entrada.fecha}</dd></div>
        <div><dt className="text-neutral-500">Resultado</dt><dd>{entrada.resultado}</dd></div>
        <div><dt className="text-neutral-500">Riesgo</dt><dd>${entrada.riesgo_usd}</dd></div>
        <div><dt className="text-neutral-500">RR</dt><dd>{entrada.rr}</dd></div>
      </dl>
      <div className="space-y-3">
        {Object.entries(entrada.datos ?? {}).map(([k, v]) => (
          <div key={k} className="rounded-lg border border-neutral-800 bg-neutral-900 p-3 text-sm">
            <span className="text-neutral-500">{k}</span>
            <p className="text-neutral-200">{String(v)}</p>
          </div>
        ))}
      </div>
      <Link href="/grupo" className="text-sm text-neutral-400">Volver al grupo</Link>
    </div>
  );
}
```

- [ ] **Step 9: Comprobar el flujo completo**

Run: `npm run dev`
Crear una entrada con fecha de hoy, riesgo 100 y RR 1.5. Comprobar que aparece en `/diario` y que,
al abrirla, los datos se cargan para editar. Editar el RR a 2 y comprobar el cambio.

Probar la privacidad: con la entrada sin compartir, abrir `/api/entradas/<id>` desde una ventana
sin sesión → debe devolver 404 con `No encontramos esa entrada.`
Pedir un id inventado → exactamente la misma respuesta.

- [ ] **Step 10: Commit**

```bash
git add src/lib/entradas.ts src/app/api/entradas src/app/diario src/app/entradas src/components/FormularioEntrada.tsx src/components/CampoDinamico.tsx tests/entradas.test.ts
git commit -m "Añadir las entradas: API, diario, formulario y detalle"
```

---

### Task 13: Imágenes

**Files:**
- Create: `src/lib/imagenes.ts`, `src/app/api/entradas/[id]/imagenes/route.ts`, `src/app/api/imagenes/[id]/route.ts`, `src/app/api/imagenes/[id]/url/route.ts`, `src/components/ZonaCapturas.tsx`

**Interfaces:**
- Consumes: `exigirSesion`, `sesionActual`, `db()`, `sharp`.
- Produces:
  - `MAX_IMAGENES = 8`, `MAX_BYTES = 10 * 1024 * 1024`
  - `procesarImagen(buffer: Buffer): Promise<{ webp: Buffer; ancho: number; alto: number }>` — lanza `ErrorImagen`.
  - `POST /api/entradas/[id]/imagenes` multipart con `archivo` y `campoId` opcional → `{ imagen }`.
  - `GET /api/imagenes/[id]/url` → 302 a URL firmada de 60 s.
  - `DELETE /api/imagenes/[id]` → `{ ok: true }`; solo el autor.

- [ ] **Step 1: Implementar la validación de imágenes**

Create `src/lib/imagenes.ts`:

```ts
import sharp from "sharp";

export const MAX_IMAGENES = 8;
export const MAX_BYTES = 10 * 1024 * 1024;
export const FORMATOS = ["jpeg", "png", "webp", "heif"];

export class ErrorImagen extends Error {
  constructor(mensaje: string) {
    super(mensaje);
    this.name = "ErrorImagen";
  }
}

export async function procesarImagen(
  buffer: Buffer,
): Promise<{ webp: Buffer; ancho: number; alto: number }> {
  if (buffer.length === 0) throw new ErrorImagen("El archivo está vacío.");
  if (buffer.length > MAX_BYTES) throw new ErrorImagen("La imagen pasa de 10 MB.");

  let meta;
  try {
    meta = await sharp(buffer).metadata();
  } catch {
    throw new ErrorImagen("El archivo no es una imagen válida.");
  }

  if (!meta.format || !FORMATOS.includes(meta.format)) {
    throw new ErrorImagen("Formato no admitido. Usa jpg, png, webp o heic.");
  }
  if (!meta.width || !meta.height) throw new ErrorImagen("La imagen no tiene tamaño legible.");

  // rotate() aplica la orientación EXIF y, al recodificar, se descartan los metadatos.
  const webp = await sharp(buffer)
    .rotate()
    .resize({ width: 2000, withoutEnlargement: true })
    .webp({ quality: 82 })
    .toBuffer();

  const final = await sharp(webp).metadata();
  return { webp, ancho: final.width ?? meta.width, alto: final.height ?? meta.height };
}
```

- [ ] **Step 2: Escribir el test**

Create `tests/imagenes.test.ts`:

```ts
import { describe, expect, it } from "vitest";
import sharp from "sharp";
import { ErrorImagen, MAX_BYTES, procesarImagen } from "@/lib/imagenes";

async function pngDePrueba(w = 40, h = 30): Promise<Buffer> {
  return sharp({ create: { width: w, height: h, channels: 3, background: { r: 200, g: 40, b: 10 } } })
    .png()
    .toBuffer();
}

describe("procesarImagen", () => {
  it("acepta un png y lo devuelve en webp con su tamaño", async () => {
    const r = await procesarImagen(await pngDePrueba(40, 30));
    const meta = await sharp(r.webp).metadata();
    expect(meta.format).toBe("webp");
    expect(r.ancho).toBe(40);
    expect(r.alto).toBe(30);
  });

  it("rechaza un archivo que no es imagen aunque se llame .jpg", async () => {
    const falso = Buffer.from("no soy una imagen, soy texto plano");
    await expect(procesarImagen(falso)).rejects.toBeInstanceOf(ErrorImagen);
  });

  it("rechaza archivos vacíos", async () => {
    await expect(procesarImagen(Buffer.alloc(0))).rejects.toThrow(/vacío/);
  });

  it("rechaza archivos que pasan de 10 MB antes de decodificar", async () => {
    const grande = Buffer.alloc(MAX_BYTES + 1, 0);
    await expect(procesarImagen(grande)).rejects.toThrow(/10 MB/);
  });

  it("acepta jpeg y webp", async () => {
    const jpeg = await sharp({ create: { width: 20, height: 20, channels: 3, background: "#333" } })
      .jpeg()
      .toBuffer();
    expect((await procesarImagen(jpeg)).ancho).toBe(20);
  });
});
```

- [ ] **Step 3: Ejecutar**

Run: `npm test -- tests/imagenes.test.ts`
Expected: FAIL «Failed to resolve import "@/lib/imagenes"» antes de crearlo, PASS después.

- [ ] **Step 4: Crear la API de subida**

Create `src/app/api/entradas/[id]/imagenes/route.ts`:

```ts
import { randomUUID } from "node:crypto";
import { db } from "@/lib/db";
import { exigirSesion, RespuestaError, respuestaError } from "@/lib/auth";
import { ErrorImagen, MAX_BYTES, MAX_IMAGENES, procesarImagen } from "@/lib/imagenes";

export async function POST(req: Request, { params }: { params: Promise<{ id: string }> }) {
  try {
    const yo = await exigirSesion();
    const { id } = await params;

    const { data: entrada } = await db()
      .from("entradas")
      .select("id, perfil_id")
      .eq("id", id)
      .maybeSingle();
    if (!entrada || entrada.perfil_id !== yo.id) throw new RespuestaError(404, "No encontramos esa entrada.");

    const { count } = await db()
      .from("imagenes")
      .select("*", { count: "exact", head: true })
      .eq("entrada_id", id);
    if ((count ?? 0) >= MAX_IMAGENES) {
      throw new RespuestaError(400, `Máximo ${MAX_IMAGENES} imágenes por entrada.`);
    }

    const form = await req.formData();
    const archivo = form.get("archivo");
    const campoId = form.get("campoId");
    if (!(archivo instanceof File)) throw new RespuestaError(400, "No llegó ningún archivo.");
    if (archivo.size > MAX_BYTES) throw new RespuestaError(400, "La imagen pasa de 10 MB.");

    const buffer = Buffer.from(await archivo.arrayBuffer());
    let salida;
    try {
      salida = await procesarImagen(buffer);
    } catch (e) {
      if (e instanceof ErrorImagen) throw new RespuestaError(400, e.message);
      throw e;
    }

    const ruta = `entradas/${id}/${randomUUID()}.webp`;
    const subida = await db()
      .storage.from("capturas")
      .upload(ruta, salida.webp, { contentType: "image/webp", upsert: false });
    if (subida.error) throw new RespuestaError(500, "No se pudo guardar la imagen.");

    const { data, error } = await db()
      .from("imagenes")
      .insert({
        entrada_id: id,
        campo_id: typeof campoId === "string" && campoId ? campoId : null,
        ruta,
        orden: count ?? 0,
        ancho: salida.ancho,
        alto: salida.alto,
      })
      .select("id, campo_id, orden, ancho, alto")
      .single();

    if (error || !data) {
      // Si falla la fila, no dejamos el archivo huérfano en el almacén.
      await db().storage.from("capturas").remove([ruta]);
      throw new RespuestaError(500, "No se pudo registrar la imagen.");
    }

    return Response.json({ imagen: data }, { status: 201 });
  } catch (e) {
    return respuestaError(e);
  }
}
```

Create `src/app/api/imagenes/[id]/url/route.ts`:

```ts
import { db } from "@/lib/db";
import { RespuestaError, respuestaError, sesionActual } from "@/lib/auth";

export async function GET(_: Request, { params }: { params: Promise<{ id: string }> }) {
  try {
    const { id } = await params;
    const { data: imagen } = await db()
      .from("imagenes")
      .select("ruta, entrada_id")
      .eq("id", id)
      .maybeSingle();
    if (!imagen) throw new RespuestaError(404, "No encontramos esa imagen.");

    const { data: entrada } = await db()
      .from("entradas")
      .select("perfil_id, compartida")
      .eq("id", imagen.entrada_id)
      .maybeSingle();
    if (!entrada) throw new RespuestaError(404, "No encontramos esa imagen.");

    const yo = await sesionActual();
    const esAutor = yo?.id === entrada.perfil_id;
    if (!esAutor && !entrada.compartida) throw new RespuestaError(404, "No encontramos esa imagen.");

    const { data: firmada, error } = await db()
      .storage.from("capturas")
      .createSignedUrl(imagen.ruta, 60);
    if (error || !firmada) throw new RespuestaError(500, "No se pudo preparar la imagen.");

    return Response.redirect(firmada.signedUrl, 302);
  } catch (e) {
    return respuestaError(e);
  }
}
```

Create `src/app/api/imagenes/[id]/route.ts`:

```ts
import { db } from "@/lib/db";
import { exigirSesion, RespuestaError, respuestaError } from "@/lib/auth";

export async function DELETE(_: Request, { params }: { params: Promise<{ id: string }> }) {
  try {
    const yo = await exigirSesion();
    const { id } = await params;
    const { data: imagen } = await db()
      .from("imagenes")
      .select("id, ruta, entrada_id")
      .eq("id", id)
      .maybeSingle();
    if (!imagen) throw new RespuestaError(404, "No encontramos esa imagen.");

    const { data: entrada } = await db()
      .from("entradas")
      .select("perfil_id")
      .eq("id", imagen.entrada_id)
      .maybeSingle();
    if (!entrada || entrada.perfil_id !== yo.id) throw new RespuestaError(404, "No encontramos esa imagen.");

    await db().storage.from("capturas").remove([imagen.ruta]);
    const { error } = await db().from("imagenes").delete().eq("id", id);
    if (error) throw new RespuestaError(500, "No se pudo borrar la imagen.");
    return Response.json({ ok: true });
  } catch (e) {
    return respuestaError(e);
  }
}
```

- [ ] **Step 5: Crear la zona de capturas**

Create `src/components/ZonaCapturas.tsx`:

```tsx
"use client";

import { useCallback, useEffect, useState } from "react";

interface ImagenSubida {
  id: string;
  ancho: number | null;
  alto: number | null;
}

export default function ZonaCapturas({
  entradaId,
  inicial = [],
}: {
  entradaId: string;
  inicial?: ImagenSubida[];
}) {
  const [imagenes, setImagenes] = useState<ImagenSubida[]>(inicial);
  const [error, setError] = useState("");
  const [subiendo, setSubiendo] = useState(0);

  const subir = useCallback(
    async (archivo: File) => {
      setError("");
      setSubiendo((n) => n + 1);
      const form = new FormData();
      form.set("archivo", archivo);
      const r = await fetch(`/api/entradas/${entradaId}/imagenes`, { method: "POST", body: form });
      const d = await r.json().catch(() => ({}));
      setSubiendo((n) => n - 1);
      if (!r.ok) {
        setError(d.error ?? "No se pudo subir la imagen.");
        return;
      }
      setImagenes((xs) => [...xs, d.imagen]);
    },
    [entradaId],
  );

  useEffect(() => {
    const alPegar = (e: ClipboardEvent) => {
      const items = e.clipboardData?.items;
      if (!items) return;
      for (const item of items) {
        if (item.type.startsWith("image/")) {
          const f = item.getAsFile();
          if (f) {
            e.preventDefault();
            void subir(f);
          }
        }
      }
    };
    window.addEventListener("paste", alPegar);
    return () => window.removeEventListener("paste", alPegar);
  }, [subir]);

  async function borrar(id: string) {
    const r = await fetch(`/api/imagenes/${id}`, { method: "DELETE" });
    if (r.ok) setImagenes((xs) => xs.filter((x) => x.id !== id));
  }

  return (
    <div className="space-y-3">
      <div
        onDragOver={(e) => e.preventDefault()}
        onDrop={(e) => {
          e.preventDefault();
          Array.from(e.dataTransfer.files).forEach((f) => void subir(f));
        }}
        className="rounded-lg border border-dashed border-neutral-700 p-6 text-center text-sm text-neutral-400"
      >
        Pega con Ctrl+V, arrastra aquí, o {" "}
        <label className="cursor-pointer underline">
          elige un archivo
          <input
            type="file"
            accept="image/*"
            multiple
            className="hidden"
            onChange={(e) => Array.from(e.target.files ?? []).forEach((f) => void subir(f))}
          />
        </label>
      </div>
      {subiendo > 0 ? <p className="text-sm text-neutral-400">Subiendo {subiendo}…</p> : null}
      {error ? <p className="text-sm text-red-400">{error}</p> : null}
      <ul className="grid grid-cols-2 gap-3 sm:grid-cols-4">
        {imagenes.map((img) => (
          <li key={img.id} className="relative">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img
              src={`/api/imagenes/${img.id}/url`}
              alt="Captura de la entrada"
              className="w-full rounded border border-neutral-800"
              width={img.ancho ?? undefined}
              height={img.alto ?? undefined}
            />
            <button
              type="button"
              onClick={() => void borrar(img.id)}
              className="absolute right-1 top-1 rounded bg-neutral-950/80 px-2 py-0.5 text-xs text-red-400"
            >
              Quitar
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}
```

Montar `ZonaCapturas` en `src/app/entradas/[id]/page.tsx`, en la rama del autor. Las miniaturas
tienen que venir del servidor, o desaparecen al recargar. En la rama del autor, antes del `return`,
añadir la consulta:

```tsx
const { data: imagenes } = await db()
  .from("imagenes")
  .select("id, ancho, alto")
  .eq("entrada_id", entrada.id)
  .order("orden");
```

Y en el JSX, tras `<FormularioEntrada .../>`:

```tsx
<div className="space-y-2 border-t border-neutral-800 pt-4">
  <h2 className="text-sm font-medium text-neutral-300">Capturas</h2>
  <ZonaCapturas entradaId={entrada.id} inicial={imagenes ?? []} />
</div>
```

Con el import al principio del archivo:

```tsx
import ZonaCapturas from "@/components/ZonaCapturas";
```

- [ ] **Step 6: Comprobar a mano**

Run: `npm run dev`
Crear una entrada, abrirla, pegar un pantallazo con Ctrl+V y comprobar que aparece la miniatura.
Arrastrar un archivo `.txt` renombrado a `.jpg`: debe salir «El archivo no es una imagen válida.»
y no debe aparecer nada en la rejilla.
Copiar la URL `/api/imagenes/<id>/url`, cerrar sesión y abrirla: debe dar 404 si la entrada no
está compartida.

- [ ] **Step 7: Commit**

```bash
git add src/lib/imagenes.ts tests/imagenes.test.ts src/app/api/entradas/\[id\]/imagenes src/app/api/imagenes src/components/ZonaCapturas.tsx src/app/entradas
git commit -m "Añadir la subida de imágenes con validación real y URLs firmadas"
```

---

### Task 14: Grupo y compartir

**Files:**
- Create: `src/app/api/grupo/route.ts`, `src/app/grupo/page.tsx`, `src/components/CasillaCompartir.tsx`

**Interfaces:**
- Consumes: `db()`, `sesionActual`, `stats`.
- Produces: `GET /api/grupo` → `{ entradas: EntradaCompartida[] }` con el nombre y color del autor.

- [ ] **Step 1: Crear la API del grupo**

Create `src/app/api/grupo/route.ts`:

```ts
import { db } from "@/lib/db";
import { respuestaError, RespuestaError } from "@/lib/auth";

export async function GET() {
  try {
    const { data, error } = await db()
      .from("entradas")
      .select(
        "id, fecha, resultado, riesgo_usd, riesgo_pct, rr, datos, creado_en, perfiles!inner(nombre, color)",
      )
      .eq("compartida", true)
      .order("fecha", { ascending: false })
      .order("creado_en", { ascending: false })
      .limit(200);
    if (error) throw new RespuestaError(500, "No se pudo leer el grupo.");
    return Response.json({ entradas: data ?? [] });
  } catch (e) {
    return respuestaError(e);
  }
}
```

- [ ] **Step 2: Crear la página del grupo**

Create `src/app/grupo/page.tsx`:

```tsx
import Link from "next/link";
import { db } from "@/lib/db";
import { sesionActual } from "@/lib/auth";

export const dynamic = "force-dynamic";

interface Compartida {
  id: string;
  fecha: string;
  resultado: "win" | "loss" | "be";
  riesgo_usd: number;
  rr: number;
  perfiles: { nombre: string; color: string };
}

const TEXTO: Record<string, string> = { win: "Win", loss: "Loss", be: "BE" };
const COLOR: Record<string, string> = { win: "text-green-400", loss: "text-red-400", be: "text-neutral-400" };

export default async function Grupo() {
  const perfil = await sesionActual();
  const { data } = await db()
    .from("entradas")
    .select("id, fecha, resultado, riesgo_usd, rr, perfiles!inner(nombre, color)")
    .eq("compartida", true)
    .order("fecha", { ascending: false })
    .limit(200);
  const entradas = (data ?? []) as unknown as Compartida[];

  return (
    <div className="space-y-5">
      <div>
        <h1 className="text-xl font-semibold">Grupo</h1>
        <p className="text-sm text-neutral-500">
          Lo que se comparte aquí es visible para cualquiera que tenga el enlace. Solo lo ve el grupo.
        </p>
      </div>

      {!perfil ? (
        <p className="rounded-lg border border-neutral-800 bg-neutral-900 p-3 text-sm text-neutral-300">
          Estás viendo el grupo como visitante. Para escribir, <Link href="/entrar" className="underline">entra con tu perfil</Link>.
        </p>
      ) : (
        <Link href="/diario" className="inline-block rounded bg-neutral-100 px-3 py-2 text-sm font-medium text-neutral-900">
          Ir a mi diario
        </Link>
      )}

      {entradas.length === 0 ? (
        <p className="text-sm text-neutral-400">Nadie ha compartido nada todavía.</p>
      ) : (
        <ul className="divide-y divide-neutral-800">
          {entradas.map((e) => (
            <li key={e.id}>
              <Link href={`/entradas/${e.id}`} className="flex items-center gap-3 py-3 hover:bg-neutral-900">
                <span className="h-2.5 w-2.5 rounded-full" style={{ background: e.perfiles.color }} />
                <span className="w-24 truncate text-sm text-neutral-300">{e.perfiles.nombre}</span>
                <span className="w-24 text-sm text-neutral-400">{e.fecha}</span>
                <span className={`w-12 text-sm font-medium ${COLOR[e.resultado]}`}>{TEXTO[e.resultado]}</span>
                <span className="text-sm text-neutral-500">${e.riesgo_usd}</span>
                <span className="text-sm text-neutral-500">RR {e.rr}</span>
              </Link>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
```

- [ ] **Step 3: Crear el interruptor de compartir reutilizable**

Create `src/components/CasillaCompartir.tsx`:

```tsx
"use client";

import { useState } from "react";

export default function CasillaCompartir({
  entradaId,
  inicial,
}: {
  entradaId: string;
  inicial: boolean;
}) {
  const [activo, setActivo] = useState(inicial);
  const [aviso, setAviso] = useState("");

  async function alternar() {
    const siguiente = !activo;
    setAviso("");
    const r = await fetch(`/api/entradas/${entradaId}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ compartida: siguiente }),
    });
    if (!r.ok) {
      const d = await r.json().catch(() => ({}));
      setAviso(d.error ?? "No se pudo cambiar.");
      return;
    }
    setActivo(siguiente);
  }

  return (
    <div className="flex flex-wrap items-center gap-3 text-sm">
      <button
        type="button"
        onClick={alternar}
        className={`rounded px-3 py-1.5 ${activo ? "bg-green-600 text-white" : "border border-neutral-700 text-neutral-300"}`}
      >
        {activo ? "Compartida con el grupo" : "Compartir con el grupo"}
      </button>
      {aviso ? <span className="text-red-400">{aviso}</span> : null}
    </div>
  );
}
```

Añadir a `src/app/entradas/[id]/page.tsx`, en la rama del autor y tras el formulario:

```tsx
import CasillaCompartir from "@/components/CasillaCompartir";

<CasillaCompartir entradaId={entrada.id} inicial={entrada.compartida} />
```

- [ ] **Step 4: Comprobar a mano**

Run: `npm run dev`
Compartir una entrada y abrir `/grupo` en una ventana privada, sin sesión.
Expected: la entrada aparece con el color y nombre del autor. Descompartirla y recargar: desaparece.
Abrir su detalle desde una ventana privada: 404.

- [ ] **Step 5: Commit**

```bash
git add src/app/api/grupo src/app/grupo src/components/CasillaCompartir.tsx src/app/entradas
git commit -m "Añadir la pestaña de grupo y el compartir voluntario"
```

---

### Task 15: Estadísticas

**Files:**
- Create: `src/app/api/estadisticas/route.ts`, `src/app/estadisticas/page.tsx`, `src/components/GraficaCurva.tsx`

**Interfaces:**
- Consumes: `calcularMetricas`, `curvaResultados`, `db()`, `sesionActual`.
- Produces: `GET /api/estadisticas` → `{ mis: { metricas, curva }, grupo: { nombre, color, metricas }[] }`.

- [ ] **Step 1: Crear la API**

Create `src/app/api/estadisticas/route.ts`:

```ts
import { db } from "@/lib/db";
import { exigirSesion, RespuestaError, respuestaError } from "@/lib/auth";
import { calcularMetricas, curvaResultados, type EntradaParaStats } from "@/lib/stats";

const COLS = "fecha, resultado, riesgo_usd, rr";

export async function GET() {
  try {
    const yo = await exigirSesion();

    const { data: mias, error: e1 } = await db().from("entradas").select(COLS).eq("perfil_id", yo.id);
    if (e1) throw new RespuestaError(500, "No se pudieron leer tus entradas.");

    const { data: perfiles, error: e2 } = await db()
      .from("perfiles")
      .select("id, nombre, color")
      .order("nombre");
    if (e2) throw new RespuestaError(500, "No se pudieron leer los perfiles.");

    const { data: compartidas, error: e3 } = await db()
      .from("entradas")
      .select(`${COLS}, perfil_id`)
      .eq("compartida", true);
    if (e3) throw new RespuestaError(500, "No se pudieron leer las compartidas.");

    const grupo = (perfiles ?? []).map((p) => {
      const propias = (compartidas ?? [])
        .filter((c) => c.perfil_id === p.id)
        .map((c) => c as unknown as EntradaParaStats);
      return {
        nombre: p.nombre,
        color: p.color,
        compartidas: propias.length,
        metricas: calcularMetricas(propias),
      };
    });

    const miasStats = (mias ?? []) as unknown as EntradaParaStats[];
    return Response.json({
      mis: { metricas: calcularMetricas(miasStats), curva: curvaResultados(miasStats) },
      grupo,
    });
  } catch (e) {
    return respuestaError(e);
  }
}
```

- [ ] **Step 2: Crear la gráfica**

Create `src/components/GraficaCurva.tsx`:

```tsx
"use client";

import {
  CartesianGrid,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

export default function GraficaCurva({
  datos,
}: {
  datos: { indice: number; fecha: string; acumulado: number }[];
}) {
  if (datos.length === 0) {
    return <p className="text-sm text-neutral-400">Sin operaciones todavía.</p>;
  }
  return (
    <div className="h-64 w-full">
      <ResponsiveContainer width="100%" height="100%">
        <LineChart data={datos} margin={{ top: 8, right: 8, bottom: 8, left: 0 }}>
          <CartesianGrid stroke="#262626" strokeDasharray="3 3" />
          <XAxis dataKey="indice" stroke="#737373" tick={{ fontSize: 12 }} />
          <YAxis stroke="#737373" tick={{ fontSize: 12 }} />
          <Tooltip
            contentStyle={{ background: "#171717", border: "1px solid #404040", borderRadius: 8 }}
            labelFormatter={(i) => `Operación ${i}`}
            formatter={(v: number) => [`$${v}`, "Acumulado"]}
          />
          <Line type="monotone" dataKey="acumulado" stroke="#a3e635" strokeWidth={2} dot={false} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
```

- [ ] **Step 3: Crear la página**

Create `src/app/estadisticas/page.tsx`:

```tsx
import { redirect } from "next/navigation";
import { exigirSesion, RespuestaError } from "@/lib/auth";
import { db } from "@/lib/db";
import { calcularMetricas, curvaResultados, type EntradaParaStats } from "@/lib/stats";
import GraficaCurva from "@/components/GraficaCurva";

export const dynamic = "force-dynamic";

const COLS = "fecha, resultado, riesgo_usd, rr";

export default async function Estadisticas() {
  let perfil;
  try {
    perfil = await exigirSesion();
  } catch (e) {
    if (e instanceof RespuestaError) redirect("/entrar");
    throw e;
  }

  const { data: mias } = await db().from("entradas").select(COLS).eq("perfil_id", perfil.id);
  const entradas = (mias ?? []) as unknown as EntradaParaStats[];
  const m = calcularMetricas(entradas);
  const curva = curvaResultados(entradas);

  const { data: perfiles } = await db().from("perfiles").select("id, nombre, color").order("nombre");
  const { data: compartidas } = await db().from("entradas").select(`${COLS}, perfil_id`).eq("compartida", true);

  const filas = (perfiles ?? []).map((p) => {
    const propias = (compartidas ?? [])
      .filter((c) => c.perfil_id === p.id)
      .map((c) => c as unknown as EntradaParaStats);
    return { ...p, n: propias.length, metricas: calcularMetricas(propias) };
  });

  const tarjeta = "rounded-lg border border-neutral-800 bg-neutral-900 p-3";
  const decididas = m.wins + m.losses;

  return (
    <div className="space-y-6">
      <h1 className="text-xl font-semibold">Mis estadísticas</h1>

      <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
        <div className={tarjeta}>
          <p className="text-xs text-neutral-500">Operaciones</p>
          <p className="text-lg font-medium">{m.total}</p>
        </div>
        <div className={tarjeta}>
          <p className="text-xs text-neutral-500">Win rate</p>
          <p className="text-lg font-medium">
            {m.winRate === null ? "—" : `${Math.round(m.winRate * 100)} %`}
          </p>
          <p className="text-xs text-neutral-500">
            {m.wins} de {decididas}
            {m.be > 0 ? ` · ${m.be} BE` : ""}
          </p>
        </div>
        <div className={tarjeta}>
          <p className="text-xs text-neutral-500">RR medio</p>
          <p className="text-lg font-medium">{m.rrMedio === null ? "—" : m.rrMedio}</p>
        </div>
        <div className={tarjeta}>
          <p className="text-xs text-neutral-500">Resultado</p>
          <p className={`text-lg font-medium ${m.neto >= 0 ? "text-green-400" : "text-red-400"}`}>
            ${m.neto}
          </p>
          <p className="text-xs text-neutral-500">
            {m.racha.tipo === "ninguna" ? "sin racha" : `${m.racha.n} ${m.racha.tipo === "win" ? "victorias" : "derrotas"} seguidas`}
          </p>
        </div>
      </div>

      <section className="space-y-2">
        <h2 className="text-sm font-medium text-neutral-300">Curva de resultados</h2>
        <GraficaCurva datos={curva} />
      </section>

      <section className="space-y-2">
        <h2 className="text-sm font-medium text-neutral-300">Comparativa del grupo (solo lo compartido)</h2>
        {filas.every((f) => f.n === 0) ? (
          <p className="text-sm text-neutral-400">Nadie ha compartido entradas todavía. La comparativa aparece cuando alguien comparta.</p>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="text-left text-neutral-500">
                <tr>
                  <th className="py-2">Persona</th>
                  <th className="py-2">Compartidas</th>
                  <th className="py-2">Win rate</th>
                  <th className="py-2">RR medio</th>
                  <th className="py-2">Resultado</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-neutral-800">
                {filas.map((f) => (
                  <tr key={f.id}>
                    <td className="flex items-center gap-2 py-2">
                      <span className="h-2.5 w-2.5 rounded-full" style={{ background: f.color }} />
                      {f.nombre}
                    </td>
                    <td className="py-2">{f.n}</td>
                    <td className="py-2">
                      {f.metricas.winRate === null ? "—" : `${Math.round(f.metricas.winRate * 100)} %`}
                    </td>
                    <td className="py-2">{f.metricas.rrMedio ?? "—"}</td>
                    <td className={`py-2 ${f.metricas.neto >= 0 ? "text-green-400" : "text-red-400"}`}>
                      ${f.metricas.neto}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  );
}
```

- [ ] **Step 4: Comprobar con datos conocidos**

Run: `npm run dev`
Registrar tres operaciones: win 100 @1.5, loss 100, be 100. En `/estadisticas`:
Expected: 3 operaciones, win rate 50 % (1 de 2), resultado $50, curva que llega a 150 → 150 → 50.

- [ ] **Step 5: Commit**

```bash
git add src/app/api/estadisticas src/app/estadisticas src/components/GraficaCurva.tsx
git commit -m "Añadir las estadísticas, la curva y la comparativa del grupo"
```

---

### Task 16: PWA, redirección raíz y cierre

**Files:**
- Create: `src/app/page.tsx`, `public/manifest.webmanifest`, `public/sw.js`, `scripts/humo-e2e.mjs`, `README.md`

**Interfaces:**
- Consumes: todo lo anterior.
- Produces: app instalable, raíz que redirige, y un script de humo end-to-end.

- [ ] **Step 1: Redirigir la raíz**

Create `src/app/page.tsx`:

```tsx
import { redirect } from "next/navigation";

export default function Inicio() {
  redirect("/grupo");
}
```

- [ ] **Step 2: Añadir el manifiesto**

Create `public/manifest.webmanifest`:

```json
{
  "name": "Journal del grupo",
  "short_name": "Journal",
  "start_url": "/grupo",
  "display": "standalone",
  "background_color": "#0a0a0a",
  "theme_color": "#0a0a0a",
  "lang": "es",
  "icons": [
    { "src": "/icono-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icono-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
```

Crear dos PNG cuadrados de 192 y 512 en `public/` (cualquier imagen base; pueden generarse con
`sharp` desde un SVG simple de fondo oscuro con las iniciales «J»).

- [ ] **Step 3: Enlazar el manifiesto y registrar el service worker**

En `src/app/layout.tsx`, dentro de `metadata`:

```ts
manifest: "/manifest.webmanifest",
appleWebApp: { capable: true, title: "Journal", statusBarStyle: "black-translucent" },
```

Create `public/sw.js`:

```js
const CACHE = "journal-v1";
const CASCARA = ["/grupo", "/manifest.webmanifest"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(CASCARA)).catch(() => undefined));
  self.skipWaiting();
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k)))),
  );
  self.clients.claim();
});

// Solo se cachea la cáscara; los datos personales van siempre a la red.
self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET") return;
  if (url.pathname.startsWith("/api/")) return;
  if (e.request.destination === "image") return;
  e.respondWith(
    fetch(e.request)
      .then((r) => {
        const copia = r.clone();
        caches.open(CACHE).then((c) => c.put(e.request, copia)).catch(() => undefined);
        return r;
      })
      .catch(() => caches.match(e.request)),
  );
});
```

Registrar en `src/components/Cabecera.tsx` con un pequeño componente cliente
`src/components/RegistrarSW.tsx`:

```tsx
"use client";

import { useEffect } from "react";

export default function RegistrarSW() {
  useEffect(() => {
    if ("serviceWorker" in navigator) {
      navigator.serviceWorker.register("/sw.js").catch(() => undefined);
    }
  }, []);
  return null;
}
```

Montarlo en `layout.tsx` dentro del `<body>`.

- [ ] **Step 4: Escribir el humo end-to-end**

Create `scripts/humo-e2e.mjs`:

```js
// Uso: BASE=http://localhost:3000 node scripts/humo-e2e.mjs
// Necesita un perfil de prueba creado a mano con PIN 1234 y el nombre "humo".
const BASE = process.env.BASE ?? "http://localhost:3000";
const PIN = process.env.PIN ?? "1234";
const CODIGO = process.env.CODIGO ?? "";

let fallos = 0;
const ok = (nombre, cond) => {
  console.log(`${cond ? "ok   " : "FALLO"} ${nombre}`);
  if (!cond) fallos++;
};

async function crearPerfil(nombre) {
  const r = await fetch(`${BASE}/api/perfiles`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ nombre, color: "#3b82f6", pin: PIN, pinRepetido: PIN, codigo: CODIGO }),
  });
  if (!r.ok) return null;
  const cookie = r.headers.get("set-cookie")?.split(";")[0] ?? "";
  const { perfil } = await r.json();
  return { perfil, cookie };
}

async function login(perfilId) {
  const r = await fetch(`${BASE}/api/sesion`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ perfilId, pin: PIN }),
  });
  return r.headers.get("set-cookie")?.split(";")[0] ?? "";
}

const sufijo = String(Date.now()).slice(-6);
const a = await crearPerfil(`humoA${sufijo}`);
const b = await crearPerfil(`humoB${sufijo}`);
ok("crear dos perfiles con código", Boolean(a?.cookie) && Boolean(b?.cookie));
if (!a || !b) process.exit(1);

const cookieA = await login(a.perfil.id);
const cookieB = await login(b.perfil.id);
ok("entrar con PIN correcto", Boolean(cookieA) && Boolean(cookieB));

const malo = await fetch(`${BASE}/api/sesion`, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ perfilId: a.perfil.id, pin: "0000" }),
});
ok("PIN incorrecto rechazado", malo.status === 400);

const entrada = await fetch(`${BASE}/api/entradas`, {
  method: "POST",
  headers: { "Content-Type": "application/json", cookie: cookieA },
  body: JSON.stringify({
    fecha: new Date().toISOString().slice(0, 10),
    resultado: "win",
    riesgo_usd: 100,
    rr: 1.5,
    datos: {},
    compartida: false,
  }),
});
const { entrada: creada } = await entrada.json();
ok("crear entrada propia", entrada.status === 201);

const privadaAjena = await fetch(`${BASE}/api/entradas/${creada.id}`, {
  headers: { cookie: cookieB },
});
const inexistente = await fetch(`${BASE}/api/entradas/00000000-0000-0000-0000-000000000000`, {
  headers: { cookie: cookieB },
});
const cuerpoPrivada = await privadaAjena.text();
const cuerpoInexistente = await inexistente.text();
ok("entrada ajena privada da 404", privadaAjena.status === 404);
ok(
  "misma respuesta para ajena y para inexistente",
  privadaAjena.status === inexistente.status && cuerpoPrivada === cuerpoInexistente,
);

const compartir = await fetch(`${BASE}/api/entradas/${creada.id}`, {
  method: "PATCH",
  headers: { "Content-Type": "application/json", cookie: cookieA },
  body: JSON.stringify({ compartida: true }),
});
ok("el autor puede compartir", compartir.ok);

const grupo = await fetch(`${BASE}/api/grupo`);
const grupoJson = await grupo.json();
ok("la entrada compartida sale en el grupo", grupoJson.entradas.some((e) => e.id === creada.id));

const privadaAhora = await fetch(`${BASE}/api/entradas/${creada.id}`, { headers: { cookie: cookieB } });
ok("otro perfil la ve al estar compartida", privadaAhora.ok);

const borrar = await fetch(`${BASE}/api/entradas/${creada.id}`, { method: "DELETE", headers: { cookie: cookieA } });
ok("el autor puede borrarla", borrar.ok);

const trasBorrar = await fetch(`${BASE}/api/grupo`);
const trasBorrarJson = await trasBorrar.json();
ok("desaparece del grupo al borrarse", !trasBorrarJson.entradas.some((e) => e.id === creada.id));

console.log(fallos === 0 ? "\nTodo en orden." : `\n${fallos} fallos.`);
process.exit(fallos === 0 ? 0 : 1);
```

Añadir a `package.json`: `"humo": "node scripts/humo-e2e.mjs"`.

- [ ] **Step 5: Ejecutar todo antes de publicar**

```bash
npm test
npm run build
npm run dev    # en otra terminal
CODIGO=<el código real> npm run humo
```

Expected: todos los tests pasan, el build termina sin errores y el humo imprime `Todo en orden.`

- [ ] **Step 6: Escribir el README**

Create `README.md` con: qué es, cómo arrancar en local, dónde viven las variables de entorno,
cómo se aplica la migración, qué significa el código de invitación y qué NO protege el PIN
(remitir a la spec, §5).

- [ ] **Step 7: Pedir el despliegue al usuario**

No ejecutar `vercel login` ni `vercel --prod` por cuenta propia. Pedir al usuario:
1. `vercel login` (si no tiene sesión).
2. `vercel link` y luego cargar las cuatro variables con `vercel env add` (o en el panel).
3. `vercel --prod`.
4. Comprobar la URL de producción abriendo `/grupo` en una ventana privada.

- [ ] **Step 8: Commit**

```bash
git add src/app/page.tsx public src/components/RegistrarSW.tsx src/app/layout.tsx scripts/humo-e2e.mjs README.md package.json
git commit -m "Añadir PWA, redirección raíz, humo end-to-end y README"
```

---

## Cobertura de la spec

| Sección de la spec | Tarea |
|---|---|
| §3 Arquitectura (navegador nunca habla con Supabase) | 10 (`db.ts`, `auth.ts`), 12 (todas las rutas) |
| §4 Modelo de datos | 2 |
| §5 Perfil + PIN, bloqueo, reinicio, código de invitación | 3, 5, 10 |
| §5 Límites declarados del PIN | README y spec §5; sin código, es un aviso |
| §6 Rutas y pantallas | 10, 11, 12, 14, 15, 16 |
| §7 Formulario de entrada | 12, 13 |
| §8 Plantillas y calculados | 6, 7, 11 |
| §9 Estadísticas y curva | 8, 15 |
| §10 Seguridad e implementación | 2 (RLS), 10 (cookie), 13 (imágenes y EXIF) |
| §11 Avisos de la pestaña Grupo | 14 |
| §13 Verificación | 16 (humo) y los pasos «Comprobar a mano» de cada tarea |
| §14 Orden de construcción | orden de las tareas 1–16 |
