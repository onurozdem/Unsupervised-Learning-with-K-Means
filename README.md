# Unsupervised-Learning-with-K-Means

Bir e-ticaret sitesinin 2 yıllık işlemlerini içeren Online Retail II - UCI Machine Learning Repository veri kümesi üzerinde k-Means ile müşteri segmentasyonu yapılacaktır.

## Gereklilikler
Bu proje Python 3.12.12 ile geliştirilmiştir.
kütüphane kurulumları projenin ana dizininde yer alan requirements.txt ile ```pip install -r requirements.txt``` komutuyla sağlanmaktadır.

## Kabuller
Bu proje sadece bir uci veri seti ve excel formatında çalışmaktadır. Başka veri setleri için UCI ise DataGetting sınıfının içine url güncellenerek eğer başka kaynaksa ilgili geliştirme yapılmalıdır.

k-Means için denenmesi istenen küme sayıları k_min ve k_max olarak belirlenmelidir.

Veri ön işlemedeki kontrollerdeki özellikler dğeiştirilmek istenen ilgili işlem için uygun dğeişken güncellenmelidir.

Çarpıklık için skewness tolerans ihtiyaca yönelik güncellenmelidir.

Projenin ayarları çalıştırmadan önce project_config.yaml üzerinden değiştirilebilir.

## Çalıştırma
Verinin çekilip, ön işlenmesi ve eğitim test için parçalanması amaçlı ilk olarak:

```python data_processes.py```

komutu çalıştırılır.


Sonrasında, ideal küme sayısının tespiti için elbow ve silhouette skorlarının hesaplanması için 

```python train_model.py```

komutu çalıştırılır.


Son olarak da, tespit edilen idel küme sayısı project_config.yaml üzerinde güncellendikten sonra kümelerin oluşturulması için 

```python run_model.py```

komutu çalıştırılır.



## Dosya Yapısı
```
 |- DataProcesses/
    |- DataGetting.py
    |- DataPreprocessing.py
    |- DataProcessing.py
    |- FeatureEngineering.py
 |- Datasets/
    |- UCITemp/
        |- empty.csv
 |- Evaluation
    |- FinalResult.py
    |- Skewness.py
 |- Models
    |- KMeans.py
 |- Report
    |- MakinaOgrenmesiFinalOdevOnurOzdemir.pdf
 |- Results
    |- ElbowSilhouette.png
    |- FirstElbowSilhouette.png
    |- FirstPCA.png
    |- PCA.png
    |- RFMDist.png
 |- Utils  
    |- ConfigParser.py
    |- DataReader.py
 |- Visualization
    |- Distribution.py
    |- ElbowSilhouette.py
    |- PCA.py
 |- .gitignore
 |- data_processes.py
 |- project_config.yaml
 |- README.md
 |- requirements.txt
 |- run_model.py
 |- train_model.py
```