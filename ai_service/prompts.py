"""Prompt template'leri — NutriCheck için modelin ne sorulduğunu tanımlar.

Template'leri saf string olarak tut, routes.py içinde `.format()` ile doldur.
"""

MAIN_PROMPT = (
    "Aşağıdaki ürün bilgileri ve besin değerleri temel alınarak, "
    "sıradan bir tüketicinin anlayacağı sade Türkçe açıklama yaz.\n"
    "Yanıtta sadece ürünün beslenme profili ve Nutri-Score'unu açıkla. "
    "Sağlık tavsiyesi verme, sadece bilgilendirici bir özet ver.\n"
    "Eğer bazı değerler eksikse bunu kısa biçimde belirt.\n\n"
    "Ürün bilgileri:\n{content}\n\n"
    "Cevabını açık, net ve kısa tut."
)
