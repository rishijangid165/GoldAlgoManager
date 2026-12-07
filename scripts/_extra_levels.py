
import pandas as pd
B='/home/box/.wine-mt5/drive_c/winpy/broker/'
m=pd.read_csv(B+'mtf_M15.csv'); m['t']=pd.to_datetime(m.time,unit='s')-pd.Timedelta(hours=7)  # ET
m['utc']=m.t+pd.Timedelta(hours=5)
today=m[m.utc>=pd.Timestamp('2026-12-06 23:00')]
asia=today[(today.utc<pd.Timestamp('2026-12-07 08:00'))]
print('Today UTC so far H %.2f L %.2f last %.2f'%(today.high.max(),today.low.min(),today.close.iloc[-1]))
print('Asia(23-08Z) H %.2f L %.2f width %.2f'%(asia.high.max(),asia.low.min(),asia.high.max()-asia.low.min()))
print(today[['utc','open','high','low','close']].tail(14).to_string(index=False))
d=pd.read_csv(B+'mtf_D1.csv'); d['t']=pd.to_datetime(d.time,unit='s')
print(d.tail(8).to_string(index=False))
print('20d high (ex today) %.2f low %.2f'%(d.high.iloc[-21:-1].max(),d.low.iloc[-21:-1].min()))
