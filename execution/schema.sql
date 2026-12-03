-- T8P lead tracker. Run once in the NEW Supabase project "t8p-pipeline" (never the portal project).

create table if not exists public.leads (
  id              bigint generated always as identity primary key,
  created_at      timestamptz not null default now(),
  name            text,
  company         text,
  title           text,
  email           text,
  phone           text,
  instagram       text,
  website         text,
  city            text,
  source          text not null default 'other'
                  check (source in ('inbound','instagram','apollo','apify','referral','other')),
  stage           text not null default 'new'
                  check (stage in ('new','contacted','replied','qualified','discovery','won','lost',
                                   'not_a_fit','in_production','delivered')),
  package         text check (package in ('1','3','5','retainer','custom')),
  est_value       numeric(12,2),
  budget_said     text,
  last_touch      date,
  next_step       text,
  next_step_date  date,
  won_at          date,
  notes           text
);

-- One row per email address (case-insensitive), so the same person is never added twice.
create unique index if not exists leads_email_unique on public.leads (lower(email)) where email is not null;
create index if not exists leads_stage_idx on public.leads (stage);

create table if not exists public.touches (
  id          bigint generated always as identity primary key,
  lead_id     bigint not null references public.leads(id) on delete cascade,
  touched_at  timestamptz not null default now(),
  channel     text not null check (channel in ('email','call','dm','meeting','other')),
  direction   text check (direction in ('in','out')),
  summary     text
);
create index if not exists touches_lead_idx on public.touches (lead_id);

-- Lock the tables: with row level security on and no policies, only the secret key
-- (used by Claude and the scripts on the iMac) can read or write. The public key cannot.
alter table public.leads   enable row level security;
alter table public.touches enable row level security;
