# input tat ca du lieu la so nguyen
# nen sai giai phap long nhau de code ngan gon va de lam

age = int(input('nhap tuoi: '))
systolic_blood_pressure = int(input('nhap huyet ap tam thu: '))
blood_sugar = int(input('nhap so duong huyet: '))


if (age < 0) or (systolic_blood_pressure < 0) or (blood_sugar < 0):
    print('du lieu khong dc am')
elif (age < 75) or (systolic_blood_pressure >= 90 and systolic_blood_pressure <= 140) or (blood_sugar < 150):
    print('du dieu kien')