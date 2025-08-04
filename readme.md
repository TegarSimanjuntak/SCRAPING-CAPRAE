# 🎯 Caprae Lead Generation Scraper

A simple yet powerful lead generation tool built for Caprae Capital's AI-Readiness Pre-Screening Challenge. This tool extracts comprehensive company data from websites to help identify and qualify potential leads for business development.

## 📋 Table of Contents
- [Features](#-features)
- [Data Fields Extracted](#-data-fields-extracted)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Technical Approach](#-technical-approach)
- [Limitations](#-limitations)
- [Future Enhancements](#-future-enhancements)

## ✨ Features

### Core Functionality
- **Multi-Input Support**: Single URL, multiple URLs, or file upload
- **Real-time Scraping**: Live progress tracking with status updates
- **Smart Data Extraction**: Intelligent parsing using multiple extraction strategies
- **Export Capabilities**: Download results as CSV for CRM integration
- **Analytics Dashboard**: Quick insights and data visualization
- **Rate Limiting**: Built-in delays to prevent IP blocking

### User Experience
- **Clean Interface**: Modern, intuitive Streamlit-based UI
- **Progress Tracking**: Visual progress bars and status indicators
- **Error Handling**: Graceful handling of failed requests
- **Session Management**: Persistent data during session
- **Responsive Design**: Works well on different screen sizes

## 📊 Data Fields Extracted

The tool extracts the following company information:

| Field | Description | Extraction Method |
|-------|-------------|-------------------|
| **Company** | Company name | Title tags, H1 tags, domain parsing |
| **Actions** | Status tracking | System generated |
| **Industry** | Business sector | Meta descriptions, content analysis |
| **Links** | Source URL | Direct capture |
| **Product/Service Category** | Service offerings | Navigation menus, content parsing |
| **Business Type** | B2B/B2B2C classification | Keyword analysis |
| **Employees Count** | Team size | Pattern matching in content |
| **Revenue** | Financial information | Financial data extraction |
| **Year Founded** | Establishment year | Date pattern recognition |
| **BBB Rating** | Business rating | Placeholder (requires API) |
| **Street** | Street address | Structured data parsing |
| **City** | City location | Address component extraction |
| **State** | State/Province | Geographic data parsing |
| **Company Phone** | Contact number | Phone pattern matching |
| **Source** | Data source domain | URL parsing |
| **Created Date** | Record creation | Timestamp |
| **Updated** | Last modification | Timestamp |

## 🚀 Installation

### Prerequisites
- **Python 3.8 or higher**
- **pip package manager**
- **Internet connection** for web scraping

### Setup Instructions

1. **Clone the repository:**
```bash
git clone <repository-url>
cd caprae-lead-scraper
```

2. **Create virtual environment (recommended):**
```bash
# Using Python's built-in venv module
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run the Python/Streamlit application:**
```bash
streamlit run app.py
```

5. **Access the web application:**
Open your browser and navigate to `http://localhost:8501`

## 📖 Usage

### Basic Usage

1. **Single URL Scraping:**
   - Select "Single URL" in the sidebar
   - Enter the company website URL
   - Click "🚀 Start Scraping"

2. **Multiple URLs:**
   - Select "Multiple URLs"
   - Enter URLs one per line in the text area
   - Click "🚀 Start Scraping"

3. **File Upload:**
   - Select "URL List Upload"
   - Upload a .txt file with URLs (one per line)
   - Click "🚀 Start Scraping"

### Advanced Features

- **Data Filtering**: Select specific columns to display
- **Export Options**: Download results as CSV
- **Analytics**: View industry distribution and business type breakdown
- **Session Management**: Data persists during your session

### Example URLs to Test
```
https://stripe.com
https://slack.com
https://zoom.us
https://notion.so
https://airtable.com
```

## 📁 Project Structure

```
caprae-lead-scraper/
│
├── app.py                 # Main Streamlit application (Python)
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation (Markdown)
│
└── data/                 # Sample data (optional)
    └── sample_urls.txt   # Example URL list (Text)
```

### Core Files

- **`app.py`** (Python): Main application with LeadScraper class and Streamlit UI
- **`requirements.txt`** (Text): pip dependencies for Python environment
- **`README.md`** (Markdown): Comprehensive project documentation

## 🔧 Technical Approach

### Programming Language & Stack

- **Language**: Python 3.8+
- **Framework**: Streamlit (Web UI)
- **Libraries**: 
  - `requests` - HTTP requests handling
  - `beautifulsoup4` - HTML parsing and extraction
  - `pandas` - Data manipulation and analysis
  - `re` - Regular expressions for pattern matching
  - `datetime` - Timestamp handling
  - `urllib.parse` - URL parsing utilities

### Data Extraction Strategy

The tool uses a multi-layered approach for data extraction:

1. **HTML Parsing**: BeautifulSoup for structured data extraction
2. **Pattern Matching**: Regex patterns for specific data types
3. **Content Analysis**: Keyword-based classification
4. **Fallback Methods**: Multiple extraction strategies per field

### Key Technical Decisions

- **Python/Streamlit Stack**: Chosen for rapid development and clean UI
- **Session-based Storage**: In-memory data storage (no localStorage)
- **Rate Limiting**: Random delays between requests (1-3 seconds)
- **Error Resilience**: Comprehensive try-catch blocks
- **Object-Oriented Design**: Modular LeadScraper class architecture

### Performance Considerations

- **Timeout Handling**: 10-second request timeout
- **Memory Efficiency**: Streaming data processing
- **User Feedback**: Real-time progress indicators
- **Resource Management**: Proper session cleanup

## ⚠️ Limitations

### Technical Limitations
- **JavaScript-heavy Sites**: Limited support for SPAs
- **CAPTCHA Protection**: Cannot bypass CAPTCHA systems
- **Rate Limiting**: May be blocked by aggressive anti-bot measures
- **Data Accuracy**: Dependent on website structure and content

### Scope Limitations
- **BBB Ratings**: Requires external API integration
- **Financial Data**: Limited availability on public websites
- **Real-time Verification**: No data validation against external sources
- **Geographic Precision**: Address parsing may be imprecise

## 🚀 Future Enhancements

### Immediate Improvements
- [ ] Add proxy rotation for better success rates
- [ ] Implement JavaScript rendering with Selenium
- [ ] Add data validation and cleaning
- [ ] Integrate with external APIs (BBB, financial data)

### Advanced Features
- [ ] Machine learning for better data classification
- [ ] CRM integration (Salesforce, HubSpot)
- [ ] Automated lead scoring
- [ ] Email finder integration
- [ ] Social media profile detection

### Scalability Enhancements
- [ ] Database storage integration
- [ ] API endpoint creation
- [ ] Batch processing capabilities
- [ ] Cloud deployment options

## 📈 Business Value

This tool addresses key business needs:

- **Time Efficiency**: Automates manual lead research
- **Data Quality**: Consistent data format and structure
- **Scalability**: Handle multiple leads simultaneously
- **Cost Reduction**: Reduces need for expensive lead generation services
- **Integration Ready**: CSV export for easy CRM import

## 🎯 Alignment with Caprae Capital

This project demonstrates:

- **Character**: Ethical scraping practices with rate limiting
- **Courage**: Tackling complex web scraping challenges
- **Creativity**: Innovative multi-strategy extraction approach
- **Business Acumen**: Focus on actionable lead generation data

## 📞 Support

For questions or issues:
1. Check the limitations section above
2. Verify your internet connection and URL accessibility
3. Ensure proper Python environment setup

## 📄 License

This project is created for Caprae Capital's interview process and is intended for evaluation purposes.

---

**Built with ❤️ for Caprae Capital's AI-Readiness Challenge**

*"To become a legend, you must take down legends" - Embracing the challenge of building better lead generation tools.*