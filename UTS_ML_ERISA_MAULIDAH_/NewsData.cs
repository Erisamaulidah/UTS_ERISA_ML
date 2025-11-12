using Microsoft.ML.Data;

namespace FakeNewsDetection
{
    // Representasi data berita dari CSV
    public class NewsData
    {
        [LoadColumn(1)] // Kolom judul berita
        public string Title { get; set; }

        [LoadColumn(2)] // Kolom label: hoax, netral, atau valid
        public string Label { get; set; }
    }

    // Kelas untuk hasil prediksi
    public class NewsPrediction
    {
        [ColumnName("PredictedLabel")]
        public string PredictedLabel { get; set; }

        public float[] Score { get; set; }
    }
}
