import pandas as pd
from Utils import ConfigHandler as ch
from DataProcesses import DataGetting as dg
#from DataProcesses import DataPreprocessing as dp

def get_data(data_platform, data_name, dataset_path):
    """
    veri çekimini yapan fonksiyon için arayüzdür
    :param data_platform: verinin hangi platformdan çekileceği belirtilir
    :param data_name: veri setinin adıdır
    :param dataset_path: verinin kaydedileceği veri dizini
    :return: çekilmiş veri seti tek bir dataframe olarak döner
    """
    try:
        if data_platform == "uci":
            data_df = dg.UCIDataGetting().get_data(uci_data_name=data_name,
                                                   datasets_path=dataset_path)
        else:
            raise NotImplementedError

        return data_df
    except Exception as e:
        raise Exception("Data getting error") from e

def preprocess_data(data, drop_features, target_feature, binary_label_threshold):
    """
    gereksiz kolonların silinmesi, ikili sınıflandırma için verinin etiketlenmesi
    :param data: kullanılacak veri seti
    :param drop_features: silinceke özellikler
    :param target_feature: hedef dğeişken
    :param binary_label_threshold: ikili sınıf için özellik içindeki belirlenen eşik değeri
    :return: etiketlenmiş veri döner
    """
    try:
        dpc = dp.DataPreprocessing
        dropped_feature_data = dpc.remove_features(data=data,
                                                   drop_features=drop_features)
        labelled_data = dpc.labeling_data_as_binary(data=dropped_feature_data,
                                                    target_feature=target_feature,
                                                    binary_label_threshold=binary_label_threshold)

        return labelled_data
    except Exception as e:
        raise Exception("Data preprocessing error") from e

def feature_engineering(data, generate_features):
    """
    gereksiz kolonların silinmesi, ikili sınıflandırma için verinin etiketlenmesi
    :param data: kullanılacak veri seti
    :param generate_features: türetilecek özelliklerin listesi
    :return: türetilmiş veri seti döndürülür
    """
    try:
        new_data = None
        for feature in generate_features:
            pass

        return new_data
    except Exception as e:
        raise Exception("Data preprocessing error") from e


if __name__ == "__main__":
    try:
        # ayarları okur
        configs = ch.ConfigParser().read_config()
        # veriyi çeken fonksiyonu tetikler
        data_df = get_data(data_platform=configs["datasets"]["data_platform"],
                           data_name=configs["datasets"]["uci_dataset_name"],
                           dataset_path=configs["datasets"]["path"])

        a = 1

        """generated_data = feature_engineering(data=data_df,
                                             generate_features=configs ["datasets"]["generate_features"])"""

        # belirlenen ön işleme adımlarını tetikler
        """processed_data = preprocess_data(data=data_df,
                                         drop_features=configs["datasets"]["drop_features"],
                                         target_feature=configs["datasets"]["target_feature"],
                                         binary_label_threshold=configs["datasets"]["binary_label_threshold"])"""
    except Exception as e:
        raise e