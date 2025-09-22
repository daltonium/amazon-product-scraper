# Amazon Product Scraper

A comprehensive Python web scraper designed to extract product information from Amazon India's marketplace. This tool automates the collection of product names, prices, ratings, reviews, and availability across multiple search result pages.

## Features

- Multi-page scraping with automatic pagination
- Stealth browsing to avoid anti-bot detection
- Robust data extraction with multiple fallback selectors
- CSV export functionality for easy data analysis
- Error handling and retry mechanisms
- Random delays to mimic human browsing behavior

## Prerequisites

Before running this scraper, ensure you have:

- Python 3.6 or higher
- Chrome browser installed
- ChromeDriver executable (compatible with your Chrome version)
- Stable internet connection

## Installation

1. Clone or download the project files
2. Install required Python packages:

```bash
pip install selenium
pip install beautifulsoup4
pip install pandas
pip install selenium-stealth
pip install lxml
```

3. Download ChromeDriver from https://chromedriver.chromium.org/
4. Ensure ChromeDriver is in your system PATH or project directory

## Technologies Used

- **Selenium WebDriver**: Browser automation and JavaScript execution
- **BeautifulSoup4**: HTML parsing and data extraction
- **Pandas**: Data manipulation and CSV file generation
- **Selenium-Stealth**: Anti-detection measures
- **Python Standard Libraries**: Time, random, datetime

## Usage

Run the scraper from command line:

```bash
python code.py
```

When prompted, enter your search term (e.g., "laptop", "smartphone", "books"):

```
🔍 Enter product to search for: laptop
```

The scraper will:
1. Navigate to Amazon India search results
2. Extract product information from all available pages
3. Save data to a CSV file named "{search_term}_details.csv"

## Data Fields Extracted

- **ProductName**: Full product title
- **Price**: Product price in Indian Rupees
- **Rating**: Customer rating out of 5 stars
- **Reviews**: Number of customer reviews
- **ProductAvailability**: Stock status and delivery information

## Code Structure

### Main Functions

- `get_url(item)`: Constructs Amazon search URLs
- `get_record(card)`: Extracts product data from HTML elements
- `main(search_term)`: Orchestrates the scraping process

### Key Features

- **Multiple Selector Fallbacks**: Handles varying Amazon HTML structures
- **Stealth Configuration**: Masks automation indicators
- **Random Delays**: Prevents rate limiting
- **Error Handling**: Continues operation despite individual failures

## Anti-Detection Measures

The scraper implements several techniques to avoid detection:

- Headless browser with custom user agents
- Selenium-stealth library integration
- Random delays between page loads (3-6 seconds)
- Realistic scrolling behavior
- Browser fingerprint masking

## Output

Results are saved as CSV files with the following naming convention:
`{search_term}_details.csv`

Example output structure:
```
ProductName,Price,Rating,Reviews,ProductAvailability
"Dell Laptop XPS 13","₹85,999","4.2","1,234","In stock"
```

## Limitations

- Targets Amazon India (.in) marketplace only
- Requires active internet connection
- Subject to Amazon's terms of service
- May require periodic updates due to website changes
- ChromeDriver version compatibility needed

## Legal Considerations

- Review Amazon's robots.txt and terms of service
- Use responsibly with appropriate delays
- Consider rate limiting for large-scale operations
- Ensure compliance with applicable laws and regulations

## Troubleshooting

### Common Issues

1. **ChromeDriver not found**: Ensure ChromeDriver is in PATH
2. **Import errors**: Install all required packages
3. **No data extracted**: Check internet connection and selectors
4. **Blocked by Amazon**: Increase delays or use proxy rotation

### Error Messages

- "⚠️ Error parsing card": Individual product extraction failed (continues scraping)
- "🏁 No more pages found": Normal completion message
- Selenium exceptions: Browser or driver issues

## Performance

- Typical scraping speed: 10-20 products per minute
- Memory usage: ~100-200MB during operation
- Network usage: Varies by page size and content

## Contributing

To improve this scraper:
1. Update CSS selectors if Amazon changes their HTML structure
2. Add support for additional data fields
3. Implement proxy rotation for large-scale operations
4. Add database storage options

## Version History

- v1.0: Initial release with basic scraping functionality
- Current: Multi-page support with stealth features

## License

This project is for educational purposes only. Users are responsible for ensuring compliance with Amazon's terms of service and applicable laws.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all prerequisites are met
3. Ensure ChromeDriver compatibility
4. Review error messages for specific guidance

---

**Disclaimer**: This tool is intended for educational and research purposes. Users must comply with Amazon's terms of service and respect website policies. The authors are not responsible for any misuse of this software.