from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

DATA = Path("data/esp32_sensor_log.csv")
SAMPLE_DATA = Path("data/sample_esp32_sensor_log.csv")
REPORTS = Path("reports")

REPORTS.mkdir(exist_ok=True)

if DATA.exists():
    data_file = DATA
else:
    data_file = SAMPLE_DATA
    print(f"WARNING: {DATA} not found. Using sample data: {SAMPLE_DATA}")

df = pd.read_csv(data_file)
df = df.dropna()

expected_cols = ["time_ms", "temp_c", "humidity_pct", "light_adc", "motion", "status"]
missing = [c for c in expected_cols if c not in df.columns]
if missing:
    raise ValueError(f"Missing required columns: {missing}")

df["time_s"] = df["time_ms"] / 1000.0

status_counts = df["status"].value_counts().to_dict()
summary_path = REPORTS / "project5_validation_summary.txt"

summary_text = []
summary_text.append("Project 5 ESP32 Hardware Validation Test Bench - Analysis Summary")
summary_text.append("=" * 72)
summary_text.append(f"Input file: {data_file}")
summary_text.append(f"Rows analyzed: {len(df)}")
summary_text.append("")
summary_text.append("Numeric summary:")
summary_text.append(df[["temp_c", "humidity_pct", "light_adc", "motion"]].describe().to_string())
summary_text.append("")
summary_text.append("Status counts:")
summary_text.append(str(status_counts))
summary_text.append("")
summary_text.append("Acceptance checks:")
summary_text.append(f"- At least 6 sample rows available: {'PASS' if len(df) >= 6 else 'FAIL'}")
summary_text.append(f"- No NaN rows after cleaning: PASS")
summary_text.append(f"- Humidity within 0-100%: {'PASS' if ((df['humidity_pct'] >= 0) & (df['humidity_pct'] <= 100)).all() else 'FAIL'}")
summary_text.append(f"- Light ADC changed across log: {'PASS' if df['light_adc'].max() > df['light_adc'].min() else 'FAIL'}")
summary_text.append(f"- Motion contains 0 or 1 values: {'PASS' if set(df['motion'].unique()).issubset({0, 1}) else 'FAIL'}")

summary_path.write_text("\n".join(summary_text), encoding="utf-8")
print("\n".join(summary_text))

# Temperature plot
plt.figure(figsize=(9, 5))
plt.plot(df["time_s"], df["temp_c"], marker="o", label="Temperature C")
plt.axhline(29, linestyle="--", label="WARN limit 29 C")
plt.axhline(32, linestyle="--", label="FAIL limit 32 C")
plt.xlabel("Time (s)")
plt.ylabel("Temperature (C)")
plt.title("ESP32 Temperature Validation")
plt.legend()
plt.tight_layout()
plt.savefig(REPORTS / "temperature_validation_plot.png", dpi=180)
plt.close()

# Light plot
plt.figure(figsize=(9, 5))
plt.plot(df["time_s"], df["light_adc"], marker="o", label="Light ADC")
plt.xlabel("Time (s)")
plt.ylabel("ADC counts")
plt.title("ESP32 LDR Light ADC Validation")
plt.legend()
plt.tight_layout()
plt.savefig(REPORTS / "light_adc_validation_plot.png", dpi=180)
plt.close()

# Optional PDF report if reportlab is installed
try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image

    pdf_path = REPORTS / "project5_validation_report.pdf"
    doc = SimpleDocTemplate(str(pdf_path), pagesize=letter, rightMargin=48, leftMargin=48, topMargin=48, bottomMargin=48)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("Project 5 ESP32 Hardware Validation Test Bench", styles["Title"]))
    story.append(Paragraph("Automated validation report generated from ESP32 CSV telemetry.", styles["BodyText"]))
    story.append(Spacer(1, 0.2 * inch))

    rows = [["Metric", "Value"],
            ["Rows analyzed", str(len(df))],
            ["Temperature range C", f"{df['temp_c'].min():.2f} to {df['temp_c'].max():.2f}"],
            ["Humidity range %", f"{df['humidity_pct'].min():.2f} to {df['humidity_pct'].max():.2f}"],
            ["Light ADC range", f"{int(df['light_adc'].min())} to {int(df['light_adc'].max())}"],
            ["Motion states observed", ", ".join(map(str, sorted(df['motion'].unique())))] ,
            ["Status counts", str(status_counts)]]
    table = Table(rows, colWidths=[2.3 * inch, 4.2 * inch])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E79")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story.append(table)
    story.append(Spacer(1, 0.3 * inch))

    for img_path in [REPORTS / "temperature_validation_plot.png", REPORTS / "light_adc_validation_plot.png"]:
        if img_path.exists():
            story.append(Image(str(img_path), width=6.4 * inch, height=3.55 * inch))
            story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("Limitations", styles["Heading2"]))
    story.append(Paragraph("DHT11 is a low-cost sensor and not precision-grade. LDR readings are relative ADC counts unless calibrated with a light meter. PIR motion detection can false-trigger and requires warm-up time.", styles["BodyText"]))
    doc.build(story)
    print(f"Saved {pdf_path}")

except Exception as e:
    print(f"PDF report skipped: {e}")

print("Saved reports/temperature_validation_plot.png")
print("Saved reports/light_adc_validation_plot.png")
print(f"Saved {summary_path}")
