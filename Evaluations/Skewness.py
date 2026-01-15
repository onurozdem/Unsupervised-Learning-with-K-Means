import numpy as np
from Visualization import Distribution as d

class Skewness:
    def __init__(self, work_directory):
        self.work_directory = work_directory

    def skewness_evaluation(self, data, skewness_tolerance, is_second=False):
        """
        Çarpıklık katsayısı kontrolü yapıp dönüşüme ihtiyacı kontrolü yapar
        :param data: veriseti
        :param skewness_tolerance: çarpıklık sonucunda tolere edilebilecek değer katsayısı
        :param is_second: fonksiyon 2. kez mi çağırılıyor kontrolü
        :return: dönüşüme ihtiyaç var mıdır cevabını boolean döner
        """
        if not is_second:
            d.generate_plot(data=data,
                            work_directory=self.work_directory)

        print("\nSkewness Evaluation Results:")
        skew_results = {}
        n = len(data)
        is_required_log_plus_one = False
        for col in data.columns:
            x = data[col]
            mean_x = np.mean(x)

            #Pay
            pay = np.sum((x - mean_x) ** 3) / n

            #Payda
            payda = np.sqrt(np.sum((x - mean_x) ** 2) / n) ** 3

            #Fisher-Pearson Katsayısı
            g1 = pay / payda

            skew_results[col] = g1
            print(f"{col} : {g1:.4f}")

            # az özellik olması nedeniyle bir değişkende tespit edilmesi karar için yeterlidir
            if g1 != 0 and ((-1 *skewness_tolerance) > g1 or skewness_tolerance < g1):
                is_required_log_plus_one = True

        if is_required_log_plus_one:
            print("Çarpıklık değeri toleransın dışındadır. Log-plus-one logaritmik dönüşümü gereklidir!")
        else:
            print("Çarpıklık tolerans içindedir.")
        return is_required_log_plus_one