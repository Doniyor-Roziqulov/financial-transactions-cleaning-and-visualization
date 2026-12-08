import pandas as pd

df = pd.read_csv("dirty_financial_transactions.csv")

original = df.copy()
# 1. Sanalarni tekshirish
raw_dates = df["Transaction_Date"].astype("string").str.strip()
df["Transaction_Date"] = pd.to_datetime(
    raw_dates, format="%Y-%m-%d", errors="coerce"
)
df["Invalid_Date"] = (
    raw_dates.fillna("").ne("") & df["Transaction_Date"].isna()
)

# 2. Narx va miqdorni raqamga aylantirish
raw_prices = df["Price"].astype("string").str.strip()
price_text = raw_prices.str.replace("$", "", regex=False).str.strip()
df["Price"] = pd.to_numeric(price_text, errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

# 3. To‘lov usuli va status yozilishini bir xil qilish
payment = df["Payment_Method"].astype("string").str.strip().str.casefold()
df["Payment_Method"] = payment.replace({
    "pay pal": "PayPal",
    "paypal": "PayPal",
    "creditcard": "Credit Card",
    "credit card": "Credit Card",
})

df["Transaction_Status"] = (
    df["Transaction_Status"].astype("string").str.strip().str.capitalize()
)

df["Transaction_Status"] = df["Transaction_Status"].replace({
    "Complete": "Completed"
})

print("\nTozalangan statuslar:")
print(df["Transaction_Status"].value_counts(dropna=False))

# 4. Tekshirish kerak bo‘lgan qatorlarni belgilash
df["Needs_Review"] = (
    df["Invalid_Date"]
    | df[["Transaction_Date", "Price", "Quantity", "Transaction_Status"]]
        .isna().any(axis=1)
    | df["Price"].lt(0)
    | df["Quantity"].lt(0)
)

# 5. Yangi CSV faylga saqlash
df.to_csv("sales_cleaned.csv", index=False, encoding="utf-8-sig")

print("Jami qatorlar:", len(df))
print("Tekshirish kerak:", df["Needs_Review"].sum())
print("Saqlandi: sales_cleaned.csv")

report = pd.Series({
    "Noto‘g‘ri sana": df["Invalid_Date"].sum(),
    "Sana yo‘q yoki o‘qilmadi": df["Transaction_Date"].isna().sum(),
    "Narx yo‘q yoki raqamga aylanmadi": df["Price"].isna().sum(),
    "Miqdor yo‘q yoki raqamga aylanmadi": df["Quantity"].isna().sum(),
    "Status bo‘sh": df["Transaction_Status"].isna().sum(),
    "Manfiy narx": df["Price"].lt(0).sum(),
    "Manfiy miqdor": df["Quantity"].lt(0).sum(),
})

report = pd.Series({
    "Noto‘g‘ri sana": df["Invalid_Date"].sum(),
    "Sana yo‘q yoki o‘qilmadi": df["Transaction_Date"].isna().sum(),
    "Narx yo‘q yoki raqamga aylanmadi": df["Price"].isna().sum(),
    "Miqdor yo‘q yoki raqamga aylanmadi": df["Quantity"].isna().sum(),
    "Status bo‘sh": df["Transaction_Status"].isna().sum(),
    "Manfiy narx": df["Price"].lt(0).sum(),
    "Manfiy miqdor": df["Quantity"].lt(0).sum(),
})

print(report.sort_values(ascending=False).to_string())

print("\nO‘qilmagan sanalardan 25 ta namuna:")
unread_dates = raw_dates[df["Invalid_Date"]].drop_duplicates()
print(unread_dates.head(25).to_string(index=False))

print("\nRaqamga aylanmagan asl narxlar:")
failed_prices = raw_prices[df["Price"].isna()]
print(failed_prices.fillna("<bo‘sh>").value_counts().head(15).to_string())

check = pd.DataFrame({
    "Status": df["Transaction_Status"].fillna("Bo‘sh"),
    "Manfiy narx": df["Price"].lt(0),
    "Manfiy miqdor": df["Quantity"].lt(0),
})

print(check.groupby("Status").agg(
    jami_qator=("Status", "size"),
    manfiy_narx=("Manfiy narx", "sum"),
    manfiy_miqdor=("Manfiy miqdor", "sum"),
).to_string())


ids = df["Transaction_ID"].astype("string").str.strip()
valid_ids = ids.notna() & ids.ne("")
repeated_ids = ids[valid_ids].value_counts()

print("\nBir necha qatorda uchragan tranzaksiya ID'lari:")
print(repeated_ids[repeated_ids.gt(1)].head(10).to_string())

print("\nBo‘sh tranzaksiya ID'lari:", (~valid_ids).sum())

original_ids = original["Transaction_ID"].astype("string").str.strip()

print("\nT22566 tranzaksiyasining asl qatorlari:")
print(original.loc[original_ids.eq("T22566")].to_string(index=False))

print("\nBarcha ustunlari bir xil bo‘lgan ortiqcha qatorlar:")
print(original.duplicated().sum())

original_ids = original["Transaction_ID"].astype("string").str.strip()
has_id = original_ids.fillna("").ne("")

# Asl ma'lumot bo‘yicha to‘liq takrorlarni aniqlash
duplicate_rows = has_id & original.duplicated(keep="first")

deduplicated = df.loc[~duplicate_rows].copy()
deduplicated.to_csv(
    "sales_deduplicated.csv", index=False, encoding="utf-8-sig"
)

print("Ajratilgan takrorlar:", duplicate_rows.sum())
print("Qolgan qatorlar:", len(deduplicated))

# ID bo‘sh bo‘lsa ham qatorni tekshiruvga belgilash
missing_id = (
    deduplicated["Transaction_ID"]
    .astype("string")
    .str.strip()
    .fillna("")
    .eq("")
)
deduplicated["Needs_Review"] = deduplicated["Needs_Review"] | missing_id

review_mask = deduplicated["Needs_Review"]
ready = deduplicated.loc[~review_mask]
review = deduplicated.loc[review_mask]

ready.to_csv("sales_ready.csv", index=False, encoding="utf-8-sig")
review.to_csv("sales_review.csv", index=False, encoding="utf-8-sig")

print("Tekshiruvdan o‘tgan qatorlar:", len(ready))
print("Qo‘lda tekshiriladigan qatorlar:", len(review))