# Gera tx/TX_TIM.csv (ENDERECO_ID;MEIO_TX;CLASSIF_SITE) a partir do export TX_TIM.xlsx
# (colunas C = Endereço ID, G = Meio TX_Meta, H = Classif Site). Uso: python gerar_tx.py originais/TX_TIM.xlsx
import sys, openpyxl
wb = openpyxl.load_workbook(sys.argv[1], read_only=True); ws = wb.active
d = {}
for r in ws.iter_rows(min_row=2, values_only=True):
    r = tuple(r) + (None,) * 12; k = str(r[2] or '').strip().upper()
    if k: d[k] = (str(r[6] or '').strip(), str(r[7] or '').strip())
with open('TX_TIM.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('ENDERECO_ID;MEIO_TX;CLASSIF_SITE\n')
    for k in sorted(d): f.write('%s;%s;%s\n' % (k, d[k][0].replace(';', ','), d[k][1].replace(';', ',')))
print(len(d), 'sites')
