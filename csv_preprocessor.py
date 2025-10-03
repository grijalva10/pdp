import pandas as pd
import re
from pathlib import Path

def clean_email(email):
    """Clean and validate email addresses"""
    if pd.isna(email) or email == '':
        return None

    # Remove any extra whitespace and quotes
    email = str(email).strip().strip('"\'')

    # Basic email validation
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(email_pattern, email):
        return email.lower()
    return None

def parse_name(full_name):
    """Parse full name into first and last name"""
    if pd.isna(full_name) or full_name == '':
        return 'Property Owner', ''

    # Clean the name
    name = str(full_name).strip().strip('"\'')

    # Split by space
    parts = name.split()

    if len(parts) == 0:
        return 'Property Owner', ''
    elif len(parts) == 1:
        return parts[0], ''
    elif len(parts) == 2:
        return parts[0], parts[1]
    else:
        # For names with multiple parts, take first as first name, rest as last name
        return parts[0], ' '.join(parts[1:])

def clean_phone(phone):
    """Clean phone number format"""
    if pd.isna(phone) or phone == '':
        return ''

    # Remove all non-numeric characters except for parentheses and dashes for readability
    phone = str(phone).strip()
    return phone

def clean_property_data():
    """Main function to clean and process the property contact data"""

    # File paths
    input_file = "local_extraction_engine/output/property_contact_extraction_20250912_135246/property_contacts_20250912_135246.csv"
    output_file = "processed_property_contacts.csv"

    print("Loading CSV file...")
    df = pd.read_csv(input_file)

    print(f"Original data: {len(df)} rows")

    # Clean email addresses
    print("Cleaning email addresses...")
    df['email_clean'] = df['email'].apply(clean_email)

    # Remove rows with invalid emails
    df_valid_emails = df[df['email_clean'].notna()].copy()
    print(f"After email validation: {len(df_valid_emails)} rows")

    # Remove duplicates based on email
    print("Removing duplicate emails...")
    df_deduped = df_valid_emails.drop_duplicates(subset=['email_clean'], keep='first')
    print(f"After deduplication: {len(df_deduped)} rows")

    # Parse names
    print("Parsing names...")
    name_data = df_deduped['contact_name'].apply(parse_name)
    df_deduped['first_name'] = [name[0] for name in name_data]
    df_deduped['last_name'] = [name[1] for name in name_data]

    # Clean other fields
    print("Cleaning other fields...")
    df_deduped['phone_clean'] = df_deduped['phone_number'].apply(clean_phone)

    # Clean company names
    df_deduped['company_clean'] = df_deduped['company_name'].fillna('').str.strip().str.strip('"\'')

    # Clean property addresses
    df_deduped['property_address_clean'] = df_deduped['property_address'].fillna('').str.strip().str.strip('"\'')

    # Create final cleaned dataset
    final_df = df_deduped[[
        'property_address_clean',
        'property_type',
        'building_size_sqft',
        'lot_size_acres',
        'company_clean',
        'first_name',
        'last_name',
        'contact_name',
        'phone_clean',
        'email_clean'
    ]].copy()

    # Rename columns for clarity
    final_df.columns = [
        'property_address',
        'property_type',
        'building_size_sqft',
        'lot_size_acres',
        'company_name',
        'first_name',
        'last_name',
        'full_name',
        'phone_number',
        'email'
    ]

    # Add batch assignment for daily sends (75 contacts per batch)
    batch_size = 75
    final_df['batch_number'] = (final_df.index // batch_size) + 1
    final_df['batch_day'] = final_df['batch_number']  # Day 1, 2, 3, etc.

    # Add email sequence tracking columns
    final_df['email1_sent'] = False
    final_df['email1_sent_date'] = ''
    final_df['email2_sent'] = False
    final_df['email2_sent_date'] = ''
    final_df['email3_sent'] = False
    final_df['email3_sent_date'] = ''
    final_df['responded'] = False
    final_df['response_date'] = ''

    # Save the cleaned data
    print(f"Saving cleaned data to {output_file}...")
    final_df.to_csv(output_file, index=False)

    # Create batch summary
    batch_summary = final_df.groupby('batch_number').size().reset_index(name='contact_count')
    batch_summary['send_date'] = f"Day {batch_summary['batch_number']}"

    print(f"\nBatch Summary:")
    print(f"Total contacts: {len(final_df)}")
    print(f"Total batches: {final_df['batch_number'].max()}")
    print(f"Contacts per batch: ~{batch_size}")
    print(f"\nBatch breakdown:")
    for _, row in batch_summary.iterrows():
        print(f"  Batch {row['batch_number']}: {row['contact_count']} contacts ({row['send_date']})")

    # Save batch summary
    batch_summary.to_csv('batch_summary.csv', index=False)

    # Show sample of cleaned data
    print(f"\nSample of cleaned data:")
    print(final_df[['first_name', 'last_name', 'email', 'company_name', 'batch_number']].head(10))

    return final_df

if __name__ == "__main__":
    cleaned_data = clean_property_data()
    print("\nData preprocessing complete!")
    print(f"Processed file saved as: processed_property_contacts.csv")
    print(f"Batch summary saved as: batch_summary.csv")