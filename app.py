import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import re
import time
import random
from urllib.parse import urljoin, urlparse
import json

# Set page config
st.set_page_config(
    page_title="Caprae Lead Scraper",
    page_icon="🎯",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
    }
    .success-message {
        background: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
    }
</style>
""", unsafe_allow_html=True)

class LeadScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
    def extract_company_data(self, url):
        """Extract company data from a given URL"""
        try:
            time.sleep(random.uniform(1, 3))  # Rate limiting
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract basic company info
            company_data = {
                'Company': self.extract_company_name(soup, url),
                'Actions': 'Scraped',
                'Industry': self.extract_industry(soup),
                'Links': url,
                'Product/Service Category': self.extract_product_category(soup),
                'Business Type (B2B, B2B2C)': self.determine_business_type(soup),
                'Employees Count': self.extract_employees(soup),
                'Revenue': self.extract_revenue(soup),
                'Year Founded': self.extract_founded_year(soup),
                'BBB Rating': 'N/A',  # BBB rating requires specific API
                'Street': self.extract_address_component(soup, 'street'),
                'City': self.extract_address_component(soup, 'city'),
                'State': self.extract_address_component(soup, 'state'),
                'Company Phone': self.extract_phone(soup),
                'Source': urlparse(url).netloc,
                'Created Date': datetime.now().strftime('%Y-%m-%d'),
                'Updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            return company_data
            
        except Exception as e:
            st.error(f"Error scraping {url}: {str(e)}")
            return None
    
    def extract_company_name(self, soup, url):
        """Extract company name from various sources"""
        # Try title tag
        title = soup.find('title')
        if title:
            title_text = title.get_text().strip()
            # Clean up common title patterns
            for pattern in [' - ', ' | ', ' :: ']:
                if pattern in title_text:
                    return title_text.split(pattern)[0].strip()
            return title_text
        
        # Try h1 tags
        h1 = soup.find('h1')
        if h1:
            return h1.get_text().strip()
        
        # Fallback to domain name
        return urlparse(url).netloc.replace('www.', '').split('.')[0].title()
    
    def extract_industry(self, soup):
        """Extract industry information"""
        industry_keywords = [
            'industry', 'sector', 'category', 'business', 'service',
            'technology', 'software', 'consulting', 'manufacturing'
        ]
        
        # Look for meta description
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        if meta_desc:
            desc = meta_desc.get('content', '').lower()
            for keyword in industry_keywords:
                if keyword in desc:
                    # Extract context around keyword
                    words = desc.split()
                    for i, word in enumerate(words):
                        if keyword in word:
                            context = ' '.join(words[max(0, i-2):i+3])
                            return context.title()
        
        # Look in page content
        text_content = soup.get_text().lower()
        if 'software' in text_content or 'technology' in text_content:
            return 'Technology'
        elif 'consulting' in text_content:
            return 'Consulting'
        elif 'manufacturing' in text_content:
            return 'Manufacturing'
        
        return 'General Business'
    
    def extract_product_category(self, soup):
        """Extract product/service category"""
        # Look for navigation menus, service lists
        nav_items = soup.find_all(['nav', 'ul', 'li'])
        services = []
        
        for item in nav_items:
            text = item.get_text().lower()
            if any(word in text for word in ['service', 'product', 'solution']):
                services.append(text.strip())
        
        if services:
            return ', '.join(services[:3])  # Limit to first 3
        
        return 'Business Services'
    
    def determine_business_type(self, soup):
        """Determine if B2B or B2B2C"""
        text_content = soup.get_text().lower()
        
        b2b_indicators = ['enterprise', 'business', 'corporate', 'professional', 'industrial']
        b2c_indicators = ['consumer', 'personal', 'retail', 'individual', 'home']
        
        b2b_score = sum(1 for indicator in b2b_indicators if indicator in text_content)
        b2c_score = sum(1 for indicator in b2c_indicators if indicator in text_content)
        
        if b2b_score > b2c_score:
            return 'B2B'
        elif b2c_score > 0:
            return 'B2B2C'
        else:
            return 'B2B'  # Default assumption
    
    def extract_employees(self, soup):
        """Extract employee count"""
        text = soup.get_text()
        
        # Look for employee patterns
        patterns = [
            r'(\d+)[+\-\s]*employees?',
            r'team of (\d+)',
            r'staff of (\d+)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1)
        
        return 'Unknown'
    
    def extract_revenue(self, soup):
        """Extract revenue information"""
        text = soup.get_text()
        
        # Look for revenue patterns
        patterns = [
            r'\$(\d+(?:,\d{3})*(?:\.\d{2})?)\s*(?:million|billion|M|B)',
            r'revenue.*?\$(\d+(?:,\d{3})*)',
            r'\$(\d+(?:,\d{3})*(?:\.\d{2})?)\s*revenue'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return f"${match.group(1)}"
        
        return 'Unknown'
    
    def extract_founded_year(self, soup):
        """Extract founding year"""
        text = soup.get_text()
        
        patterns = [
            r'founded in (\d{4})',
            r'established (\d{4})',
            r'since (\d{4})',
            r'©\s*(\d{4})'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                year = int(match.group(1))
                if 1800 <= year <= datetime.now().year:
                    return str(year)
        
        return 'Unknown'
    
    def extract_address_component(self, soup, component):
        """Extract address components"""
        # Look for structured data
        address_selectors = [
            '[itemtype*="PostalAddress"]',
            '.address', '.location', '.contact-info'
        ]
        
        for selector in address_selectors:
            elements = soup.select(selector)
            for element in elements:
                text = element.get_text()
                if component == 'street' and re.search(r'\d+\s+\w+\s+(street|st|avenue|ave|road|rd)', text, re.IGNORECASE):
                    return text.strip()
                elif component == 'city' and not any(char.isdigit() for char in text):
                    return text.strip()
                elif component == 'state' and len(text.strip()) == 2:
                    return text.strip().upper()
        
        return 'Unknown'
    
    def extract_phone(self, soup):
        """Extract phone number"""
        text = soup.get_text()
        
        # Phone number patterns
        patterns = [
            r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
            r'\+1[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(0)
        
        return 'Unknown'

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🎯 Caprae Lead Generation Scraper</h1>
        <p>Simple & Effective Lead Data Extraction Tool</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize scraper
    if 'scraper' not in st.session_state:
        st.session_state.scraper = LeadScraper()
    
    if 'scraped_data' not in st.session_state:
        st.session_state.scraped_data = []
    
    # Sidebar
    with st.sidebar:
        st.header("📊 Scraping Options")
        
        # Input methods
        input_method = st.radio(
            "Choose input method:",
            ["Single URL", "Multiple URLs", "URL List Upload"]
        )
        
        st.markdown("---")
        st.markdown("**Current Session Stats:**")
        st.metric("URLs Scraped", len(st.session_state.scraped_data))
        
        if st.button("🗑️ Clear Data"):
            st.session_state.scraped_data = []
            st.rerun()
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("🔍 URL Input")
        
        urls_to_scrape = []
        
        if input_method == "Single URL":
            url = st.text_input("Enter company website URL:", placeholder="https://example.com")
            if url:
                urls_to_scrape = [url]
                
        elif input_method == "Multiple URLs":
            urls_text = st.text_area(
                "Enter URLs (one per line):",
                placeholder="https://example1.com\nhttps://example2.com\nhttps://example3.com"
            )
            if urls_text:
                urls_to_scrape = [url.strip() for url in urls_text.split('\n') if url.strip()]
        
        else:  # URL List Upload
            uploaded_file = st.file_uploader("Upload a text file with URLs", type="txt")
            if uploaded_file:
                urls_text = uploaded_file.read().decode('utf-8')
                urls_to_scrape = [url.strip() for url in urls_text.split('\n') if url.strip()]
        
        # Scraping controls
        if urls_to_scrape:
            st.info(f"Ready to scrape {len(urls_to_scrape)} URL(s)")
            
            col_scrape1, col_scrape2 = st.columns(2)
            
            with col_scrape1:
                if st.button("🚀 Start Scraping", type="primary"):
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    
                    for i, url in enumerate(urls_to_scrape):
                        status_text.text(f"Scraping: {url}")
                        
                        # Add protocol if missing
                        if not url.startswith(('http://', 'https://')):
                            url = 'https://' + url
                        
                        company_data = st.session_state.scraper.extract_company_data(url)
                        
                        if company_data:
                            st.session_state.scraped_data.append(company_data)
                        
                        progress_bar.progress((i + 1) / len(urls_to_scrape))
                    
                    status_text.text("✅ Scraping completed!")
                    st.rerun()
            
            with col_scrape2:
                if st.session_state.scraped_data:
                    df = pd.DataFrame(st.session_state.scraped_data)
                    csv_data = df.to_csv(index=False)
                    
                    st.download_button(
                        label="📥 Download CSV",
                        data=csv_data,
                        file_name=f"leads_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                        mime="text/csv"
                    )
    
    with col2:
        st.header("📈 Quick Stats")
        
        if st.session_state.scraped_data:
            df = pd.DataFrame(st.session_state.scraped_data)
            
            # Stats cards
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.metric("Total Companies", len(df))
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            unique_industries = df['Industry'].nunique()
            st.metric("Industries", unique_industries)
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            b2b_count = len(df[df['Business Type (B2B, B2B2C)'] == 'B2B'])
            st.metric("B2B Companies", b2b_count)
            st.markdown('</div>', unsafe_allow_html=True)
    
    # Data display
    if st.session_state.scraped_data:
        st.header("📋 Scraped Lead Data")
        
        df = pd.DataFrame(st.session_state.scraped_data)
        
        # Display options
        col_display1, col_display2, col_display3 = st.columns(3)
        
        with col_display1:
            show_all = st.checkbox("Show all columns", value=False)
        
        with col_display2:
            if not show_all:
                key_columns = st.multiselect(
                    "Select columns to display:",
                    options=df.columns.tolist(),
                    default=['Company', 'Industry', 'Business Type (B2B, B2B2C)', 'City', 'State']
                )
        
        with col_display3:
            records_per_page = st.selectbox("Records per page:", [10, 25, 50, 100], index=1)
        
        # Display dataframe
        if show_all:
            display_df = df
        else:
            display_df = df[key_columns] if key_columns else df
        
        st.dataframe(
            display_df.head(records_per_page),
            use_container_width=True,
            hide_index=True
        )
        
        # Summary insights
        with st.expander("📊 Data Insights"):
            col_insight1, col_insight2 = st.columns(2)
            
            with col_insight1:
                st.subheader("Industry Distribution")
                industry_counts = df['Industry'].value_counts().head(5)
                st.bar_chart(industry_counts)
            
            with col_insight2:
                st.subheader("Business Type Breakdown")
                business_type_counts = df['Business Type (B2B, B2B2C)'].value_counts()
                st.bar_chart(business_type_counts)
    
    else:
        st.info("👆 Enter URLs above to start scraping lead data!")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666;">
        <p>Built for Caprae Capital | Simple Lead Generation Tool</p>
        <p><em>⚡ Fast • 🎯 Accurate • 📊 Actionable</em></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()