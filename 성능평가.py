TP = int(input("Insert TP: "))
FP = int(input("Insert FP: "))
FN = int(input("Insert FN: "))
TN = int(input("Insert TN: "))

N = TP + FP + FN + TN

#정확도 accuracy
accuracy = (TP + TN) / N

#민감도 sensitivity / recall
sensitivity = TP / (FN+TP)

#특이도 specificity 
specificity = TN / (FP + TN)

#정밀도 precision /PPV
precision = TP / (TP + FP)

#음성 예측도 NPV
npv = TN / (FN + TN)

#F1-score
f1_score = 2 * precision * sensitivity /(precision + sensitivity)

#오분류율 Error Rate
error_rate = (FP + FN) / N
print("========== 혼동행렬 ==========")
print(f"       실제 +    실제 -")
print(f"예측 +   {TP:5d}     {FP:5d}")
print(f"예측 -   {FN:5d}     {TN:5d}")

print("\n========== 성능 평가 ==========")
print(f"정확도 Accuracy      : {accuracy:.2%}")
print(f"민감도 Sensitivity   : {sensitivity:.2%}")
print(f"특이도 Specificity   : {specificity:.2%}")
print(f"정밀도 Precision     : {precision:.2%}")
print(f"음성예측도 NPV       : {npv:.2%}")
print(f"F1-score             : {f1_score:.2%}")
print(f"오분류율 Error Rate  : {error_rate:.2%}")

print("\n========== 오류 해석 ==========")
print(f"FP(False Positive) = {FP}")
print(f" -> 실제 음성을 양성으로 잘못 판단")
print(f" -> 불필요한 검사나 처치 등 '비용' 발생 가능")
print()
print(f"FN(False Negative) = {FN}")
print(f" -> 실제 양성을 음성으로 잘못 판단")
print(f" -> 질병이나 이상을 놓치는 '위험' 발생 가능")