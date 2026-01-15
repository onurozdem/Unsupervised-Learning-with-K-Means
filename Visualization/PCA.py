from sklearn.decomposition import PCA
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

def plot_pca(data, clusters, k_ideal, work_directory):
    """
    2 boyutlu pca uygulayıp görselleştirilmesini kümelenmiş veri üzerinde yapar ve görseli kaydeder
    :param data: veri seti
    :param clusters: k-means in oluşturduğu kümeler bilgisi
    :param k_ideal: ideal küme sayısı
    :param work_directory: projenin çalıştığı dizin
    :return:
    """
    pca = PCA(n_components=2)
    pca_components = pca.fit_transform(data)


    pca_df = pd.DataFrame(data=pca_components, columns=['PCA1', 'PCA2'])
    pca_df['Cluster'] = clusters


    plt.figure(figsize=(12, 8))
    sns.scatterplot(
        x='PCA1',
        y='PCA2',
        hue='Cluster',
        data=pca_df,
        palette='tab10',
        s=100,
        alpha=0.8
    )
    plt.title(f'K-Means Kümeleme Sonuçları (k={k_ideal}) - PCA Görselleştirmesi', fontsize=15)
    plt.xlabel('Principal Component 1')
    plt.ylabel('Principal Component 2')
    plt.legend(title='Küme No', loc='best')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.savefig(work_directory + '/Results/PCA.png')
    plt.show()