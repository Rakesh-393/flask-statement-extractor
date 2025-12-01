def normalize_transactions(data):
    if isinstance(data, dict) and 'transactions' in data:
        # New format with personal details
        result = {
            'personal_details': data.get('personal_details', {}),
            'transactions': []
        }
        
        for transaction in data['transactions']:
            if not transaction or not isinstance(transaction, dict):
                continue
                
            # Skip balance forward entries
            desc = transaction.get('description', '')
            if desc and 'BALANCE FORWARD' in desc.upper():
                continue
                
            result['transactions'].append({
                "date": transaction.get('date'),
                "description": transaction.get('description'),
                "debit": transaction.get('debit'),
                "credit": transaction.get('credit'),
                "balance": transaction.get('balance')
            })
        
        return result
    
    # Fallback for old format
    normalized = []
    for transaction in data if isinstance(data, list) else []:
        if not transaction or not isinstance(transaction, dict):
            continue
            
        desc = transaction.get('description', '')
        if desc and 'BALANCE FORWARD' in desc.upper():
            continue
            
        normalized.append({
            "date": transaction.get('date'),
            "description": transaction.get('description'),
            "debit": transaction.get('debit'),
            "credit": transaction.get('credit'),
            "balance": transaction.get('balance')
        })

    return normalized
