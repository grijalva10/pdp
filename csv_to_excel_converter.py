import pandas as pd

def convert_csv_to_excel():
    """Convert the processed CSV to Excel format for n8n integration"""

    # Read the processed CSV
    df = pd.read_csv('processed_property_contacts.csv')

    print(f"Converting {len(df)} contacts to Excel format...")

    # Convert boolean columns to proper format for Excel
    bool_columns = ['email1_sent', 'email2_sent', 'email3_sent', 'responded']
    for col in bool_columns:
        if col in df.columns:
            df[col] = df[col].astype(bool)

    # Ensure date columns are properly formatted
    date_columns = ['email1_sent_date', 'email2_sent_date', 'email3_sent_date', 'response_date']
    for col in date_columns:
        if col in df.columns:
            # Replace empty strings with None for proper Excel handling
            df[col] = df[col].replace('', None)

    # Save as Excel file
    excel_filename = 'CRE_Campaign_Contacts.xlsx'
    df.to_excel(excel_filename, index=False, sheet_name='Contacts')

    print(f"Excel file created: {excel_filename}")
    print(f"Total contacts: {len(df)}")
    print(f"Total batches: {df['batch_number'].max()}")

    # Show column structure
    print(f"\nExcel Columns:")
    for i, col in enumerate(df.columns, 1):
        sample_value = df[col].iloc[0] if len(df) > 0 else 'N/A'
        print(f"  {i:2d}. {col} (e.g., {sample_value})")

    print(f"\nNext Steps:")
    print(f"1. Upload {excel_filename} to OneDrive")
    print(f"2. Share the file (or make it accessible to your n8n account)")
    print(f"3. In n8n workflow, configure Excel nodes to point to this file")
    print(f"4. Use 'Contacts' as the worksheet name")

    return excel_filename

if __name__ == "__main__":
    convert_csv_to_excel()