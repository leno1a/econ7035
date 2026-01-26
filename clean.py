import pandas as pd


def clean(input1, input2):
    df1 = pd.read_csv(input1)
    df2 = pd.read_csv(input2)
    df1 = df1.rename(columns={'respondent_id': 'id'})
    df2 = df2.rename(columns={'respondent_id': 'id'})
    df = pd.merge(df1, df2, on='id', how='inner')
    df = df.dropna()
    df = df[~df['job'].str.contains('insurance', case=False, na=False)]
    return df


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser()

    parser.add_argument('input1', help='Data file1 (CSV)')
    parser.add_argument('input2', help='Data file2 (CSV)')
    parser.add_argument('output', help='Cleaned data file (CSV)')
    args = parser.parse_args()

    cleaned = clean(args.input1, args.input2)
    cleaned.to_csv(args.output, index=False)

    print(f'We have {cleaned.shape[0]} rows and {cleaned.shape[1]} columns in the final dataset.')
