import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score as sc


class ModelKMeans:

    @staticmethod
    def train_model(data, k):
        """
        modelin analizi için gerçekleştirilen eğitim
        :param data: veri seti
        :param k: belirlenmesi istenen küme sayısı
        :return: elbow ve silhouette skorlarını döner
        """
        print("\nTraining KMeans...")
        kmeans = KMeans(n_clusters=k, n_init=10, random_state=42)
        kmeans.fit(data)

        elbow_score = kmeans.inertia_
        silhouette_score = sc(data, kmeans.labels_)

        return elbow_score, silhouette_score

    @staticmethod
    def train_exact_model(data, k, data_path):
        """
        modelin asıl eğitimi ve kümeleme gerçekleştirmesi için kullanılır
        :param data: veri seti
        :param k: belirlenmesi istenen küme sayısı
        :param data_path: oluşturulan kümelerin verisinin kaydedilecğei dizin
        :return: kümelerin oluşturulduğu kolonu döner
        """
        print("\nTraining Exact KMeans...")

        kmeans = KMeans(n_clusters=k, n_init=10, random_state=42)
        clustered_data = kmeans.fit_predict(data)

        print("Asıl Model Sınıflar verisi kaydediliyor..")

        pd.DataFrame(clustered_data).to_csv(data_path + "/clusters.csv")

        return clustered_data
