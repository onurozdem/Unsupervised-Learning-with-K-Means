import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

class DataPreprocessing:
    """"Çalışmadaki veri ön işleme adımlarının bir araya getirildiği sınıftır"""

    @staticmethod
    def drop_nan_data(data, none_control_features=[]):
        """
        belirtilen özelliklerdeki null satırlar silinir
        :param data: veri seti
        :param none_control_features: null kontrolü yapılması istenen özellikler
        :return: filitrelenmiş veriseti
        """
        if len(none_control_features) == 0:
            # Liste boşsa tüm sütunlarda NaN kontrolü yap
            print(f"\nnull temizlenmesi öncesi satır sayısı: {len(data)}")
            df = data.dropna()
            print(f"{none_control_features} kolonlarındaki null değerlerin temizlenmesi sonrası kalan satır sayısı: {len(df)}")
            return df
        else:
            # Sadece belirtilen sütunlara göre sil
            print(f"\nnull temizlenmesi öncesi satır sayısı: {len(data)}")
            df = data.dropna(subset=none_control_features)
            print(f"{none_control_features} kolonlarındaki null değerlerin temizlenmesi sonrası kalan satır sayısı: {len(df)}")
            return df

    @staticmethod
    def drop_negative_data(data, negative_control_features=[]):
        """
        beliritilen özelliklerden negatif değerler içeren satırları siler
        :param data: veri seti
        :param negative_control_features: negatif kontrol yapılması istenen özellikler
        :return: filitrelenmiş veriseti
        """
        if len(negative_control_features) == 0:
            raise NotImplementedError
        else:
            print(f"\nnegatif değer temizlenmesi öncesi satır sayısı: {len(data)}")
            df = data.copy()
            for col in negative_control_features:
                # İlgili kolonu 0'dan büyük olanları filtrele
                df = df[df[col] > 0]

            print(f"{negative_control_features} kolonlarındaki negatif değerlerin temizlenmesi sonrası kalan satır sayısı: {len(df)}")
            return df

    @staticmethod
    def drop_feature_with_control_char(data, control_char={}):
        """
        beliritlen özelliklerin belirli karaterleri içeren satırlarını filitreler
        :param data: veri seti
        :param control_char: kontrol krakterleri özellik bazında dictionarysi
        :return: filitrelenmiş veriseti
        """
        if len(control_char.keys()) == 0:
            raise NotImplementedError
        else:
            print(f"\nnegatif değer temizlenmesi öncesi satır sayısı: {len(data)}")
            df = data.copy()
            for col, char in control_char.items():
                # Kolonu string'e çevir ve 'startswith' ile kontrol et
                df = df[~df[col].astype(str).str.startswith(tuple(char))]
            print(f"{control_char} kolonlarındaki karakter kontrol değerlerin temizlenmesi sonrası kalan satır sayısı: {len(df)}")
            return df

    @staticmethod
    def dataset_type_converter(data, data_type_converter={}):
        """
        belirtilen alanlar için veri setindeki türünü değiştirir
        :param data: veri seti
        :param data_type_converter: tür dönüşümü yapılması istenen özellikler ve  hedeflenen veri tipi dict
        :return:
        """
        if len(data_type_converter.keys()) == 0:
            raise NotImplementedError
        else:
            print(f"\nVeri seti dönüşümleri yapılıyor: {data_type_converter}")

            for col, col_type in data_type_converter.items():
                data[col] = data[col].astype(col_type)
        return data

