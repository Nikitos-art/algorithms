### Pre step - create rows
### Step one - create columns and number them
### Step two - sort the columns by the first element
### Step three - glue the columns into final rows

def sort_csv_columns(csv_file_content):
    rows = [el.split(';') for el in csv_file_content.split('\n') if el != '']
    columns = [list(row) for row in zip(*rows)]
    n = len(columns)
    swapped = False
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if columns[j][0][0].lower() > columns[j + 1][0][0].lower():
                swapped = True
                columns[j], columns[j + 1] = columns[j + 1], columns[j]
            if columns[j][0][0].lower() == columns[j + 1][0][0].lower():
                if columns[j][0][1].lower() > columns[j + 1][0][1].lower():
                    swapped = True
                    columns[j], columns[j + 1] = columns[j + 1], columns[j]
            if not swapped:
                pass

    final_rows = [";".join(el) for el in zip(*columns)]

    for i in range(len(final_rows) - 1):
        final_rows[i] = final_rows[i] + "\n"

    final_rows = "".join(final_rows)
    return final_rows



content = 'hMepi;OizlSx;wKWhrb;wbl\nKlmzSb;ug;qi;nR'
print(sort_csv_columns(content))
#should equal
"""
'hMepi;OizlSx;wbl;wKWhrb\n
KlmzSb;ug;nR;qi'
"""
#################################################
# content = """
# 'CE;gpbHag;gBqnn;khljo;neBtCy;olnkW;Sbpze;udOAi;yog\n
# wnxxt;azKv;xdZiFi;mr;grBtb;ooaP;lymtt;osncp;uv\n
# cO;vFvHdO;tebmv;yze;HQhz;Gvsd;gscKO;Svfdog;uow\n
# bB;pg;TlFdx;HoQtDb;Syjqtq;yObuvS;fr;AvkFY;jlu\n
# fb;bmhbCv;rS;tr;sg;avCi;gypqvj;TsJ;HbnrFb\n
# xXWy;ZfBc;cc;kfys;vsZau;hotrr;erzq;mewj;mrO\n
# rtjk;wGmi;sqii;ywitre;vTh;gudpys;uBq;Fns;bqt\n
# nfux;eCHPT;AjhtYu;xiqsMf;kiW;CIk;ip;Rqeus;mEq\n
# ye;mh;yzcq;jp;bxzw;uDh;puzS;xsLhv;yjrrjp'
#  """
# print(sort_csv_columns(content))
# # Should equal
# """
# 'CE;gBqnn;gpbHag;khljo;neBtCy;olnkW;Sbpze;udOAi;yog\n
# wnxxt;xdZiFi;azKv;mr;grBtb;ooaP;lymtt;osncp;uv\n
# cO;tebmv;vFvHdO;yze;HQhz;Gvsd;gscKO;Svfdog;uow\n
# bB;TlFdx;pg;HoQtDb;Syjqtq;yObuvS;fr;AvkFY;jlu\n
# fb;rS;bmhbCv;tr;sg;avCi;gypqvj;TsJ;HbnrFb\n
# xXWy;cc;ZfBc;kfys;vsZau;hotrr;erzq;mewj;mrO\n
# rtjk;sqii;wGmi;ywitre;vTh;gudpys;uBq;Fns;bqt\n
# nfux;AjhtYu;eCHPT;xiqsMf;kiW;CIk;ip;Rqeus;mEq\n
# ye;yzcq;mh;jp;bxzw;uDh;puzS;xsLhv;yjrrjp'
#
# """
########################################################
