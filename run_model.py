import pandas as pd
from Utils import ConfigHandler as ch
from Utils import DataReader as dr
from Models import KMeans as km
from Visualization import PCA
from Evaluations import FinalResult as fr


if __name__ == "__main__":
    try:
        # ayarları okur
        configs = ch.ConfigParser().read_config()
        generated_data = dr.read_generated_data(configs["datasets"]["path"])
        normalized_data = dr.read_normalized_data(configs["datasets"]["path"])

        print("\nAsıl model eğitimi başlıyor.")
        #asıl model eğitimi belirlenen küme sayısı ile gerçekleştirilir
        clustered_data = km.ModelKMeans.train_exact_model(data=normalized_data,
                                                          k=configs["model"]["k-means"]["k_ideal"],
                                                          data_path=configs["datasets"]["path"])

        #sonuçlar pca ile 2 boyuta indirilerek görselleştirilir
        PCA.plot_pca(data=normalized_data,
                     clusters=clustered_data,
                     k_ideal=configs["model"]["k-means"]["k_ideal"],
                     work_directory=configs["project"]["work_directory"])

        generated_data["Cluster"] = clustered_data
        # tüm kümelerin özelliklerinin ortalama değerleri ve kayıt sayıları hesaplanır konsola yansıtılır
        fr.final_result(generated_data)



    except Exception as e:
        raise e