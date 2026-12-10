# Assessment 1 : Transcations

with open('Transcations','r') as f,\
        open('error.txt','w') as e,\
        open('clean.txt','w') as c:
    h=f.readline()
    total_amount=0
    cat_amount={}
    clean_lines=0
    error_lines=0
    total_lines=0
    for line in f:
        amount=0
        u,a,cat=line.split(',')
        total_lines=total_lines+1
        try:
            if u == '' or a == '' or cat == '':
                raise ValueError("null values not allowed")
            amount=int(a)
            print(type(amount))
            if amount<0:
                raise ValueError("cannot be negative")
            c.write(f'{u},{amount},{cat}')
            total_amount += amount
            clean_lines += 1
            cat_amount[cat] = cat_amount.get(cat, 0) + amount
        except ValueError as err:
            error_lines+=1
            e.write(f'{line} -> {err}\n')
        except TypeError as err:
            error_lines+=1
            e.write(f'{line} -> {err}')


with open('report.txt','w') as report:
    report.write(f"total trancations: {total_lines}\n")
    report.write(f"total amount of cats: {total_amount}\n")
    report.write(f"total amount of errors: {error_lines}\n")
    report.write(f"total amount of clean: {clean_lines}\n")

    for cat,amount in cat_amount.items():
        report.write("")
        report.write(f"Category: {cat} amount: {amount}\n")