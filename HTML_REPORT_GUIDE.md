# HTML Report Configuration and Usage Guide

## Overview

The test framework now includes automatic HTML report generation. Reports are created after each test run and include:

- **Test Summary**: Total tests, passed, failed, skipped counts
- **Progress Bar**: Visual representation of test results
- **Detailed Test Results**: Table with each test's status, duration, and messages
- **Professional Styling**: Modern, responsive HTML design
- **Timestamped Reports**: Each report shows when it was generated

## Quick Start

### Default Behavior (HTML Reports Enabled)

```bash
# Run tests with HTML report (default)
python run_tests.py

# Run specific tag with HTML report
python run_tests.py --tags "@RegisterUser"
```

The HTML report will be automatically generated at:
```
reports/test-report.html
```

## Command-Line Options

### Generate HTML Report (Default)

```bash
# Explicitly enable HTML reports
python run_tests.py --html

# Or simply (HTML enabled by default)
python run_tests.py
```

### Disable HTML Reports

```bash
# Skip HTML report generation
python run_tests.py --no-html
```

### Generate All Report Types

```bash
# Generate both HTML and Allure reports
python run_tests.py --all-reports

# Equivalent to:
python run_tests.py --html --allure
```

### Generate Allure Report Only

```bash
# Generate Allure HTML report (requires allure-commandline installed)
python run_tests.py --allure
```

## Report Files Generated

After running tests, the following report files are created:

```
reports/
├── test-report.html              # Main HTML report
├── behave-pretty.txt             # Pretty text format
├── behave-report.xml             # JUnit XML format
├── allure-report/                # Allure HTML report (if --allure flag used)
│   ├── index.html
│   ├── data/
│   └── styles/
└── allure-results/               # Allure JSON results
    ├── *.json
    └── *.xml
```

## Opening the Report

### Option 1: Open from File System
1. Navigate to `reports/` folder
2. Double-click `test-report.html`
3. Report opens in your default browser

### Option 2: Open from Command Line

**Windows:**
```powershell
cd reports
Start test-report.html
```

**Linux/Mac:**
```bash
cd reports
open test-report.html
```

### Option 3: Use Browser Command

```bash
# Windows
start reports/test-report.html

# Linux
xdg-open reports/test-report.html

# Mac
open reports/test-report.html
```

## Report Contents

### Summary Section
- **Total Tests**: Complete count of all test cases
- **Passed**: Number of successful tests (green)
- **Failed**: Number of failed tests (red)
- **Skipped**: Number of skipped tests (yellow)

### Progress Bar
- Visual bar chart showing test result distribution
- Color-coded: Green for passed, Red for failed, Yellow for skipped

### Test Details Table
- **Test Class**: Feature or test class name
- **Test Name**: Individual test name
- **Status**: PASSED, FAILED, or SKIPPED with color badge
- **Time**: Execution duration in seconds
- **Message**: Error message or success confirmation (truncated to 100 characters)

### Footer
- Generation timestamp
- Project information

## Configuration

Edit `report_config.ini` to customize report generation:

```ini
[report_settings]
# Enable/disable HTML report generation
enable_html_report = true

# Report output directory
report_directory = reports

# Report filename
report_filename = test-report.html

[styling]
# Customize colors for test results
color_passed = #28a745
color_failed = #dc3545
color_skipped = #ffc107

# Font family
font_family = Segoe UI, Tahoma, Geneva, Verdana, sans-serif
```

## Report Styling

The HTML report includes:

### Responsive Design
- Works on desktop, tablet, and mobile devices
- Adjusts layout based on screen size

### Color Scheme
- **Passed**: Green (#28a745)
- **Failed**: Red (#dc3545)
- **Skipped**: Yellow (#ffc107)
- **Total**: Blue (#007bff)

### Typography
- Segoe UI font family for clean appearance
- Hierarchical heading structure
- Clear status badges for quick scanning

### Interactive Elements
- Hover effects on table rows
- Progress bar visualization
- Summary cards with metrics

## Usage Examples

### Run All Tests with HTML Report
```bash
python run_tests.py
```

### Run Specific Feature with HTML Report
```bash
python run_tests.py --tags "@RegisterUser"
```

### Run Multiple Tags with HTML Report
```bash
python run_tests.py --tags "@smokeTest"
```

### Generate All Report Types
```bash
python run_tests.py --all-reports
```

### Run in Headless Mode with HTML Report
```bash
python run_tests.py --headless
```

### Dry Run with Report (Detects Scenarios)
```bash
python run_tests.py --dry-run
# Note: HTML report not generated for dry runs
```

### Clean Old Reports and Run
```bash
python run_tests.py --clean
```

### Full Test Run with All Options
```bash
python run_tests.py --tags "@RegisterUser" --headless --all-reports --clean
```

## Automated Report Generation in CI/CD

### GitHub Actions Example
```yaml
- name: Run Tests with Reports
  run: |
    python run_tests.py --all-reports
    
- name: Upload Reports
  if: always()
  uses: actions/upload-artifact@v2
  with:
    name: test-reports
    path: reports/
```

### Jenkins Pipeline Example
```groovy
stage('Run Tests') {
    steps {
        sh 'python run_tests.py --all-reports'
    }
}
post {
    always {
        archiveArtifacts artifacts: 'reports/**'
        publishHTML([
            allowMissing: false,
            alwaysLinkToLastBuild: true,
            keepAll: true,
            reportDir: 'reports',
            reportFiles: 'test-report.html',
            reportName: 'Test Report'
        ])
    }
}
```

## Troubleshooting

### HTML Report Not Generated

**Issue**: HTML report file not created
**Solution**: 
- Check that tests actually executed (not just dry-run)
- Verify `reports/` directory exists and is writable
- Check console output for error messages

### Report Looks Broken

**Issue**: Styling or layout issues in HTML report
**Solution**:
- Use a modern browser (Chrome, Firefox, Edge, Safari)
- Clear browser cache (Ctrl+Shift+Delete)
- Reopen the report file

### Allure Report Not Generated

**Issue**: Allure report fails to generate
**Solution**:
- Install Allure CLI: `npm install -g allure-commandline`
- Verify Node.js is installed: `node --version`
- Use `--all-reports` flag instead of just `--allure`

## Report Data Extraction

### Converting to JSON
```python
import json
import xml.etree.ElementTree as ET

tree = ET.parse('reports/behave-report.xml')
root = tree.getroot()
# Extract and convert as needed
```

### Archiving Reports
```bash
# Zip the entire reports directory
tar -czf test-reports-$(date +%Y%m%d).tar.gz reports/
```

## Browser Compatibility

The HTML report is compatible with:
- Chrome/Chromium 90+
- Firefox 88+
- Safari 14+
- Edge 90+
- Opera 76+

## Performance Notes

- Report generation: < 1 second (typical)
- Report file size: 50-500 KB depending on test count
- No external dependencies required for HTML viewing
- Self-contained: single HTML file, no external assets

## Best Practices

1. **Regular Report Review**
   - Check HTML reports after each test run
   - Identify patterns in failures
   - Track improvement over time

2. **Archive Reports**
   - Keep historical reports for comparison
   - Archive by date or version
   - Use for trend analysis

3. **Share Reports**
   - Email HTML reports to stakeholders
   - Host reports on web server
   - Include in CI/CD artifacts

4. **Integration**
   - Parse XML reports programmatically
   - Integrate with dashboard tools
   - Connect to test management systems

## Advanced Features (Coming Soon)

- PDF export capability
- Custom report templates
- Detailed failure analysis
- Screenshot attachments
- Performance metrics
- Test execution timeline
- Trend analysis and comparisons

## Support

For issues or feature requests, refer to:
- Main documentation: README.md
- Configuration: report_config.ini
- Test framework: run_tests.py

---

**Note**: HTML reports are generated automatically by default. Use `--no-html` flag to disable if needed.

