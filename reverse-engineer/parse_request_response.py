#!/usr/bin/env python3
"""
Script to parse request_response_map.json and extract unique request/response pairs.
Each item is deduplicated based on URL + POST data combination.
"""

import json
import hashlib
from typing import Dict, Any, Optional

def create_unique_key(url: str, post_data: str) -> str:
    """Create a unique key based on URL and POST data."""
    combined = f"{url}||{post_data}"
    return hashlib.md5(combined.encode('utf-8')).hexdigest()

def safe_json_parse(json_str: str) -> Optional[Dict[str, Any]]:
    """Safely parse JSON string, return None if parsing fails."""
    if not json_str or json_str.strip() == "":
        return None
    
    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        print(f"JSON parse error: {e}")
        return json_str  # Return as string if can't parse

def parse_request_response_map(input_file: str, output_file: str) -> None:
    """
    Parse the request_response_map.json file and create a deduplicated output.
    
    Args:
        input_file: Path to input JSON file
        output_file: Path to output JSON file
    """
    print(f"Loading data from {input_file}...")
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error loading input file: {e}")
        return
    
    print(f"Processing {len(data)} request/response pairs...")
    
    unique_entries = {}
    duplicate_count = 0
    error_count = 0
    
    for request_id, entry in data.items():
        try:
            request = entry.get('request', {})
            response_body = entry.get('response_body', '')
            
            url = request.get('url', '')
            post_data = request.get('post_data', '')
            
            # Create unique key for deduplication
            unique_key = create_unique_key(url, post_data)
            
            # Skip if we've already seen this combination
            if unique_key in unique_entries:
                duplicate_count += 1
                continue
            
            # Parse JSON strings
            parsed_post_data = safe_json_parse(post_data)
            parsed_response_body = safe_json_parse(response_body)
            
            # Store the unique entry
            unique_entries[unique_key] = {
                'url': url,
                'post_data': parsed_post_data,
                'response_body': parsed_response_body,
                'original_request_id': request_id  # Keep reference to original
            }
            
        except Exception as e:
            print(f"Error processing entry {request_id}: {e}")
            error_count += 1
            continue
    
    print(f"Found {len(unique_entries)} unique entries")
    print(f"Skipped {duplicate_count} duplicates")
    if error_count > 0:
        print(f"Encountered {error_count} errors")
    
    # Save to output file
    print(f"Saving to {output_file}...")
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(unique_entries, f, indent=2, ensure_ascii=False)
        print(f"Successfully saved {len(unique_entries)} unique entries to {output_file}")
    except Exception as e:
        print(f"Error saving output file: {e}")

def main():
    input_file = "request_response_map.json"
    output_file = "parsed_unique_requests.json"
    
    parse_request_response_map(input_file, output_file)

if __name__ == "__main__":
    main()