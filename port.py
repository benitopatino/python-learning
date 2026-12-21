# port.py


import reader 

def read_portfolio(filename, *, errors='warn'):
    '''
    Read a csv file 
    '''

    return reader.read_csv(filename, [str, str, int, float], errors=errors)


portfolio = read_portfolio('Data/portfolio.csv')
total = 0.0
for holding in portfolio:
    total+= holding['shares']*holding['price']

print(f'Total Cost: {total:.2f}')

