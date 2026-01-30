import numpy as np
import glob
import docx2txt
import re
import pandas as pd
import datetime
from datetime import datetime, timezone
import time
from tqdm import tqdm


def main():
    folder = r"DATA\\"
    files = glob.glob(folder + "*.docx", recursive=True)
    timecode = "(?=\(\d\d\:\d\d\:\d\d.*?\):*)"
    new_line = "(?=\n.*?\(\d\d\:\d\d\:\d\d.*?\):*)"
    date = "\d\d\/\d\d\/\d\d\d\d"
    log=""
    for file in tqdm(files):
        try:
            metadata = []
            data = {"Speaker": [], "Timecode": [], "Text": []}
            text = docx2txt.process(file)
            text = re.sub("\n\n+", "\n", text)
            date_total = re.search(date, text).group(0)
            d, m, y = date_total.split("/", 3)
            d = int(d)
            m = int(m)
            y = int(y)
            for line in re.split(new_line, text):
                if line == '' or line == "\n":
                    pass
                elif line.startswith("<"):
                    metadata.append(line)
                else:
                    try:
                        spk, text = line.split("): ", 1)
                        spk, tc = spk.split("(", 1)
                        data['Speaker'].append(spk.replace("\n", ""))
                        data['Timecode'].append(re.sub("[a-zA-Z]", "", tc))
                        data['Text'].append(text)
                    except:
                        pass
            df = pd.DataFrame.from_dict(data)
            timecode_fin = list(df["Timecode"])
            timecode_fin = timecode_fin[1:] + [timecode_fin[-1]]
            df['Timecode_fin'] = timecode_fin
            df.Text.replace('', np.nan, inplace=True)
            df.dropna(subset=['Text'], inplace=True)

            df['Timecode_int'] = df['Timecode'].map(lambda x: int(time.mktime(
                datetime(y, m, d, int(x.split(':')[0]), int(x.split(":")[1]), int(x.split(':')[2]),
                         tzinfo=timezone.utc).timetuple())))
            df['Timecode_fin_int'] = df['Timecode_fin'].map(lambda x: int(time.mktime(
                datetime(y, m, d, int(x.split(':')[0]), int(x.split(":")[1]), int(x.split(':')[2]),
                         tzinfo=timezone.utc).timetuple())))
            df['Duree'] = (df["Timecode_fin_int"] - df["Timecode_int"]) * 1000
            df.reset_index()
            list_spk = []
            list_duree = []
            liste_tc_debut = []
            list_text = []
            list_ratio = []
            for row_nb, row in df.iterrows():
                if row_nb == 2:
                    liste_tc_debut.append(0)
                    liste_tc_debut.append(0)
                    tc_debut = 0 + row['Duree']
                else:
                    liste_tc_debut.append(tc_debut)
                    liste_tc_debut.append(tc_debut)
                    tc_debut += row['Duree']
                list_spk.append(row["Speaker"])
                list_spk.append("Metadonnées")
                list_text.append(row['Text'])
                list_text.append(row['Timecode'] + " -> " + row['Timecode_fin'])
                list_duree.append(row['Duree'])
                list_duree.append(row['Duree'])
                if row['Duree'] != 0:
                    list_ratio.append(round(len(row['Text'])/(int(row['Duree'])/1000), 2))
                    list_ratio.append(round(len(row['Text'])/(int(row['Duree'])/1000), 2))
                else:
                    list_ratio.append(0)
                    list_ratio.append(0)
            df_final = pd.DataFrame()
            df_final['Speaker'] = list_spk
            df_final['Texte'] = list_text
            df_final['Debut'] = liste_tc_debut
            df_final['Duree'] = list_duree
            df_final['Caractere_Par_Seconde'] = list_ratio

            df_final.to_csv(file.replace("docx", "csv").replace("DATA\\", "CSV\\"), encoding="utf-8", sep="\t", lineterminator="\n", index=False)
        except Exception as e:
            log = log+f"Erreur : {e}\nFichier : {file}\n------------------------\n"
    if log != "":
        with open("log.txt", "w", encoding="utf-8") as out:
            out.write(log)

if __name__ == "__main__":
    main()