
# Database setup

This project uses a simple `appointments` table for the first production backend phase.

Recommended deployment:
1. Create a Supabase project.
2. Open SQL Editor.
3. Run `schema.sql`.
4. Create authenticated staff/admin access before exposing the dashboard publicly.
5. Never place a Supabase service-role key inside browser JavaScript.
6. Use Row Level Security (RLS) for production.
7. Connect the website through a server-side/API layer or tightly scoped Supabase client policies.

The current website remains a frontend demo until a backend URL and secure authentication are configured.
