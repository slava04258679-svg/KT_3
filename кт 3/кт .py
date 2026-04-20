def get_books(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.read().splitlines()
        
    data_lines = lines[1:]
    
    def parse_line(line):
        parts = line.split('|')
        return [
            parts[0],            
            parts[1],            
            parts[2],            
            int(parts[3]),       
            float(parts[4])      
        ]
    
    return list(map(parse_line, data_lines))

def filtered_books(books, keyword):
  
    filtered = filter(lambda b: keyword.lower() in b[1].lower(), books)
    
    def transform(b):
        return [b[0], f"{b[1]}, {b[2]}", b[3], b[4]]
        
    return list(map(transform, filtered))

def calculate_totals(books):

    def calc(b):
        return (b[0], b[2] * b[3])
        
    return list(map(calc, books))

books = get_books("books.csv")
filtered = filtered_books(books, "python")
totals = calculate_totals(filtered)
print(totals)