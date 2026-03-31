# Table 1 info
from tableone import TableOne

def table(
        df,
        cont,
        cat,
        gb,
        pval=True
):
    cols = cont + cat
    temp_table = TableOne(
        data=df,
        columns=cols,
        categorical=cat,
        continuous=cont,
        groupby=gb,
        pval=pval
    )
    print(temp_table.tabulate(tablefmt="github"))