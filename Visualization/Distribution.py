import os
import matplotlib.pyplot as plt

def generate_plot(data, work_directory):
    """
    veri setinde RFM kolonlarının görselleştirilmesi ve görüntünün kaydedilmesi
    :param data: veri seti
    :param work_directory: projenin çalıştığı dizin
    :return:
    """
    print("\nPlotting Data Distribution")
    fig, ax = plt.subplots(1, 3, figsize=(15, 5))

    # 1. Recency Histogramı
    ax[0].hist(data['Recency'], bins=20, color='skyblue', edgecolor='black')
    ax[0].set_title('Recency Dağılımı')
    ax[0].set_xlabel('Gün Sayısı')

    # 2. Frequency Histogramı
    ax[1].hist(data['Frequency'], bins=50, color='salmon', edgecolor='black')
    ax[1].set_title('Frequency Dağılımı')
    ax[1].set_xlabel('İşlem Sayısı')

    # 3. Monetary Histogramı
    ax[2].hist(data['Monetary'], bins=50, color='lightgreen', edgecolor='black')
    ax[2].set_title('Monetary Dağılımı')
    ax[2].set_xlabel('Toplam Tutar')

    plt.tight_layout()
    plt.savefig(work_directory + '/Results/RFMDist.png')
    plt.show()