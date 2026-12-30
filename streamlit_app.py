from pathlib import Path
import sqlite3, uuid
from datetime import date, datetime, time
import streamlit as st

APP_DIR = Path(__file__).resolve().parent
DB_PATH = APP_DIR / 'salon_bookings.db'
WHATSAPP_NUMBER = '917567176784'

SERVICES = [
    ('m1','Men',"Men's Haircut",299,45,'Clean, sharp and tailored to your face shape.'),
    ('m2','Men','Beard Styling',199,25,'Shape, define and finish your beard with precision.'),
    ('m3','Men','Hair Styling',499,45,'A polished finish for parties, events or everyday style.'),
    ('m4','Men','Hair Colour',1399,90,'Professional colour service with a personalised finish.'),
    ('m5','Men','Hair Spa',999,60,'Relax, nourish and refresh tired hair and scalp.'),
    ('w1','Women',"Women's Haircut",599,60,'A personalised cut designed around your style.'),
    ('w2','Women','Hair Styling',799,60,'Volume, waves, sleek looks and occasion styling.'),
    ('w3','Women','Hair Colour',1399,90,'Refresh your look with a beautiful colour finish.'),
    ('w4','Women','Hair Spa',999,60,'A relaxing care ritual for softer, healthier-looking hair.'),
    ('w5','Women','Premium Facial',1399,60,'Glow-focused facial care for a refreshed finish.'),
    ('w6','Women','Cleanup',699,45,'Quick, refreshing skin care for a clean, fresh look.'),
    ('w7','Women','Party Makeup',2999,120,'Event-ready makeup for your special moments.'),
    ('k1','Kids','Kids Haircut',299,30,'Comfortable, neat and kid-friendly haircut service.'),
    ('k2','Kids','Kids Styling',399,40,'Fun, tidy styling for celebrations and special days.'),
]

st.set_page_config(page_title='Infinity The Family Salon', page_icon='∞', layout='wide')


def db():
    con = sqlite3.connect(DB_PATH, check_same_thread=False)
    con.row_factory = sqlite3.Row
    con.execute('''CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT, booking_code TEXT UNIQUE NOT NULL,
        customer_name TEXT NOT NULL, phone TEXT NOT NULL, email TEXT,
        audience TEXT NOT NULL, service_id TEXT NOT NULL, service_name TEXT NOT NULL,
        price INTEGER NOT NULL, duration INTEGER NOT NULL, appointment_date TEXT NOT NULL,
        appointment_time TEXT NOT NULL, notes TEXT, status TEXT NOT NULL DEFAULT 'Pending',
        created_at TEXT NOT NULL)''')
    con.commit()
    return con


def money(value): return f'₹{value:,}'

def inject_css():
    st.markdown('''<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
    .stApp {background:#f8f5f0;color:#2b211b;font-family:'DM Sans',sans-serif;}
    .block-container{max-width:1180px;padding-top:1.4rem;padding-bottom:3rem;}
    h1,h2,h3{font-family:'Playfair Display',serif!important;color:#2b211b;}
    .brand{font-family:'Playfair Display',serif;font-size:1.15rem;letter-spacing:3px;color:#2b211b;font-weight:700}
    .brand small{display:block;font:600 .58rem 'DM Sans';letter-spacing:3px;color:#9b7950}
    .hero{padding:3.4rem 3rem;border-radius:22px;background:linear-gradient(105deg,rgba(31,23,18,.91),rgba(31,23,18,.35)),url('https://images.unsplash.com/photo-1521590832167-7bcbfaa6381f?auto=format&fit=crop&w=1800&q=85') center/cover;color:white;min-height:390px;display:flex;flex-direction:column;justify-content:center;margin:1rem 0 2rem}
    .hero h1{color:white!important;font-size:clamp(2.5rem,5vw,4.5rem);line-height:1.05;margin:.5rem 0}
    .hero p{color:#f0e9e0;font-size:1.05rem;max-width:540px}
    .eyebrow{color:#bd9868;text-transform:uppercase;letter-spacing:3px;font-size:.72rem;font-weight:700}
    .service-card{background:#fff;border:1px solid #e9e0d5;border-radius:16px;padding:1.25rem;height:100%;}
    .service-card h3{font-size:1.25rem;margin:.5rem 0}.muted{color:#776d64;font-size:.9rem}
    .price{font-weight:700;color:#9b7043;font-size:1.1rem}.tag{font-size:.68rem;letter-spacing:1px;text-transform:uppercase;color:#9b7043;font-weight:700}
    div[data-testid='stMetric']{background:white;border:1px solid #e9e0d5;padding:15px;border-radius:12px}
    .footer{border-top:1px solid #e4d9cc;margin-top:3rem;padding-top:1.2rem;color:#756b61;font-size:.85rem}
    div.stButton>button, div.stFormSubmitButton>button{background:#2b211b;color:white;border:0;border-radius:5px;padding:.55rem 1.2rem}
    div.stButton>button:hover,div.stFormSubmitButton>button:hover{background:#9b7043;color:white;border:0}
    </style>''', unsafe_allow_html=True)


def header():
    c1,c2=st.columns([3,2])
    with c1: st.markdown('<div class="brand">∞ INFINITY<small>THE FAMILY SALON · AHMEDABAD</small></div>',unsafe_allow_html=True)
    with c2: st.caption('Shaid Circle · Shop No. 9, Valkeshwar Flora')
    st.divider()


def service_cards(items):
    for start in range(0,len(items),3):
        cols=st.columns(3)
        for col,item in zip(cols,items[start:start+3]):
            sid,cat,name,price,duration,desc=item
            with col:
                st.markdown(f'''<div class="service-card"><div class="tag">{cat}</div><h3>{name}</h3><p class="muted">{desc}</p><p><span class="price">{money(price)}</span> <span class="muted">· {duration} min</span></p></div>''',unsafe_allow_html=True)
                if st.button('Book this service →',key=f'book_{sid}',use_container_width=True):
                    st.session_state['selected_service']=sid
                    st.session_state['page']='Book Appointment'
                    st.rerun()


def home():
    st.markdown('''<section class="hero"><div class="eyebrow">Ahmedabad's family salon</div><h1>Feel beautiful.<br><i>Be yourself.</i></h1><p>Modern hair, beauty and grooming services for everyone in the family.</p></section>''',unsafe_allow_html=True)
    a,b,c=st.columns(3)
    a.metric('For everyone','Men · Women · Kids'); b.metric('Our location','Shaid Circle'); c.metric('Appointments','Easy online requests')
    st.markdown('## A little time for yourself')
    st.write('From everyday grooming to special-occasion styling, our team is here to help you look and feel your best.')
    st.markdown('## Popular services')
    service_cards([SERVICES[0],SERVICES[5],SERVICES[11]])
    st.markdown('## Visit Infinity')
    x,y=st.columns(2)
    with x:
        st.markdown('**Shop No. 9, Valkeshwar Flora**  \nShaid Circle, Ahmedabad, Gujarat')
        st.markdown('[Get directions](https://www.google.com/maps/search/?api=1&query=Infinity%20The%20Family%20Salon%20Ahmedabad)')
    with y: st.markdown('[Chat on WhatsApp](https://wa.me/917567176784)')


def services_page():
    st.markdown('<div class="eyebrow">OUR MENU</div>',unsafe_allow_html=True)
    st.title('Services & Pricing')
    st.write('Explore our salon services. Prices are the demo values from the supplied website and should be confirmed with the salon before publishing.')
    cat=st.radio('Filter services',['All','Men','Women','Kids'],horizontal=True)
    q=st.text_input('Search services',placeholder='Try haircut, colour, facial...')
    items=[s for s in SERVICES if (cat=='All' or s[1]==cat) and q.lower() in (s[2]+' '+s[5]).lower()]
    if items: service_cards(items)
    else: st.info('No services match your search.')


def booking_page():
    st.markdown('<div class="eyebrow">APPOINTMENT</div>',unsafe_allow_html=True)
    st.title("Let's make you feel amazing.")
    st.write('Choose your service, preferred date and time, and send an appointment request.')
    service_map={f'{s[2]} — {money(s[3])} ({s[1]})':s for s in SERVICES}
    pre=st.session_state.get('selected_service')
    default_index=next((i for i,s in enumerate(service_map.values()) if s[0]==pre),0)
    with st.form('appointment_form'):
        audience=st.selectbox('Booking for',['Men','Women','Kids'])
        audience_items=[s for s in SERVICES if s[1]==audience]
        choices={f'{s[2]} — {money(s[3])} · {s[4]} min':s for s in audience_items}
        service_label=st.selectbox('Choose service',list(choices))
        chosen=choices[service_label]
        col1,col2=st.columns(2)
        with col1: appt_date=st.date_input('Preferred date',min_value=date.today(),value=date.today())
        with col2: appt_time=st.selectbox('Preferred time',['10:00 AM','10:30 AM','11:00 AM','11:30 AM','12:00 PM','12:30 PM','01:00 PM','02:00 PM','02:30 PM','03:00 PM','03:30 PM','04:00 PM','04:30 PM','05:00 PM','05:30 PM','06:00 PM','06:30 PM','07:00 PM','07:30 PM','08:00 PM'])
        st.markdown('### Your details')
        name=st.text_input('Full name')
        phone=st.text_input('Mobile number',max_chars=10,placeholder='10-digit Indian mobile number')
        email=st.text_input('Email (optional)')
        notes=st.text_area('Anything we should know? (optional)')
        submitted=st.form_submit_button('Request Appointment ↗',use_container_width=True)
    if submitted:
        if len(name.strip())<2: st.error('Please enter your full name (at least 2 characters).')
        elif not (phone.isdigit() and len(phone)==10 and phone[0] in '6789'): st.error('Enter a valid 10-digit Indian mobile number.')
        elif email and ('@' not in email or '.' not in email.split('@')[-1]): st.error('Please enter a valid email address.')
        else:
            code='INF-'+uuid.uuid4().hex[:6].upper()
            con=db()
            con.execute('INSERT INTO appointments (booking_code,customer_name,phone,email,audience,service_id,service_name,price,duration,appointment_date,appointment_time,notes,created_at) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',
                (code,name.strip(),phone,email.strip(),audience,chosen[0],chosen[2],chosen[3],chosen[4],appt_date.isoformat(),appt_time,notes.strip(),datetime.now().isoformat(timespec='seconds')))
            con.commit(); con.close()
            st.session_state['last_booking']={'code':code,'name':name.strip(),'phone':phone,'service':chosen[2],'date':appt_date.isoformat(),'time':appt_time}
            st.success(f'Appointment request saved! Your booking ID is {code}. The salon will contact you to confirm availability.')
            b=st.session_state['last_booking']
            msg=f"Hello Infinity The Family Salon! I would like to request an appointment. Booking ID: {b['code']}; Name: {b['name']}; Phone: {b['phone']}; Service: {b['service']}; Date: {b['date']}; Time: {b['time']}. Please confirm availability."
            import urllib.parse
            st.markdown(f'[Send request details on WhatsApp](https://wa.me/{WHATSAPP_NUMBER}?text={urllib.parse.quote(msg)})')


def admin_page():
    st.markdown('<div class="eyebrow">SALON MANAGEMENT</div>',unsafe_allow_html=True)
    st.title('Appointment Dashboard')
    st.warning('Demo admin view: add authentication before exposing this page publicly.')
    con=db(); rows=con.execute('SELECT * FROM appointments ORDER BY appointment_date DESC, id DESC').fetchall(); con.close()
    if not rows: st.info('No appointment requests have been submitted yet.'); return
    total=len(rows); pending=sum(r['status']=='Pending' for r in rows); confirmed=sum(r['status']=='Confirmed' for r in rows)
    a,b,c=st.columns(3); a.metric('Total requests',total); b.metric('Pending',pending); c.metric('Confirmed',confirmed)
    for r in rows:
        with st.container(border=True):
            c1,c2,c3=st.columns([3,2,2])
            c1.markdown(f"**{r['customer_name']}** · `{r['booking_code']}`  \n{r['service_name']} ({r['audience']})  \n{r['phone']} · {r['email'] or 'No email'}")
            c2.write(f"**{r['appointment_date']}**  \n{r['appointment_time']}  \n{money(r['price'])}")
            with c3:
                new_status=st.selectbox('Status',['Pending','Confirmed','Completed','Cancelled'],index=['Pending','Confirmed','Completed','Cancelled'].index(r['status']) if r['status'] in ['Pending','Confirmed','Completed','Cancelled'] else 0,key=f"status_{r['id']}")
                if st.button('Update',key=f"update_{r['id']}"):
                    con=db(); con.execute('UPDATE appointments SET status=? WHERE id=?',(new_status,r['id'])); con.commit(); con.close(); st.rerun()


def gallery_page():
    st.title('A glimpse of the salon')
    pics=[('Salon interiors','photo-1521590832167-7bcbfaa6381f'),('Beauty and styling','photo-1560066984-138dadb4c035'),('Hair styling','photo-1522337360788-8b13dee7a37e')]
    cols=st.columns(3)
    for col,(label,pid) in zip(cols,pics):
        with col:
            st.image(f'https://images.unsplash.com/{pid}?auto=format&fit=crop&w=800&q=85',caption=label,use_container_width=True)
    st.caption('These are temporary stock images carried over from the supplied demo website. Replace them with salon-approved photos.')


def reviews_page():
    st.title('Kind words')
    st.write('We look forward to welcoming you. Customer reviews can be added here after collecting verified feedback.')
    st.info('The supplied project did not contain a verified customer-review database, so no reviews have been invented in this Streamlit version.')


def contact_page():
    st.title('Get in touch')
    st.markdown('**Infinity The Family Salon**  \nShop No. 9, Valkeshwar Flora  \nShaid Circle, Ahmedabad, Gujarat')
    st.markdown('**Phone / WhatsApp:** +91 75671 76784')
    st.markdown('[Open Google Maps directions](https://www.google.com/maps/search/?api=1&query=Infinity%20The%20Family%20Salon%20Ahmedabad)  ·  [WhatsApp us](https://wa.me/917567176784)')
    st.caption('Please verify the address and contact details with the salon before launch.')

inject_css(); header()
PAGES=['Home','Services & Pricing','Book Appointment','Gallery','Reviews','Contact','Admin Dashboard']
if 'page' not in st.session_state: st.session_state.page='Home'
selected=st.radio('Navigation',PAGES,index=PAGES.index(st.session_state.page),horizontal=True,label_visibility='collapsed')
st.session_state.page=selected
st.divider()
if selected=='Home': home()
elif selected=='Services & Pricing': services_page()
elif selected=='Book Appointment': booking_page()
elif selected=='Gallery': gallery_page()
elif selected=='Reviews': reviews_page()
elif selected=='Contact': contact_page()
else: admin_page()
st.markdown('<div class="footer">∞ INFINITY THE FAMILY SALON · Ahmedabad · Appointment requests are subject to salon confirmation.</div>',unsafe_allow_html=True)
