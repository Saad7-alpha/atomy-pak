#!/usr/bin/env python3
import os

def create_header(title, subtitle="", depth=1):
    paths = "../" * depth
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - Atomy Pakistan</title>
    <link rel="stylesheet" href="{paths}css/styles.css">
</head>
<body>
    <div class="header-top">
        <div class="container">
            <div class="header-links">
                <a href="{paths}region-selector/">Region Selector</a>
                <a href="https://global.atomy.com" target="_blank">Global Site</a>
                <a href="{paths}support/centers/">Find a Center</a>
            </div>
            <div class="header-links">
                <a href="{paths}join/">Join Us</a>
                <a href="{paths}signin/">Sign In</a>
                <a href="{paths}myatomy/">My Atomy</a>
            </div>
        </div>
    </div>
    <header class="header-main">
        <div class="container">
            <a href="{paths}index.html" class="logo"><span class="logo-text">ATOMY</span></a>
            <nav><ul class="nav-menu">
                <li><a href="{paths}category/">Shopping Mall</a></li>
                <li><a href="{paths}about/">About Atomy</a></li>
                <li><a href="{paths}compensation/">Business</a></li>
                <li><a href="{paths}events/">Events</a></li>
                <li><a href="{paths}guide/">User Guide</a></li>
                <li><a href="{paths}support/">Customer Service</a></li>
            </ul></nav>
            <div class="header-actions">
                <div class="search-box"><input type="text" placeholder="Search..."><button>🔍</button></div>
                <a href="{paths}cart/" class="btn btn-primary">Cart</a>
            </div>
        </div>
    </header>
    <div class="page-header"><div class="container">
        <h1 class="page-title">{title}</h1>
        {f'<p class="page-subtitle">{subtitle}</p>' if subtitle else ''}
        <div class="breadcrumb"><a href="{paths}index.html">Home</a><span>/</span><span>{title}</span></div>
    </div></div>
    <div class="content-area"><div class="container">
'''

footer = '''    </div></div>
    <footer class="footer"><div class="container">
        <div class="footer-grid">
            <div class="footer-section"><h4>About</h4><ul><li><a href="../about/">Company</a></li><li><a href="../legal/terms/">Terms</a></li></ul></div>
            <div class="footer-section"><h4>Shop</h4><ul><li><a href="../category/">Products</a></li><li><a href="../promotions/">Promotions</a></li></ul></div>
            <div class="footer-section"><h4>Support</h4><ul><li><a href="../support/contact/">Contact</a></li><li><a href="../support/faq/">FAQ</a></li></ul></div>
        </div>
        <div class="footer-bottom"><p class="footer-copyright">© 2024 Atomy Pakistan</p></div>
    </div></footer>
    <script src="../js/main.js"></script>
</body></html>
'''

pages = [
    ('about/index.html', 'About Atomy', 'Leading Direct Marketing Company', '<div class="card"><h2 class="card-title">Welcome to Atomy</h2><p class="card-body">Atomy provides absolute quality products at absolute prices.</p></div><div class="category-grid mt-4"><a href="history/" class="category-card"><div class="category-info"><h3 class="category-name">History</h3></div></a><a href="philosophy/" class="category-card"><div class="category-info"><h3 class="category-name">Philosophy</h3></div></a><a href="awards/" class="category-card"><div class="category-info"><h3 class="category-name">Awards</h3></div></a><a href="park/" class="category-card"><div class="category-info"><h3 class="category-name">Atomy Park</h3></div></a></div>'),
    ('about/history/index.html', 'Company History', 'Our Journey', '<div class="timeline"><div class="timeline-item"><div class="timeline-dot"></div><div class="timeline-year">2009</div><div class="timeline-content"><h4>Founded</h4></div></div><div class="timeline-item"><div class="timeline-dot"></div><div class="timeline-year">2020</div><div class="timeline-content"><h4>Pakistan Launch</h4></div></div></div>'),
    ('about/philosophy/index.html', 'Philosophy', 'Absolute Quality, Absolute Price', '<div class="card"><h2 class="card-title">Our Philosophy</h2><p class="card-body">Quality should be accessible to everyone.</p></div>'),
    ('about/awards/index.html', 'Awards', 'Recognition of Excellence', '<div class="product-grid"><div class="card text-center"><h3>🏆 Best Company 2023</h3></div><div class="card text-center"><h3>⭐ ISO Certified</h3></div></div>'),
    ('about/park/index.html', 'Atomy Park', 'Global Headquarters', '<div class="card"><h2 class="card-title">Atomy Park & Songnisan Forest</h2><p class="card-body">Our beautiful headquarters in nature.</p></div>'),
    ('category/index.html', 'All Products', 'Browse Collection', '<div class="product-grid"><div class="product-card"><div class="product-image" style="background:#f5f5f5;display:flex;align-items:center;justify-content:center;font-size:64px;">🧴</div><div class="product-info"><h3 class="product-name">HemoHIM G&</h3><p class="product-price">£45.00</p><a href="../cart/" class="btn btn-primary btn-sm w-100">Add to Cart</a></div></div></div>'),
    ('promotions/index.html', 'Promotions', 'Special Offers', '<div class="promotion-banner"><h2 class="promotion-title">Monthly Special</h2><p class="promotion-description">Up to 30% off!</p></div>'),
    ('hemohim/index.html', 'HemoHIM G&', 'Premium Supplement', '<div class="card"><h2 class="card-title">HemoHIM G&</h2><p class="card-body">Supports immune system and wellness.</p><p class="product-price">£45.00</p><a href="../cart/" class="btn btn-primary btn-lg">Add to Cart</a></div>'),
    ('cart/index.html', 'Shopping Cart', 'Your Items', '<div class="card"><table class="table"><thead><tr><th>Product</th><th>Price</th><th>Qty</th></tr></thead><tbody><tr><td>HemoHIM G&</td><td>£45.00</td><td>1</td></tr></tbody></table></div>'),
    ('compensation/index.html', 'Compensation Plan', 'Build Your Business', '<div class="card"><h2 class="card-title">Compensation Plan</h2><p class="card-body">Fair and rewarding structure.</p></div><div class="category-grid mt-4"><a href="pdf/" class="category-card"><div class="category-info"><h3 class="category-name">Download PDF</h3></div></a></div>'),
    ('myoffice/index.html', 'My Office', 'Member Dashboard', '<div class="alert alert-info">Please log in to access your dashboard.</div><div class="text-center"><a href="../signin/" class="btn btn-primary btn-lg">Sign In</a></div>'),
    ('events/index.html', 'Events', 'Upcoming Events', '<div class="card"><h3 class="card-title">Success Academy - London</h3><p class="card-body">📅 March 15, 2024</p><a href="success-academy/" class="btn btn-primary btn-sm">Register</a></div>'),
    ('guide/index.html', 'User Guide', 'Getting Started', '<div class="category-grid"><a href="membership/" class="category-card"><div class="category-info"><h3 class="category-name">Become a Member</h3></div></a><a href="ordering/" class="category-card"><div class="category-info"><h3 class="category-name">How to Order</h3></div></a></div>'),
    ('support/index.html', 'Customer Service', 'We Are Here to Help', '<div class="category-grid"><a href="contact/" class="category-card"><div class="category-info"><h3 class="category-name">Contact Us</h3></div></a><a href="faq/" class="category-card"><div class="category-info"><h3 class="category-name">FAQ</h3></div></a><a href="shipping/" class="category-card"><div class="category-info"><h3 class="category-name">Shipping</h3></div></a></div>'),
    ('join/index.html', 'Join Us', 'Become a Member', '<div class="card"><h2 class="card-title">Start Your Journey</h2><div class="text-center mt-4"><a href="step1/" class="btn btn-primary btn-lg">Begin Registration</a></div></div>'),
    ('signin/index.html', 'Sign In', 'Access Account', '<div class="card" style="max-width:400px;margin:0 auto;"><form><div class="form-group"><label class="form-label">Member ID</label><input type="text" class="form-control"></div><div class="form-group"><label class="form-label">Password</label><input type="password" class="form-control"></div><button class="btn btn-primary w-100">Sign In</button></form></div>'),
    ('myatomy/index.html', 'My Atomy', 'Personal Dashboard', '<div class="alert alert-info">Please log in.</div><div class="text-center"><a href="../signin/" class="btn btn-primary btn-lg">Sign In</a></div>'),
    ('announcements/index.html', 'Announcements', 'Latest News', '<div class="card"><h3 class="card-title">New Product Launch</h3><p class="card-body">Exciting products coming soon!</p></div>'),
    ('search/index.html', 'Search', 'Find Products', '<div class="form-group"><input type="text" class="form-control" placeholder="Search products..."></div>'),
    ('legal/terms/index.html', 'Terms and Conditions', '', '<div class="card"><h2 class="card-title">Terms and Conditions</h2><p class="card-body">Important legal information.</p></div>'),
    ('legal/privacy/index.html', 'Privacy Notice', '', '<div class="card"><h2 class="card-title">Privacy Notice</h2><p class="card-body">Your privacy is important to us.</p></div>'),
    ('legal/refund/index.html', 'Refund Policy', '', '<div class="card"><h2 class="card-title">Refund Policy</h2><p class="card-body">Our refund policy details.</p></div>'),
]

base_dir = '/workspace/atomy-pk'
for filepath, title, subtitle, content in pages:
    full_path = os.path.join(base_dir, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    depth = filepath.count('/')
    header = create_header(title, subtitle, depth)
    adj_footer = footer.replace('../', '../' * depth)
    with open(full_path, 'w') as f:
        f.write(header + content + adj_footer)
    print(f"Created: {filepath}")

print(f"\n✅ Created {len(pages)} pages!")
