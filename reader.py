# reader.py


import csv 

def read_csv(filename, types, *, errors='warn'):
    '''
    Read a csv file
    '''

    if errors not in {'warn', 'silent', 'raise'}:
        raise ValueError("errors must be one of 'warn', 'silent', 'raise'")


    records = [] # list of records
    with open(filename, 'r') as f:
        rows = csv.reader(f)
        headers = next(rows) # skip the header row
        for rowno, row in enumerate(rows, start=1):
            try:
                row = [func(val) for func, val in zip(types, row)]
            except ValueError as err:
                    if errors == 'warn':
                        print('Row ', rowno, 'Bad row: ', row)
                        print('Row: ', rowno, 'Reason:', err)
                    elif errors == 'raise':
                        raise # raise last error
                    else:
                        pass # ignore
                    continue
            record = dict(zip(headers,row))
            records.append(record)
    return records

