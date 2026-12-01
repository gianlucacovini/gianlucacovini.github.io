from pathlib import Path
root=Path(r'C:\Users\User\gianlucacovini.github.io\_pages')
changes=[('research.md','Champs-sur-Marne, March 2025.','Champs-sur-Marne, February 2025.'),('materials.md','BSc thesis,  University of Pavia, 2025.','BSc thesis,  University of Pavia, 2022.')]
prepared=[]
for filename,old,new in changes:
 p=root/filename
 data=p.read_bytes()
 oldb,newb=old.encode('utf-8'),new.encode('utf-8')
 assert data.count(oldb)==1,filename
 prepared.append((p,data.replace(oldb,newb)))
for p,data in prepared:
 p.write_bytes(data)
 print('Updated:',p)
