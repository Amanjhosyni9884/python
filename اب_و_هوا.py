Temperature = float(input(":لطفا دما را بە سانتیگراد وارد کنید"))

rain = int(input('وضعیت بارندگی: (1=بارانی ,0=بدون بارندگی):\n'))


if Temperature < 10 or rain == 1:
    print('لباس گرم بپوشید')

else:
    print('هوا مناسب است')