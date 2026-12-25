user_weight = float(input('请输入你的体重：（单位kg）'))
user_height = float(input('请输入你的身高：（单位m）'))
user_BMI = user_weight / (user_height) ** 2
print('你的BMI值是'+str(round(user_BMI,5)))
