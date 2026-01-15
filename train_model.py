import pandas as pd
from Utils import ConfigHandler as ch
from Utils import DataReader as dr
from Models import KMeans as km
from Visualization import ElbowSilhouette as es

def train_model_kmeans(data, k_min, k_max):
    """
    ideal küme sayısı için elbow ve silhouette skorlarının hesaplanması için gerçekleştirilen eğitim
    :param data: veri seti
    :param k_min: denenecek min küme sayısı
    :param k_max: denenecek max küme sayısı
    :return: elbow ve silhouette skorlarını döner
    """
    print("\nModel Eğitimi başlıyor.")
    tmp_elbow_scores = []
    tmp_silhouette_scores = []
    k_range = range(k_min, k_max + 1)

    for k in k_range:
        elbow_score, silhouette_score = km.ModelKMeans.train_model(data, k)

        tmp_elbow_scores.append(elbow_score)
        tmp_silhouette_scores.append(silhouette_score)

        print(f"k={k} tamamlandı.")

    return tmp_elbow_scores, tmp_silhouette_scores


if __name__ == "__main__":
    try:
        # ayarları okur
        configs = ch.ConfigParser().read_config()
        #model eğitim denemelerine hazır normalize veri okunur
        normalized_data = dr.read_normalized_data(configs["datasets"]["path"])

        #skorlar hesaplanır, deneme eğitimleri
        elbow_scores, silhouette_scores = train_model_kmeans(data=normalized_data,
                                                             k_min=configs["model"]["k-means"]["k_min"],
                                                             k_max=configs["model"]["k-means"]["k_max"])

        #skorlar görselleştirilir
        es.plotting_elbow_silhouette_scores(elbow_scores=elbow_scores,
                                            silhouette_scores=silhouette_scores,
                                            k_range=range(configs["model"]["k-means"]["k_min"], configs["model"]["k-means"]["k_max"] + 1),
                                            work_directory=configs["project"]["work_directory"])


    except Exception as e:
        raise e