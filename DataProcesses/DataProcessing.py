import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

class DataProcessing:
    """"Çalışmadaki verinin model için hazırlanması adımlarının bir araya getirildiği sınıftır"""

    @staticmethod
    def transformation_log_plus_one(data, dataset_path):
        """
        çarpıklık tespit edilen özellikler için log1plus logaritmik dönüşümü yapar
        :param data: veri seti
        :param dataset_path: oluşacak veri setinin kaydedileceği dizin
        :return: dönüştürülmüş veri seti
        """
        print("\nLog Plus One dönüşümü yapılıyor..")
        transformed_data = data.apply(np.log1p)

        print("Dönüşütürlmüş veri kaydediliyor..")
        transformed_data.to_csv(dataset_path + "/transformed_data.csv")

        return transformed_data

    @staticmethod
    def normalization_z_score(data, dataset_path):
        """
        çveri setindeki tüm özelllkler z-score a göre ölçeklendirir
        :param data: veri seti
        :param dataset_path: oluşacak veri setinin kaydedileceği dizin
        :return: ölçeklendirilmiş veri seti
        """
        print("\nNormalizasyon yapılıyor")
        #standardscaler z score kullanır varsayılan olarak
        scaler = StandardScaler()
        scaled_array = scaler.fit_transform(data)
        normalized_data = pd.DataFrame(scaled_array, index=data.index, columns=data.columns)

        print("Normalize edilmiş veri kaydediliyor..")
        normalized_data.to_csv(dataset_path + "/normalized_data.csv")

        return normalized_data
