# 🔍 LinkedIn Profile & Company Scraper

A powerful, respectful web scraper for extracting publicly visible information from LinkedIn profiles and company pages.

## ✨ Features

- 🏢 **Dual Mode**: Scrapes both company pages and individual profiles
- 📊 **Rich Data Extraction**: Name, headline, followers, posts, address, email, and summary
- 💾 **Multiple Output Formats**: CSV and JSON for maximum flexibility
- 🔄 **Retry Logic**: Automatic retry with exponential backoff
- ⏱️ **Rate Limiting**: Polite random delays (3-7.5s) between requests
- 🛡️ **Error Handling**: Graceful failure handling with detailed logging
- 🌐 **Guest Access**: No authentication required

## 📋 Requirements

```bash
pip install requests beautifulsoup4
```

## 🚀 Quick Start

### 1. Create URL List

Create a `url.txt` file with LinkedIn URLs (one per line):

```
https://www.linkedin.com/company/microsoft/
https://www.linkedin.com/company/google/
https://www.linkedin.com/in/williamhgates/
```

### 2. Run the Scraper

```bash
python main2.py url.txt
```

### 3. View Results

Results are saved in two formats:
- `profiles.csv` - Spreadsheet-friendly format
- `profiles.json` - Pretty-printed JSON

## 📊 Extracted Data Fields

| Field | Description | Example |
|-------|-------------|---------|
| **URL** | LinkedIn page URL | `https://www.linkedin.com/company/microsoft/` |
| **Name** | Company/person name | `Microsoft` |
| **Headline** | Industry or job title | `Software Development` |
| **Followers** | Follower count | `26,877,933` |
| **Posts** | Number of posts | `1,234` |
| **Address** | Physical address | `1 Microsoft Way, Redmond, WA 98052` |
| **Email** | Contact email | `contact@example.com` |
| **Summary** | About/description | Company mission and description |

## 📁 Project Structure

```
Scraper/
├── main.py          # Simple single-URL scraper
├── main2.py         # Advanced batch scraper (recommended)
├── url.txt          # Input URLs
├── profiles.csv     # CSV output
├── profiles.json    # JSON output
└── README.md        # Documentation
```

## 🔧 Configuration

Edit constants in `main2.py`:

```python
TIMEOUT = 15          # Request timeout in seconds
MAX_RETRIES = 2       # Number of retry attempts
```

Adjust rate limiting:

```python
delay = random.uniform(3.0, 7.5)  # Random delay between requests
```

## 📖 Usage Examples

### Basic Usage

```bash
python main2.py url.txt
```

### Sample Output

```
[1/3] Fetching: https://www.linkedin.com/company/microsoft/
  ✓ Microsoft
  sleeping 5.2s
[2/3] Fetching: https://www.linkedin.com/company/google/
  ✓ Google
  sleeping 4.8s
[3/3] Fetching: https://www.linkedin.com/company/amazon/
  ✓ Amazon

Done. 3 profiles written to:
  - profiles.csv
  - profiles.json
```

## 🎯 Key Features Explained

### Smart Parsing
- **JSON-LD extraction** for structured data
- **OpenGraph meta tags** as fallback
- **Regex patterns** for followers, posts, email, and address
- **Multi-strategy approach** ensures maximum data capture

### Error Resilience
- Automatic retry with exponential backoff
- Graceful handling of missing fields (outputs "null")
- Detailed error logging for debugging

### Output Quality
- Clean, normalized data (whitespace removed)
- Proper CSV escaping for special characters
- Pretty-printed JSON with UTF-8 support

## ⚠️ Important Notes

### Legal & Ethical Use
- ✅ Only use on pages you have permission to access
- ✅ Respect LinkedIn's Terms of Service
- ✅ Use for research and personal projects only
- ❌ Do not use for commercial scraping without authorization
- ❌ Do not bypass authentication or rate limits

### Limitations
- Does not log into LinkedIn
- Only accesses publicly visible information
- May be blocked if rate limits are exceeded
- LinkedIn's HTML structure changes frequently

## 🛠️ Troubleshooting

**Problem**: Empty fields in output  
**Solution**: LinkedIn may require login for certain data. Try accessing the URL in a browser first.

**Problem**: Request blocked (403/429 errors)  
**Solution**: Increase delay between requests or reduce batch size.

**Problem**: No data extracted  
**Solution**: LinkedIn's HTML structure may have changed. Check the parsing logic.

## 📝 Sample Output

### JSON Format
```json
{
  "url": "https://www.linkedin.com/company/microsoft/",
  "name": "Microsoft",
  "headline": "Software Development",
  "followers": "26,877,933",
  "posts": "null",
  "address": "null",
  "email": "null",
  "summary": "Every company has a mission. What's ours? To empower every person..."
}
```

### CSV Format
```csv
url,name,headline,followers,posts,address,email,summary
https://www.linkedin.com/company/microsoft/,Microsoft,Software Development,"26,877,933",null,null,null,"Every company has a mission..."
```

## 🤝 Contributing

Improvements welcome! Areas for enhancement:
- Additional data fields (connections, experience, education)
- Better address/email detection
- Proxy support for large-scale scraping
- Database integration

## 📄 License

Use responsibly and ethically. This tool is for educational purposes.

## 🔗 Related Files

- `main.py` - Simplified single-URL scraper for testing
- `main2.py` - Production-ready batch scraper
- `url.txt` - Input file with target URLs

---

**Made with ❤️ for ethical web scraping**
