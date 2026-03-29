import pandas as pd
import requests
import os
url="https://picsum.photos/v2/list?page=1&limit=5"
data=requests.get(url).json()
df=pd.DataFrame(data)
c=df.columns.to_list
df=df[['id','author','download_url']]
os.makedirs('my_images',exist_ok=True)
for index,row in df.iterrows():
    link=row['download_url']
    img_id=row['id']
    image_data=requests.get(link).content
    with open(f"my_images/tasveer_{row['id']}.jpg","wb") as file:
        file.write(image_data)