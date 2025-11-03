
import pandas as pd
import plotly.express as px

def main():
    data_path = "sample_data/students.csv"
    df = pd.read_csv(data_path)

    print("Student grade data:")
    print(df.to_string(index=False))

    # Show descriptive statistics for the grade distribution
    stats = df["grade"].describe()
    print("\nGrade statistics:")
    print(stats.to_string())

    fig = px.bar(df, x="name", y="grade", color_discrete_sequence=px.colors.qualitative.Pastel)
    fig.show()

    #to wrute out avarge 
    stats.loc["section average"] = stats["mean"]

    print("\nGrade statistics:")
    print(stats.to_string())



if __name__ == "__main__":
    main()


