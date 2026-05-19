#!/bin/bash

# Function to create header
create_header() {
    local title="$1"
    local subtitle="$2"
    cat << EOF
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>${title} - Atomy Pakistan</title>
    <link rel="stylesheet" href="../css/styles.css">
</head>
<body>
    <!-- Header Top -->
    <div class="header-top">
        <div class="container">
            <div class="header-links">
                <a href="../region-selector/">Region Selector</a>
                <a href="https://global.atomy.com" target="_blank">Global Site</a>
                <a href="../support/centers/">Find a Center</a>
            </div>
            <div class="header-links">
                <a href="../join/">Join Us</a>
                <a href="../signin/">Sign In</a>
                <a href="../myatomy/">My Atomy</a>
            </div>
        </div>
    </div>

    <!-- Main Header -->
    <header class="header-main">
        <div class="container">
            <a href="../index.html" class="logo">
                <span class="logo-text">ATOMY</span>
            </a>
            
            <nav>
                <ul class="nav-menu">
                    <li>
                        <a href="../category/">Shopping Mall</a>
                        <ul class="nav-submenu">
                            <li><a href="../category/?dispCtgNo=2506003558">Beauty</a></li>
                            <li><a href="../category/?dispCtgNo=2506003559">Health</a></li>
                            <li><a href="../category/?dispCtgNo=2506003560">Personal Care</a></li>
                            <li><a href="../category/?dispCtgNo=2506003561">Living/Home</a></li>
                            <li><a href="../category/?dispCtgNo=2506003562">Food & Beverages</a></li>
                        </ul>
                    </li>
                    <li>
                        <a href="../about/">About Atomy</a>
                        <ul class="nav-submenu">
                            <li><a href="../about/history/">History</a></li>
                            <li><a href="../about/philosophy/">Philosophy</a></li>
                            <li><a href="../about/awards/">Awards</a></li>
                            <li><a href="../about/park/">Atomy Park</a></li>
                        </ul>
                    </li>
                    <li>
                        <a href="../compensation/">Business</a>
                        <ul class="nav-submenu">
                            <li><a href="../compensation/">Compensation Plan</a></li>
                            <li><a href="../myoffice/">My Office</a></li>
                        </ul>
                    </li>
                    <li>
                        <a href="../events/">Events</a>
                        <ul class="nav-submenu">
                            <li><a href="../events/success-academy/">Success Academy</a></li>
                            <li><a href="../events/webinar/">Webinars</a></li>
                        </ul>
                    </li>
                    <li>
                        <a href="../guide/">User Guide</a>
                        <ul class="nav-submenu">
                            <li><a href="../guide/membership/">Membership</a></li>
                            <li><a href="../guide/ordering/">How to Order</a></li>
                        </ul>
                    </li>
                    <li>
                        <a href="../support/">Customer Service</a>
                        <ul class="nav-submenu">
                            <li><a href="../support/contact/">Contact Us</a></li>
                            <li><a href="../support/faq/">FAQ</a></li>
                            <li><a href="../announcements/">Notices</a></li>
                        </ul>
                    </li>
                </ul>
            </nav>

            <div class="header-actions">
                <div class="search-box">
                    <input type="text" placeholder="Search products...">
                    <button type="submit">🔍</button>
                </div>
                <a href="../cart/" class="btn btn-primary">Cart (0)</a>
            </div>
        </div>
    </header>

    <!-- Page Header -->
    <div class="page-header">
        <div class="container">
            <h1 class="page-title">${title}</h1>
            ${subtitle:+<p class="page-subtitle">${subtitle}</p>}
            <div class="breadcrumb">
                <a href="../index.html">Home</a>
                <span>/</span>
                <span>${title}</span>
            </div>
        </div>
    </div>

    <!-- Content Area -->
    <div class="content-area">
        <div class="container">
EOF
}

# Function to create footer
create_footer() {
    cat << 'EOF'
        </div>
    </div>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-grid">
                <div class="footer-section">
                    <h4>About Atomy</h4>
                    <ul>
                        <li><a href="../about/">Company Info</a></li>
                        <li><a href="../about/history/">History</a></li>
                        <li><a href="../about/philosophy/">Philosophy</a></li>
                        <li><a href="../about/awards/">Awards</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h4>Shopping Mall</h4>
                    <ul>
                        <li><a href="../category/">All Products</a></li>
                        <li><a href="../promotions/">Promotions</a></li>
                        <li><a href="../hemohim/">HemoHIM</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h4>Business</h4>
                    <ul>
                        <li><a href="../compensation/">Compensation Plan</a></li>
                        <li><a href="../myoffice/">My Office</a></li>
                        <li><a href="../events/">Events</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h4>Customer Service</h4>
                    <ul>
                        <li><a href="../support/contact/">Contact Us</a></li>
                        <li><a href="../support/faq/">FAQ</a></li>
                        <li><a href="../announcements/">Notices</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h4>Legal</h4>
                    <ul>
                        <li><a href="../legal/terms/">Terms & Conditions</a></li>
                        <li><a href="../legal/privacy/">Privacy Policy</a></li>
                        <li><a href="../legal/refund/">Refund Policy</a></li>
                    </ul>
                </div>
            </div>
            <div class="footer-bottom">
                <p class="footer-copyright">© 2024 Atomy Pakistan. All rights reserved.</p>
            </div>
        </div>
    </footer>
    <script src="../js/main.js"></script>
</body>
</html>
EOF
}

echo "Generating all pages..."

# Create About page
mkdir -p about
create_header "About Atomy" "Leading Direct Marketing Company" > about/index.html
cat >> about/index.html << 'EOF'
            <div class="card">
                <h2 class="card-title">Welcome to Atomy</h2>
                <p class="card-body">
                    Atomy is a leading direct marketing company committed to providing absolute quality products at absolute prices. 
                    Founded with the vision of becoming a global leader in the industry, we have grown to serve millions of customers worldwide.
                </p>
            </div>
            <div class="category-grid mt-4">
                <a href="history/" class="category-card">
                    <div class="category-info">
                        <h3 class="category-name">Our History</h3>
                        <p class="category-count">Journey through time</p>
                    </div>
                </a>
                <a href="philosophy/" class="category-card">
                    <div class="category-info">
                        <h3 class="category-name">Philosophy</h3>
                        <p class="category-count">Absolute Quality, Absolute Price</p>
                    </div>
                </a>
                <a href="awards/" class="category-card">
                    <div class="category-info">
                        <h3 class="category-name">Awards</h3>
                        <p class="category-count">Recognition & Certifications</p>
                    </div>
                </a>
                <a href="park/" class="category-card">
                    <div class="category-info">
                        <h3 class="category-name">Atomy Park</h3>
                        <p class="category-count">Our Headquarters</p>
                    </div>
                </a>
            </div>
EOF
create_footer >> about/index.html

echo "Created about/index.html"
