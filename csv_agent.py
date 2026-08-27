import pandas as pd

df = pd.read_csv("sample_data.csv")

def answer_question(question):
    question = question.lower()
    
    if "highest sales" in question and "q3" in question:
        result = df[df['quarter'] == 'Q3'].loc[df[df['quarter'] == 'Q3']['sales'].idxmax(), 'region']
        return result
    
    elif "total sales" in question:
        return df['sales'].sum()
    
    elif "average sales" in question:
        return round(df['sales'].mean(), 2)
    
    elif "q3" in question and "growth" in question:
        q3_data = df[df['quarter'] == 'Q3'][['region', 'growth']]
        return "\n" + q3_data.to_string(index=False)
    
    else:
        return "Ask about: highest sales Q3, total sales, average sales, or Q3 growth"

if __name__ == "__main__":
    while True:
        q = input("\nQuestion: ")
        if q.lower() == "quit":
            break
        print(f"Answer: {answer_question(q)}")