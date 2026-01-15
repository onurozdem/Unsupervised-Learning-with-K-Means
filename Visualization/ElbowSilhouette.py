import matplotlib.pyplot as plt

def plotting_elbow_silhouette_scores(elbow_scores, silhouette_scores, k_range, work_directory):
    """
    elbow ve silhouette skorlarının görselleştirilmesi ve kaydedilmesi
    :param elbow_scores: elbow skorları
    :param silhouette_scores: silhouette skorları
    :param k_range: denen k değerleri aralığı
    :param work_directory: proje çalışma dizini
    :return:
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

    ax1.plot(k_range, elbow_scores, 'bo-', markersize=8)
    ax1.set_title('Elbow (Dirsek) Metodu')
    ax1.set_xlabel('Küme Sayısı (k)')
    ax1.set_ylabel('WCSS (Inertia)')
    ax1.grid(True)

    ax2.plot(k_range, silhouette_scores, 'ro-', markersize=8)
    ax2.set_title('Silhouette Analizi')
    ax2.set_xlabel('Küme Sayısı (k)')
    ax2.set_ylabel('Silhouette Skoru')
    ax2.grid(True)

    plt.tight_layout()
    plt.savefig(work_directory + '/Results/ElbowSilhouette.png')
    plt.show()