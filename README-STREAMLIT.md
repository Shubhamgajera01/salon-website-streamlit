# Infinity The Family Salon — Streamlit version

This is a Streamlit conversion of the supplied static salon website. The main entry point is `streamlit_app.py`.

## Run locally

1. Install Python 3.10 or newer.
2. Open CMD/PowerShell in this folder.
3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   python -m streamlit run streamlit_app.py
   ```

Streamlit will open the app in your browser, usually at `http://localhost:8501`.

## Included

- Home page, services/pricing filter, booking form, gallery, contact page and appointment dashboard.
- Appointment requests are stored locally in `salon_bookings.db` (SQLite), created automatically on first run.
- Booking form validation and WhatsApp message link.
- Admin dashboard can update appointment status.

## Important before public deployment

- Prices and photos are demo content from the original project. Confirm prices and replace stock photos with salon-approved images.
- Add proper authentication and authorization to the Admin Dashboard before deployment. It is currently a demo/admin interface without login protection.
- The original browser-side Supabase setup is not automatically carried into this Python version. This conversion uses local SQLite. For multi-device/cloud bookings, connect a hosted database and add secrets securely.
- Verify salon address and phone number before launch.
