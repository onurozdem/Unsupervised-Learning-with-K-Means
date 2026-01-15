import pandas as pd


class FeatureEngineering:
    """RFM özelliklerinin oluşturulmasını sağlayan sınıf"""
    @staticmethod
    def calculate_recency(data):
        """
        müşteri bazlı son harcama gününden itibaren geçen süreyi hesaplar
        :param data: veri seti
        :return: recency kolonu döner sadece
        """
        recency_data = {}
        data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])
        today_date = data["InvoiceDate"].max()

        tmp_data = data.groupby("Customer ID").agg({"InvoiceDate": lambda date: (today_date - date.max()).days,})
        recency_data["Recency"] = tmp_data["InvoiceDate"]
        recency_data = pd.DataFrame(recency_data)
        return recency_data

    @staticmethod
    def calculate_frequency(data):
        """
        müşteri bazlı harcama sıklığını hesaplar
        :param data: veri seti
        :return: frequency kolonu döner sadece
        """
        frequency_data = {}
        tmp_data = data.groupby("Customer ID").agg({"Invoice": lambda num: num.nunique(),})
        frequency_data["Frequency"] = tmp_data["Invoice"]
        return pd.DataFrame(frequency_data)

    @staticmethod
    def calculate_monetary(data):
        """
        müşteri bazlı toplam harcama tutarı hesaplanır
        :param data: veri seti
        :return: monetary kolonu döner sadece
        """
        monetary_data = {}
        data['TotalPrice'] = data['Quantity'] * data['Price']
        tmp_data = data.groupby("Customer ID").agg({"TotalPrice": lambda price: price.sum(),})
        monetary_data["Monetary"] = tmp_data["TotalPrice"]
        return pd.DataFrame(monetary_data)