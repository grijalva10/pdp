import csv
import json

def csv_to_javascript_string():
    """Convert CSV to JavaScript string format for n8n Code node"""

    csv_file = "processed_property_contacts.csv"

    # Read the CSV file
    with open(csv_file, 'r', encoding='utf-8') as file:
        content = file.read()

    # Escape special characters for JavaScript
    js_content = content.replace('\\', '\\\\').replace('`', '\\`').replace('${', '\\${')

    # Create the JavaScript code
    js_code = f'''// CSV Data - This contains all your processed contacts
const csvData = `{js_content}`;

// Parse CSV function
function parseCSV(csvText) {{
  const lines = csvText.trim().split('\\n');
  const headers = lines[0].split(',').map(h => h.trim().replace(/"/g, ''));
  const contacts = [];

  for (let i = 1; i < lines.length; i++) {{
    const line = lines[i];
    if (!line.trim()) continue;

    // Handle CSV parsing with quoted fields
    const values = [];
    let currentValue = '';
    let inQuotes = false;

    for (let j = 0; j < line.length; j++) {{
      const char = line[j];

      if (char === '"') {{
        inQuotes = !inQuotes;
      }} else if (char === ',' && !inQuotes) {{
        values.push(currentValue.trim());
        currentValue = '';
      }} else {{
        currentValue += char;
      }}
    }}
    values.push(currentValue.trim()); // Add the last value

    const contact = {{}};
    headers.forEach((header, index) => {{
      let value = values[index] || '';
      // Clean up the value
      value = value.replace(/^"|"$/g, '').trim();

      // Convert boolean strings
      if (value.toLowerCase() === 'false') value = false;
      if (value.toLowerCase() === 'true') value = true;

      // Convert numbers
      if (header === 'batch_number' || header === 'batch_day' || header === 'building_size_sqft' || header === 'lot_size_acres') {{
        value = value ? parseInt(value) : 0;
      }}

      contact[header] = value;
    }});

    contacts.push(contact);
  }}

  return contacts;
}}

// Parse the CSV and return as n8n items
const contacts = parseCSV(csvData);
return contacts.map(contact => ({{ json: contact }}));'''

    # Save to file
    with open('n8n_code_node_content.js', 'w', encoding='utf-8') as f:
        f.write(js_code)

    print("JavaScript code generated!")
    print("Saved to: n8n_code_node_content.js")
    print(f"Total contacts: {len(content.split('\\n')) - 2}")  # -2 for header and empty line
    print("\nTo use in n8n:")
    print("1. Open your workflow in n8n Cloud")
    print("2. Click on 'Load All Contacts (Paste CSV Here)' node")
    print("3. Copy all content from n8n_code_node_content.js")
    print("4. Paste into the JavaScript Code field")
    print("5. Save and test the workflow")

if __name__ == "__main__":
    csv_to_javascript_string()