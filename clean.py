import pandas as pd

#Task 2
def merge(input1, input2):
    df_contact = pd.read_csv(input1)
    df_other = pd.read_csv(input2)

    df_merged = pd.merge(df_contact, df_other, left_on="respondent_id", right_on="id", how='inner')
    
    df_clean = df_merged.dropna()
    
    df_cleaned = df_clean[~df_clean["job"].str.contains("insurance", case=False, na=False)].drop(columns=["id"])#case=False不区分大小写, ～表示把上面的True/False全部反過來
    return df_cleaned

if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument('input1', help='Path to respondent_contact.csv')
    parser.add_argument('input2', help='Path to respondent_other.csv')
    parser.add_argument('output', help='Cleaned&merged data file (CSV)')
    args = parser.parse_args()

    cleaned = merge(args.input1, args.input2)
    cleaned.to_csv(args.output, index=False)

    #Task3
    print(f"The shape of of the output file: {cleaned.shape}")