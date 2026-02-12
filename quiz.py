quiz=["Which is the fastest animal?","How many colors are there in Rainbow","Who invented bulb?","Which one is the red planet?","Formula of water:\n"]
options=["A.Cheetah\nB.Tiger\nC.Lion\nD.Rabbit","A.9\nB.5\nC.2\nD.7","A.Newton\nB.Einstein\nC.Edison\nD.None","A.Mecury\nB.Venus\nC.Mars\nD.Jupiter","A.CO2\nB.H2O\nC.HCL\nD.NO2"]
answer=["A","D","C","C","B"]
user_ans=[]
max_points=5
total_points=0

for i in range(len(quiz)):
 print(f"Q{i+1}.{quiz[i]}\n,{options[i]}")
 user_ans.append((input("Enter the option(A/B/C/D):").upper()))
 if(user_ans[i]==answer[i]):
     total_points+=1
     print("-----Correct Answer-----")
 else:
    print(f"Wrong Answer!!!...Correct Option is:{answer[i]}")
print("Total Score:",total_points)
wrong_ans=max_points-total_points
print("Wrong Answers:",wrong_ans)
print("\nThanks for participating in Quiz")