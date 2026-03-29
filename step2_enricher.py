import pandas as pd
import os
from PIL import Image
master_data=[]
for tas in os.listdir('my_images'):
    if tas.endswith('.jpg'):
        tas_path=f"my_images/{tas}"
        size_kb=round(os.path.getsize(tas_path))
        with Image.open(tas_path) as img:
            w,h=img.size
            color=img.mode
        master_data.append({"FILE":tas,"Size":size_kb,"Width":w,"Height":h,"Color":color})
data=pd.DataFrame(master_data)
data.to_csv("final_database.csv",index=False)
            
        
    