def final_result(clustered_data):
    """
    k-Means ile kümelenmiş verinin özelliklerinin ortalama değerleri ve kayıt sayını hesaplayıp konsola basar
    :param clustered_data: kümelenmiş veri seti
    """
    summary = clustered_data.groupby('Cluster').agg({
        'Recency': 'mean',
        'Frequency': 'mean',
        'Monetary': 'mean',
        'Cluster': 'count'
    }).rename(columns={'Cluster': 'Müşteri Sayısı'}).round(1)

    print(summary)