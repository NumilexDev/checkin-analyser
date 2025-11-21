import pandas as pd
from datetime import datetime, timedelta, date

class ReportGenerator:
    def __init__(self, file_path, start_date, end_date):
        self.df = pd.read_csv(file_path, sep='\t')
        self.df['DateTime'] = pd.to_datetime(self.df['DateTime'], format='%Y/%m/%d %H:%M:%S')
        self.start_date = start_date
        self.end_date = end_date
        self.df = self.df[(self.df['DateTime'].dt.date >= start_date) & (self.df['DateTime'].dt.date <= end_date)]
        self.employees = self.df[['EnNo', 'Name']].drop_duplicates().set_index('EnNo')['Name'].to_dict()

    def generate(self, output_path):
        with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
            for enno, name in self.employees.items():
                df_emp = self.df[self.df['EnNo'] == enno].copy()
                df_emp['Date'] = df_emp['DateTime'].dt.date
                dates = sorted(df_emp['Date'].unique())
                data = []
                total_hours = 0.0
                full_days = 0
                half_days = 0
                for d in dates:
                    times = sorted(df_emp[df_emp['Date'] == d]['DateTime'])
                    deduped = []
                    for t in times:
                        if not deduped or (t - deduped[-1]) > timedelta(minutes=10):
                            deduped.append(t)
                    num = len(deduped)
                    if num == 0:
                        continue
                    hours = 0.0
                    for i in range(0, num // 2 * 2, 2):
                        delta = deduped[i+1] - deduped[i]
                        hours += delta.total_seconds() / 3600
                    total_hours += hours
                    pairs = num // 2
                    if pairs >= 2:
                        full_days += 1
                    elif pairs == 1:
                        half_days += 1
                    # Labels
                    entree = deduped[0].strftime('%H:%M') if num >= 1 else ''
                    deb_dej = ''
                    fin_dej = ''
                    sortie = ''
                    autres = ''
                    if num == 2:
                        sortie = deduped[1].strftime('%H:%M')
                    elif num == 3:
                        deb_dej = deduped[1].strftime('%H:%M')
                        fin_dej = deduped[2].strftime('%H:%M')
                    elif num >= 4:
                        deb_dej = deduped[1].strftime('%H:%M')
                        fin_dej = deduped[2].strftime('%H:%M')
                        sortie = deduped[3].strftime('%H:%M')
                        if num > 4:
                            autres = ', '.join(t.strftime('%H:%M') for t in deduped[4:])
                    date_str = d.strftime('%d/%m/%Y')
                    hours_str = f"{hours:.2f}h"
                    row = [date_str, entree, deb_dej, fin_dej, sortie, hours_str, autres]
                    data.append(row)
                # Écriture dans la feuille
                df_report = pd.DataFrame(data, columns=['Date', 'Entrée', 'Début déjeuner', 'Fin déjeuner', 'Sortie', 'Heures de travail', 'Autres check-ins'])
                df_report.to_excel(writer, sheet_name=name[:31], index=False)
                # Ajout des totaux
                workbook = writer.book
                sheet = workbook[name[:31]]
                row = len(data) + 2  # Après l'en-tête et les données
                sheet.cell(row=row, column=1).value = "Nombre total de jours travaillés :"
                sheet.cell(row=row, column=2).value = full_days
                row += 1
                sheet.cell(row=row, column=1).value = "Nombre total de demi-journées :"
                sheet.cell(row=row, column=2).value = half_days
                row += 1
                sheet.cell(row=row, column=1).value = "Heures totales de travail :"
                sheet.cell(row=row, column=2).value = f"{total_hours:.2f}h"