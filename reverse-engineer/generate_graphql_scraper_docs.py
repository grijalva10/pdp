#!/usr/bin/env python3
"""
Generate GraphQL scraper documentation from parsed request/response data.
Focuses only on GraphQL endpoints and creates scraper-friendly templates.
"""

import json
from typing import Dict, Any, List, Optional

def simplify_array_in_response(obj: Any, max_items: int = 1) -> Any:
    """Recursively simplify arrays to show only first N items for template purposes."""
    if isinstance(obj, list):
        if len(obj) == 0:
            return []
        
        # For arrays of simple values (strings, numbers), show just one sample
        if len(obj) > 0 and isinstance(obj[0], (str, int, float, bool)):
            if len(obj) == 1:
                return obj
            else:
                # Show first item with comment indicating it's an array
                return [f"{obj[0]} // array of {len(obj)} items"]
        
        # For arrays of objects, take only first item(s) and recursively simplify
        simplified_items = [simplify_array_in_response(item, max_items) for item in obj[:max_items]]
        if len(obj) > max_items:
            simplified_items.append(f"// ... {len(obj) - max_items} more items")
        return simplified_items
    elif isinstance(obj, dict):
        # Recursively process dictionary values
        return {k: simplify_array_in_response(v, max_items) for k, v in obj.items()}
    else:
        return obj

def clean_typename_fields(obj: Any) -> Any:
    """Remove __typename fields from GraphQL responses."""
    if isinstance(obj, dict):
        return {k: clean_typename_fields(v) for k, v in obj.items() if k != '__typename'}
    elif isinstance(obj, list):
        return [clean_typename_fields(item) for item in obj]
    else:
        return obj

def extract_data_path(response_body: Dict[str, Any]) -> Optional[str]:
    """Extract the main data path from GraphQL response."""
    if not response_body or not isinstance(response_body, dict) or 'data' not in response_body:
        return None
    
    data = response_body['data']
    if not isinstance(data, dict):
        return None
    
    # Get first key in data object (usually the query name)
    if len(data) == 1:
        query_key = list(data.keys())[0]
        return f"data.{query_key}"
    
    return "data"

def identify_useful_fields(obj: Any, max_depth: int = 3, current_depth: int = 0) -> List[str]:
    """Identify fields that contain actual business data (not metadata)."""
    if current_depth > max_depth or not isinstance(obj, dict):
        return []
    
    useful_fields = []
    skip_fields = {'__typename', 'id', 'nodeId', 'cursor'}
    
    for key, value in obj.items():
        if key in skip_fields:
            continue
            
        # If it's a simple value, it's likely useful
        if isinstance(value, (str, int, float, bool)) and value is not None:
            useful_fields.append(key)
        # If it's a dict with simple values, recurse
        elif isinstance(value, dict):
            nested_fields = identify_useful_fields(value, max_depth, current_depth + 1)
            useful_fields.extend([f"{key}.{field}" for field in nested_fields])
    
    return useful_fields[:10]  # Limit to top 10 most useful fields

def determine_data_type(response_body: Dict[str, Any]) -> str:
    """Determine the type of data structure returned."""
    try:
        data = response_body.get('data', {})
        if not data:
            return "empty"
        
        # Get the main query result
        query_result = list(data.values())[0] if data else None
        
        if isinstance(query_result, list):
            return "array"
        elif isinstance(query_result, dict):
            # Check if it contains arrays
            for value in query_result.values():
                if isinstance(value, list):
                    return "object_with_arrays"
            return "single_object"
        
        return "unknown"
    except:
        return "unknown"

def generate_graphql_docs(input_file: str, output_file: str) -> None:
    """Generate GraphQL scraper documentation."""
    print(f"Loading parsed data from {input_file}...")
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error loading input file: {e}")
        return
    
    graphql_docs = {}
    processed_operations = set()  # Track unique operations
    
    print("Processing GraphQL operations...")
    
    for unique_key, entry in data.items():
        url = entry.get('url', '')
        post_data = entry.get('post_data')
        response_body = entry.get('response_body', {})
        
        # Filter only GraphQL endpoints
        if 'graphql' not in url.lower() or not post_data or not isinstance(post_data, dict):
            continue
        
        operation_name = post_data.get('operationName')
        if not operation_name or operation_name in processed_operations:
            continue
        
        processed_operations.add(operation_name)
        
        # Clean and simplify response
        clean_response = clean_typename_fields(response_body)
        simplified_response = simplify_array_in_response(clean_response, max_items=1)
        
        # Extract analysis data
        data_path = extract_data_path(response_body)
        useful_fields = identify_useful_fields(simplified_response)
        data_type = determine_data_type(response_body)
        
        # Simplify variables section too
        simplified_variables = simplify_array_in_response(post_data.get('variables', {}))
        
        # Build documentation entry
        doc_entry = {
            'payload': {
                'operationName': post_data.get('operationName'),
                'variables': simplified_variables,
                'query': post_data.get('query', '').replace('\n', ' ').strip()
            },
            'response_template': simplified_response,
            'scraping_notes': {
                'data_path': data_path,
                'useful_fields': useful_fields,
                'data_type': data_type
            }
        }
        
        graphql_docs[operation_name] = doc_entry
        
        print(f"Documented operation: {operation_name}")
    
    print(f"\nGenerated documentation for {len(graphql_docs)} GraphQL operations")
    
    # Save documentation
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(graphql_docs, f, indent=2, ensure_ascii=False)
        print(f"Saved GraphQL scraper docs to {output_file}")
    except Exception as e:
        print(f"Error saving output file: {e}")

def main():
    input_file = "parsed_unique_requests.json"
    output_file = "graphql_scraper_docs.json"
    
    generate_graphql_docs(input_file, output_file)

if __name__ == "__main__":
    main()