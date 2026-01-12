from ucimlrepo import fetch_ucirepo
import pandas as pd
import os

class UCIDataGetting:
    """"UCI Veri Setlerinin çekminde kullanımak üzere geliştirilmiştir."""

    @staticmethod
    def get_data(uci_data_name, datasets_path):
        """
        kaggle sitesinden hazır veri setleri çekmek için ve projenin Datasets dizinine kaydetmek için geliştirilmiş fonksiyondur.
        :param uci_data_name: uci üzerindeki verinin yolu
        :param datasets_path: kalıcı olarak veri setinin kaydedileceği dizin
        :return: beliritlen kaggle hazır veri setini data frame olarak döner
        """
        # kaggle ayarları gerektiği için importtan önce burada yapıldı import işlemi

        print(f"\nVeri okunuyor: {uci_data_name}")

        if uci_data_name == "Online Retail II":
            if os.path.exists(datasets_path + "/all_data.csv"):
                print("Veri Dosyasında hazır veri mevcut. Bundan sonraki işlemler hazır veri üzerinden ilerleyecektir. Başka bir veri seti ile çalışılacaksa all_data.csv dosyasının silinmesi gerekmektedir.")
                data = pd.read_csv(datasets_path + "/all_data.csv")
            else:
                print("Hazırda veri seti bulunmuyor, veri çekilecektir.")
                url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00502/online_retail_II.xlsx"

                data = pd.read_excel(url)

                print(f"Veri okundu: {uci_data_name}")

                data.to_csv(datasets_path + "/all_data.csv")
                print("Veri kaydedildi.")
        else:
            raise NotImplementedError

        print(f"\nVeri Özellikleri Özeti:\n{data.describe()}")
        return data
