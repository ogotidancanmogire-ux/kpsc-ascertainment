import pandas as pd
ena = pd.read_csv("../kpsc_inventory.tsv", sep="\t", dtype=str)
new = pd.read_csv("pd_new_not_in_ena.tsv", sep="\t", dtype=str)
a = pd.DataFrame({"biosample": ena["sample_accession"],
                  "study": ena["study_accession"],
                  "country": ena["country_clean"], "src": "ENA"})
b = pd.DataFrame({"biosample": new["biosample_acc"],
                  "study": new["bioproject_acc"],
                  "country": new["country"], "src": "PD"})
u = pd.concat([a, b], ignore_index=True).drop_duplicates(subset=["biosample"])
print("UNION TOTAL:", len(u))
print(u.groupby("country").size().sort_values(ascending=False))
print("\nDISTINCT STUDIES PER COUNTRY:")
print(u.groupby("country")["study"].nunique().sort_values(ascending=False))
print("\nTOTAL DISTINCT STUDIES:", u["study"].nunique())
cross = u.groupby("study")["country"].nunique()
print("\nSTUDIES SPANNING >1 COUNTRY:", (cross > 1).sum())
print(cross[cross > 1].sort_values(ascending=False).head(20))
top = u["study"].value_counts()
print("\nLargest study: %.1f%%" % (100*top.iloc[0]/len(u)))
print("Top 3: %.1f%%" % (100*top.head(3).sum()/len(u)))
u.to_csv("union_inventory.tsv", sep="\t", index=False)
