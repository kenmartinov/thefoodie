-- thefoodie.nl account storage. Paste this whole file once into Supabase: SQL Editor -> New query -> Run.
-- Safe to run again: it only creates what is missing.

-- 1. Profile: favourites and settings (persons, shop, week plan, swipes). One row per person.
--    Allergens, diet, age, weight and family can say something about health: the site only puts them in prefs.body
--    after the person ticked the box on the profile page, and removes them when it is unticked.
create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  favs text[] not null default '{}',
  prefs jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now(),
  constraint favs_size check (cardinality(favs) <= 500),
  constraint prefs_size check (pg_column_size(prefs) < 4000)
);
alter table public.profiles enable row level security;
-- The week plan needs more room than the first version allowed (4000).
alter table public.profiles drop constraint if exists prefs_size;
alter table public.profiles add constraint prefs_size check (pg_column_size(prefs) < 32000);
drop policy if exists "read own profile" on public.profiles;
create policy "read own profile" on public.profiles for select to authenticated using ((select auth.uid()) = id);
drop policy if exists "add own profile" on public.profiles;
create policy "add own profile" on public.profiles for insert to authenticated with check ((select auth.uid()) = id);
drop policy if exists "change own profile" on public.profiles;
create policy "change own profile" on public.profiles for update to authenticated using ((select auth.uid()) = id) with check ((select auth.uid()) = id);
drop policy if exists "remove own profile" on public.profiles;
create policy "remove own profile" on public.profiles for delete to authenticated using ((select auth.uid()) = id);
grant select, insert, update, delete on public.profiles to authenticated;

-- 2. Own recipes. lines = [[ingredient id, grams per portion], ...] from the site's priced ingredient list.
--    visibility: 'private' (only you) or 'link' (anyone with the link can read it; not listed anywhere).
create table if not exists public.recipes (
  id uuid primary key default gen_random_uuid(),
  owner uuid not null default auth.uid() references auth.users(id) on delete cascade,
  title text not null check (char_length(title) between 1 and 120),
  blurb text not null default '' check (char_length(blurb) <= 300),
  minutes int check (minutes between 0 and 1440),
  lines jsonb not null default '[]'::jsonb check (jsonb_typeof(lines) = 'array' and jsonb_array_length(lines) <= 40),
  extras text not null default '' check (char_length(extras) <= 1000),
  steps text[] not null default '{}' check (cardinality(steps) <= 30),
  visibility text not null default 'private' check (visibility in ('private','link')),
  lang text not null default 'nl' check (lang in ('nl','de','en','fr')),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  constraint steps_size check (pg_column_size(steps) < 20000)
);
create index if not exists recipes_owner on public.recipes(owner);
alter table public.recipes enable row level security;
drop policy if exists "read own or shared recipes" on public.recipes;
create policy "read own or shared recipes" on public.recipes for select to anon, authenticated
  using (visibility = 'link' or (select auth.uid()) = owner);
drop policy if exists "add own recipes" on public.recipes;
create policy "add own recipes" on public.recipes for insert to authenticated with check ((select auth.uid()) = owner);
drop policy if exists "change own recipes" on public.recipes;
create policy "change own recipes" on public.recipes for update to authenticated using ((select auth.uid()) = owner) with check ((select auth.uid()) = owner);
drop policy if exists "remove own recipes" on public.recipes;
create policy "remove own recipes" on public.recipes for delete to authenticated using ((select auth.uid()) = owner);
grant select on public.recipes to anon;
grant select, insert, update, delete on public.recipes to authenticated;

-- 3. "Delete my account": removes the login and, through "on delete cascade", the profile and all own recipes.
create or replace function public.delete_my_account() returns void
language plpgsql security definer set search_path = '' as $$
begin
  delete from auth.users where id = auth.uid();
end $$;
revoke execute on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
