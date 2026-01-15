import pandas as pd

def read_generated_data(data_path):
    """
    yeni oluşturulmuş özelliklerle kaydedilmiş veri setini okur
    :param data_path: verinin olduğu dizin
    :return: okunmuş dosyanın verisi dataframe olarak döner
    """
    print("\nGenerated data okunuyor...")
    return pd.read_csv(data_path + "/generated_data.csv", index_col=0)

def read_normalized_data(data_path):
    """
    ynormalize edilip kaydedilmiş veri setini okur
    :param data_path: verinin olduğu dizin
    :return: okunmuş dosyanın verisi dataframe olarak döner
    """
    print("\nNormalize edilmiş veri okunuyor...")
    return pd.read_csv(data_path + "/generated_data.csv", index_col=0)