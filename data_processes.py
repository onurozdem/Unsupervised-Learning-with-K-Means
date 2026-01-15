import pandas as pd
from Utils import ConfigHandler as ch
from DataProcesses import DataGetting as dg
from DataProcesses import DataPreprocessing as dpp
from DataProcesses import DataProcessing as dp
from DataProcesses import FeatureEngineering as fe
from Evaluations import Skewness as sk

def get_data(data_platform, data_name, dataset_path):
    """
    ana veri setini okur
    :param data_platform: verinin çekileceği platform
    :param data_name: verinin çekileceği platformdaki veri setinin adı
    :param dataset_path: verinin mevcut mu kontrolü yapılacağı veri dizni
    :return: okunmuş veri data frame olarak döner
    """
    try:
        if data_platform == "uci":
            tmp_data_df = dg.UCIDataGetting().get_data(uci_data_name=data_name,
                                                   datasets_path=dataset_path)
        else:
            raise NotImplementedError

        return tmp_data_df
    except Exception as e:
        raise Exception("Data getting error") from e

def preprocess_data(data, dataset_path, none_control_features, negative_control_features, drop_feature_with_control_char, data_type_converter):
    """
    verinin boş, negatif, tanımsızlık kontrollerinin yapılıp filitrelendiği fonksiyon
    :param data: veri seti
    :param dataset_path: ara çıktıarın kaydedielceği veri dizini
    :param none_control_features: null kontrolü yapılacak özellikler
    :param negative_control_features: negatif değer kontrolü yapılacak özellikler
    :param drop_feature_with_control_char: belirli bir karaktere göre filitrelenecek özellikler
    :param data_type_converter: veri dönüşümü yapılacak özellikler ve veri tiprleri
    :return: ön işlenmiş veri dataframe olarak döner
    """
    try:
        dpc = dpp.DataPreprocessing
        tmp_processed_data = dpc.drop_nan_data(data=data,
                                               none_control_features=none_control_features)
        tmp_processed_data = dpc.drop_negative_data(data=tmp_processed_data,
                                                    negative_control_features=negative_control_features)
        tmp_processed_data = dpc.drop_feature_with_control_char(data=tmp_processed_data,
                                                                control_char=drop_feature_with_control_char)

        tmp_processed_data = dpc.dataset_type_converter(data=tmp_processed_data,
                                                        data_type_converter=data_type_converter)

        tmp_processed_data.to_csv(dataset_path + "/processed_data.csv")
        print("\nSaved Processed Data")

        return tmp_processed_data
    except Exception as e:
        raise Exception("Data preprocessing error") from e

def feature_engineering(data, dataset_path, generate_features, monetary_threshold):
    """
    RFM özelliklerinin oluşturulmasını tetikler
    :param data: veri seti
    :param dataset_path: ara çıktıarın kaydedielceği veri dizini
    :param generate_features: üretilecek özellikler
    :param monetary_threshold: veriyi asıl model eğitimi için filitrelenecek toplam harcama eşik değeri beliritilir. Uç verileri elemek amaçlı
    :return: oluşturulmuş özelliklerin data frame olarak döner
    """
    try:
        new_data = []
        #döngüde dinamik fonksiyon çağırmak için kullanılır
        for feature in generate_features:
            func = getattr(fe.FeatureEngineering, "calculate_" + feature)
            tmp_data = func(data)
            new_data.append(tmp_data)

        tmp_generated_data = pd.concat(new_data, axis=1)

        print(f"\nReceny 0 ları ve Monetary 40k dan büyük elemeden önce veri seti uzunluğu: {len(tmp_generated_data)}")
        tmp_generated_data = tmp_generated_data[tmp_generated_data["Recency"] > 0]
        tmp_generated_data = tmp_generated_data[tmp_generated_data["Monetary"] < monetary_threshold]
        print(f"Receny 0 ları ve Monetary 40k dan büyük elemeden sonra veri seti uzunluğu:  {len(tmp_generated_data)}")

        tmp_generated_data.to_csv(dataset_path + "/generated_data.csv")
        print("\nSaved Generated Data")
        return tmp_generated_data
    except Exception as e:
        raise Exception("Feature generate error") from e

def evaluate_skewness(data, work_directory, skewness_tolerance, is_second=False):
    """
    çarpıklık kontrolü yapar
    :param data: veri seti
    :param work_directory: projenin çalıştığı dizin
    :param skewness_tolerance: çarpıklık katsayısındaki tolerans katsayaısı
    :param is_second: 2. kez mi çalıştırılıyor
    :return: log dönüşüme ihtiyaç var mı boolean değer döner
    """
    try:

        skc = sk.Skewness(work_directory=work_directory)
        tmp_logp1_decision = skc.skewness_evaluation(data=data,
                                                     skewness_tolerance=skewness_tolerance,
                                                     is_second=is_second)

        return tmp_logp1_decision
    except Exception as e:
        raise Exception("Evaluate skewness error") from e

def logp1_transformation(data, dataset_path):
    """
    çarpıklığa sahipse log1p log dönüşümü gerçekleştirilir
    :param data: veri seti
    :param dataset_path: ara çıktının kaydedileceği veri dizini
    :return:
    """
    try:
        tmp_logp1_decision = dp.DataProcessing.transformation_log_plus_one(data=data,
                                                                           dataset_path=dataset_path)
        return tmp_logp1_decision
    except Exception as e:
        raise Exception("Log Plus One Transformation error") from e

def normalization_z_score(data, dataset_path):
    """
    verilen veri setini z-score a göre normalize eder
    :param data: veri seti
    :param dataset_path: ara çıktıların kaydedileceği veri dizini
    :return: normalize edilmiş veriyi döner
    """
    try:
        tmp_normalized_data = dp.DataProcessing.normalization_z_score(data=data,
                                                                      dataset_path=dataset_path)
        return tmp_normalized_data
    except Exception as e:
        raise Exception("Log Plus One Transformation error") from e


if __name__ == "__main__":
    try:
        # ayarları okur
        configs = ch.ConfigParser().read_config()
        # veriyi çeken fonksiyonu tetikler
        data_df = get_data(data_platform=configs["datasets"]["data_platform"],
                           data_name=configs["datasets"]["uci_dataset_name"],
                           dataset_path=configs["datasets"]["path"])

        # belirlenen ön işleme adımlarını tetikler
        processed_data = preprocess_data(data=data_df,
                                         dataset_path=configs["datasets"]["path"],
                                         none_control_features=configs["datasets"]["none_control_features"],
                                         negative_control_features=configs["datasets"]["negative_control_features"],
                                         drop_feature_with_control_char=configs["datasets"]["drop_feature_with_control_char"],
                                         data_type_converter=configs["datasets"]["data_type_control"])

        #RFM özelliklerinin oluşturulması
        generated_data = feature_engineering(data=processed_data,
                                             dataset_path=configs["datasets"]["path"],
                                             generate_features=configs["datasets"]["generate_features"],
                                             monetary_threshold=configs["model"]["k-means"]["monetary_threshold"])

        #çarpıklık kontrolü ve log dönüşümü
        print("\nÇarpıklık Kontrolü")
        skewness_loop = True
        loop_count = 1
        is_second = False
        transformed_data = generated_data.copy()
        while skewness_loop:
            print(f"Çarpıklık kontrol sayısı{loop_count}")
            if loop_count == 2:
                is_second = True
            if loop_count == 3:
                skewness_loop = False
            logp1_decision = evaluate_skewness(data=transformed_data,
                                               work_directory=configs["project"]["work_directory"],
                                               skewness_tolerance=configs["datasets"]["skewness"]["tolerance"],
                                               is_second=is_second)

            if logp1_decision:
                transformed_data = logp1_transformation(data=generated_data,
                                                        dataset_path=configs["datasets"]["path"])
            else:
                skewness_loop = False
            loop_count += 1

        #normalizasyon
        normalized_data = normalization_z_score(data=transformed_data,
                                                dataset_path=configs["datasets"]["path"])


    except Exception as e:
        raise e