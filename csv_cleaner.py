from pathlib import Path
import pandas as pd


def merge_and_clean(input_dir: str, output_file: str) -> None:
    folder = Path(input_dir)
    files = list(folder.glob("*.csv")) + list(folder.glob("*.xlsx"))

    if not files:
        raise FileNotFoundError("لم يتم العثور على ملفات CSV أو XLSX داخل المجلد.")

    frames = []
    for file in files:
        if file.suffix.lower() == ".csv":
            df = pd.read_csv(file)
        else:
            df = pd.read_excel(file)
        df["source_file"] = file.name
        frames.append(df)

    merged = pd.concat(frames, ignore_index=True)

    # تنظيف أسماء الأعمدة وإزالة التكرار الكامل
    merged.columns = [str(col).strip().lower().replace(" ", "_") for col in merged.columns]
    merged = merged.drop_duplicates()

    out_path = Path(output_file)
    if out_path.suffix.lower() == ".csv":
        merged.to_csv(out_path, index=False)
    else:
        merged.to_excel(out_path, index=False)

    print(f"تم الحفظ بنجاح: {out_path} | عدد الصفوف النهائية: {len(merged)}")


if __name__ == "__main__":
    merge_and_clean("input_files", "cleaned_output.xlsx")