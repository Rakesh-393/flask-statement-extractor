import pdfplumber
import re

def extract_pdf_data(filepath):
    result = {
        'personal_details': {},
        'transactions': []
    }
    
    try:
        with pdfplumber.open(filepath) as pdf:
            full_text = ''
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    full_text += text + '\n'
            
            lines = full_text.split('\n')
            
            # Extract personal details
            personal_details = {}
            for line in lines[:25]:
                line = line.strip()
                
                if re.match(r'^(MR|MS|MRS)\s+', line, re.IGNORECASE):
                    personal_details['name'] = line
                
                if any(keyword in line.upper() for keyword in ['COLONY', 'APARTMENTS', 'NAGAR', 'STREET']):
                    if 'address' not in personal_details:
                        personal_details['address'] = []
                    personal_details['address'].append(line)
                
                if 'ACCOUNT NO' in line.upper():
                    acc_match = re.search(r'([\d]{10,})', line)
                    if acc_match:
                        personal_details['account_number'] = acc_match.group(1)
                
                if 'BRANCH' in line and ':' in line:
                    branch_match = re.search(r'BRANCH[\s]*:[\s]*(.+)', line)
                    if branch_match:
                        personal_details['branch'] = branch_match.group(1).strip()
                
                if 'STATEMENT DATE' in line:
                    date_match = re.search(r'STATEMENT DATE[\s]*:[\s]*(.+)', line)
                    if date_match:
                        personal_details['statement_date'] = date_match.group(1).strip()
                
                if 'ACCOUNT TYPE' in line:
                    type_match = re.search(r'ACCOUNT TYPE[\s]*:[\s]*(.+)', line)
                    if type_match:
                        personal_details['account_type'] = type_match.group(1).strip()
            
            if 'address' in personal_details:
                personal_details['address'] = ', '.join(personal_details['address'])
            
            result['personal_details'] = personal_details
            
            # Extract transactions - look for table structure
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                # Match transaction pattern: Date Date Description Amount Balance
                pattern = r'(\d{1,2} \w{3} \d{2})\s+(\d{1,2} \w{3} \d{2})\s+(.*?)\s+([\d,]+\.\d{2})\s+([\d,]+\.\d{2})'
                match = re.search(pattern, line)
                
                if match:
                    desc = match.group(3).strip()
                    if 'BALANCE FORWARD' in desc.upper():
                        continue
                        
                    amount = match.group(4)
                    balance = match.group(5)
                    
                    # Determine debit/credit based on description keywords
                    debit = None
                    credit = None
                    
                    if any(keyword in desc.upper() for keyword in ['ATM WITHDRAWAL', 'PURCHASE', 'CHARGES', 'DEBIT']):
                        debit = amount
                    elif any(keyword in desc.upper() for keyword in ['CREDIT', 'DEPOSIT', 'NEFT', 'IMPS']):
                        credit = amount
                    else:
                        # Default to debit for most transactions
                        debit = amount
                    
                    result['transactions'].append({
                        'date': match.group(1),
                        'value_date': match.group(2),
                        'description': desc,
                        'debit': debit,
                        'credit': credit,
                        'balance': balance
                    })
                        
    except Exception as e:
        print(f"PDF extraction failed: {e}")
    
    return result
