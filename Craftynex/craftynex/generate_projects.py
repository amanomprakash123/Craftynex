import re
import os

css_additions = """
/* Enhanced Catalog Card Aesthetics */
.catalog-card {
  display: flex;
  flex-direction: column;
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  overflow: hidden;
  transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
  padding: 0;
  position: relative;
}
.catalog-card:hover {
  transform: translateY(-5px);
  border-color: var(--cyan);
  box-shadow: 0 10px 30px -10px rgba(0, 240, 255, 0.15);
}
.catalog-card img {
  width: 100%;
  height: 180px;
  object-fit: cover;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  margin: 0;
}
.catalog-card .card-body {
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  flex-grow: 1;
}
.catalog-card .catalog-tag {
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: rgba(0, 0, 0, 0.7);
  backdrop-filter: blur(4px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  padding: 0.3rem 0.8rem;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: 700;
}
.catalog-card h3 {
  margin-top: 0;
  font-size: 1.25rem;
  line-height: 1.3;
}
.catalog-card .price-row {
  margin-top: auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-top: 1.2rem;
  border-top: 1px solid rgba(255, 255, 255, 0.05);
}
.catalog-card .price {
  font-size: 1.4rem;
  color: var(--cyan);
  margin: 0;
}
.button-buy {
  background: linear-gradient(135deg, var(--cyan), var(--blue));
  color: #fff;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.6rem 1.2rem;
  border-radius: 8px;
  font-weight: 600;
  text-decoration: none;
  transition: filter 0.3s ease, transform 0.2s ease;
}
.button-buy:hover {
  filter: brightness(1.1);
  transform: scale(1.02);
}
.button-buy svg {
  width: 18px;
  height: 18px;
}
"""

with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

if '.catalog-card {' in css:
    css = re.sub(r'\.catalog-card \{[^}]+\}', '', css)
if '.catalog-card img {' in css:
    css = re.sub(r'\.catalog-card img \{[^}]+\}', '', css)
if '.catalog-tag {' in css:
    css = re.sub(r'\.catalog-tag \{[^}]+\}', '', css)

if '/* Enhanced Catalog Card Aesthetics */' not in css:
    css += '\n' + css_additions

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css)

projects = [
    ('Tree Census System', 'Operations', 'Track urban tree data, species, health, and geolocation mapping.', ['Tree tagging & mapping', 'Health & age analytics', 'Govt reporting dashboard'], 3299, 'https://images.unsplash.com/photo-1542601906990-b4d3fb778b09?w=900&auto=format&fit=crop&q=80', 'tree-census'),
    ('Crop Guard: Disease Prediction', 'AgriTech', 'AI-driven crop disease prediction and pesticide recommendation.', ['Leaf image scanning', 'Disease diagnosis', 'Treatment suggestions'], 3999, 'https://images.unsplash.com/photo-1625246333195-78d9c38ad449?w=900&auto=format&fit=crop&q=80', 'crop-guard'),
    ('ERP HR & Payroll System', 'SaaS', 'Comprehensive human resources, attendance, leaves, and payroll management.', ['Employee portal', 'Automated payslips', 'Leave tracking'], 4499, 'https://images.unsplash.com/photo-1552664730-d307ca884978?w=900&auto=format&fit=crop&q=80', 'erp-hr'),
    ('Smart Inventory Management System', 'Operations', 'Track products, stock movement, suppliers, alerts, and reports.', ['Inventory dashboard', 'Low-stock alerts', 'Supplier records'], 2999, 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=900&auto=format&fit=crop&q=80', 'inventory'),
    ('AI Resume Analyzer and ATS', 'AI', 'Analyze resumes, score ATS quality, and recommend improvements.', ['Resume upload', 'Keyword score', 'Improvement report'], 1999, 'https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=900&auto=format&fit=crop&q=80', 'resume-ai'),
    ('Online Food Delivery Android App', 'Mobile', 'Food catalog, cart, orders, delivery status, and admin control.', ['Restaurant listing', 'Cart checkout', 'Order tracking'], 3499, 'https://images.unsplash.com/photo-1551650975-87deedd944c3?w=900&auto=format&fit=crop&q=80', 'food-app'),
    ('E-Learning Platform With Admin', 'Learning', 'Courses, lessons, quizzes, student progress, certificates.', ['Course modules', 'Quiz system', 'Admin dashboard'], 4199, 'https://images.unsplash.com/photo-1509062522246-3755977927d7?w=900&auto=format&fit=crop&q=80', 'elearning'),
    ('Hospital Management System', 'Healthcare', 'Appointments, patient records, doctor schedules, and billing.', ['Patient profiles', 'Doctor schedule', 'Clinic reports'], 3799, 'https://images.unsplash.com/photo-1586773860418-d37222d8fce3?w=900&auto=format&fit=crop&q=80', 'hospital'),
    ('Social Media Analytics Dashboard', 'Analytics', 'Track campaigns, engagement, audience insights, and content.', ['Metrics dashboard', 'Charts & filters', 'Export reports'], 2499, 'https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=900&auto=format&fit=crop&q=80', 'social-analytics'),
    ('Customer Support Chatbot', 'Chatbot', 'Automated support, FAQs, lead capture, escalation, and admin logs.', ['FAQ flow', 'Lead capture', 'Conversation logs'], 2299, 'https://images.unsplash.com/photo-1531746790731-6c087fecd65a?w=900&auto=format&fit=crop&q=80', 'chatbot'),
    ('Personal Finance Tracker', 'Finance', 'Track expenses, budgets, categories, charts, and monthly reports.', ['Expense logs', 'Budget alerts', 'Monthly charts'], 2799, 'https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=900&auto=format&fit=crop&q=80', 'finance'),
    ('IoT Smart Home Automation', 'IoT', 'Control devices, monitor sensors, automate scenes, and logs.', ['Device dashboard', 'Automation rules', 'Sensor history'], 4499, 'https://images.unsplash.com/photo-1558002038-1055907df827?w=900&auto=format&fit=crop&q=80', 'iot-home'),
    ('360 Virtual Property Tour', 'Real Estate', 'Show properties with virtual navigation, gallery, inquiries.', ['360 preview concept', 'Property listing', 'Inquiry capture'], 3999, 'https://images.unsplash.com/photo-1560518883-ce09059eeffa?w=900&auto=format&fit=crop&q=80', 'property-tour'),
    ('E-Commerce Marketplace', 'E-Commerce', 'Multi-vendor platform for selling products online with payments.', ['Vendor portal', 'Product variants', 'Cart & checkout'], 4999, 'https://images.unsplash.com/photo-1563013544-824ae1b704d3?w=900&auto=format&fit=crop&q=80', 'ecommerce'),
    ('Gym Management System', 'Fitness', 'Membership tracking, trainer schedules, billing, and progress.', ['Member profiles', 'Plan renewals', 'Trainer allocation'], 2899, 'https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=900&auto=format&fit=crop&q=80', 'gym-crm'),
    ('Online Voting System', 'Security', 'Secure voting application with real-time tally and cryptography.', ['Voter auth', 'Encrypted ballot', 'Live results'], 3199, 'https://images.unsplash.com/photo-1540910419892-4a36d2c3266c?w=900&auto=format&fit=crop&q=80', 'voting'),
    ('Fleet Tracking & Logistics', 'Operations', 'Real-time vehicle tracking, route optimization, and delivery logs.', ['Live map tracking', 'Driver assign', 'Delivery proof'], 4299, 'https://images.unsplash.com/photo-1586528116311-ad8ed7c1590f?w=900&auto=format&fit=crop&q=80', 'fleet'),
    ('Event Ticket Booking', 'Events', 'Browse events, select seats, book tickets, and generate QR codes.', ['Seat map', 'QR tickets', 'Event creation'], 3599, 'https://images.unsplash.com/photo-1492684223066-81342ee5ff30?w=900&auto=format&fit=crop&q=80', 'tickets'),
    ('Blood Bank Portal', 'Healthcare', 'Donor registration, blood group search, and inventory tracking.', ['Donor profiles', 'Request alerts', 'Stock levels'], 2199, 'https://images.unsplash.com/photo-1615461066841-6116e61058f4?w=900&auto=format&fit=crop&q=80', 'blood-bank'),
    ('Library Management Software', 'Education', 'Book issuance, return tracking, fines, and student portal.', ['Book catalog', 'Barcode scan', 'Late fee calc'], 1899, 'https://images.unsplash.com/photo-1507842217343-583bb7270b66?w=900&auto=format&fit=crop&q=80', 'library'),
    ('Alumni Tracking Portal', 'Education', 'Connect graduates, post jobs, plan events, and raise funds.', ['Alumni directory', 'Job board', 'Donation gateway'], 2499, 'https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=900&auto=format&fit=crop&q=80', 'alumni'),
    ('Student Attendance App', 'AI', 'Face recognition based attendance tracking for schools/colleges.', ['Camera integration', 'Daily reports', 'Absence alerts'], 3699, 'https://images.unsplash.com/photo-1577896851231-70ef18881754?w=900&auto=format&fit=crop&q=80', 'attendance-ai'),
    ('Weather Forecast Dashboard', 'Data', 'Live weather updates, interactive maps, and 7-day forecasts.', ['API integration', 'Hourly graphs', 'Location search'], 1599, 'https://images.unsplash.com/photo-1504608524841-42ce6c20b00c?w=900&auto=format&fit=crop&q=80', 'weather'),
    ('Task Management Kanban', 'Productivity', 'Drag-and-drop task boards, assignments, and deadlines.', ['Custom boards', 'Team roles', 'Activity log'], 2799, 'https://images.unsplash.com/photo-1611224923853-80b023f02d71?w=900&auto=format&fit=crop&q=80', 'kanban'),
    ('Taxi Booking App', 'Mobile', 'Ride requests, driver acceptance, live tracking, and fare calc.', ['Rider/Driver apps', 'Live GPS', 'Fare estimation'], 4599, 'https://images.unsplash.com/photo-1549317661-bd32c8ce0db2?w=900&auto=format&fit=crop&q=80', 'taxi'),
    ('Online Auction System', 'E-Commerce', 'Live bidding, bid history, product timers, and winner alerts.', ['Live bid sync', 'Item countdown', 'Auto-checkout'], 3899, 'https://images.unsplash.com/photo-1574510008544-7f893e38708c?w=900&auto=format&fit=crop&q=80', 'auction'),
    ('Freelance Service Marketplace', 'SaaS', 'Post jobs, place bids, handle escrow, and leave reviews.', ['Client/Freelancer roles', 'Milestone payments', 'Messaging'], 4899, 'https://images.unsplash.com/photo-1517245386807-bb43f82c33c4?w=900&auto=format&fit=crop&q=80', 'freelance'),
    ('Pharmacy POS System', 'Healthcare', 'Medicine sales, expiry tracking, prescription upload, and stock.', ['Billing terminal', 'Expiry alerts', 'Inventory batch'], 3299, 'https://images.unsplash.com/photo-1587854692152-cbe660dbde88?w=900&auto=format&fit=crop&q=80', 'pharmacy'),
    ('Online Quiz Platform', 'Education', 'Create exams, timer enforcement, automated grading, and certs.', ['Question banks', 'Live exam timer', 'Instant results'], 2599, 'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=900&auto=format&fit=crop&q=80', 'quiz'),
    ('Restaurant POS System', 'Operations', 'Table management, kitchen display, billing, and tax reports.', ['Table mapping', 'KOT printing', 'Daily sales'], 3499, 'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=900&auto=format&fit=crop&q=80', 'restaurant')
]

cards_html = ""
for p in projects:
    cards_html += f'''<article class="catalog-card reveal">
  <img src="{p[5]}" alt="{p[0]}">
  <span class="catalog-tag">{p[1]}</span>
  <div class="card-body">
    <h3>{p[0]}</h3>
    <p>{p[2]}</p>
    <ul class="feature-list">
      <li>{p[3][0]}</li>
      <li>{p[3][1]}</li>
      <li>{p[3][2]}</li>
    </ul>
    <div class="price-row">
      <strong class="price">Rs. {p[4]:,}</strong>
      <a class="button-buy" href="https://rzp.io/l/craftynex-{p[6]}" target="_blank" rel="noopener">
        <svg viewBox="0 0 24 24"><circle cx="9" cy="21" r="1" fill="currentColor"></circle><circle cx="20" cy="21" r="1" fill="currentColor"></circle><path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path></svg>
        Add to Cart
      </a>
    </div>
  </div>
</article>\\n'''

with open('prjct.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = re.sub(r'<div class="catalog-grid">.*?</div></section>', f'<div class="catalog-grid">\\n{cards_html}</div></section>', html, flags=re.DOTALL)

with open('prjct.html', 'w', encoding='utf-8') as f:
    f.write(html)
