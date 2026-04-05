import pandas as pd
import matplotlib.pyplot as plt
data = {
    "name": ["Ali", "Sara", "Hossam", "Mona", "Rodina", "Hassan", "Ibrahim", "Khaled", "Loda"],
    "grade": [85, 90, 78, 92, 88, 90, 70, 80, 70]
}    

df=pd.DataFrame(data)

print("Average:", df["grade"].mean())
print("max:",df["grade"].max())
print("min:",df["grade"].min())

plt.bar(df["name"],df["grade"])

plt.title("students grade")
plt.xlabel("student")
plt.ylabel("grade")

plt.show()

      
