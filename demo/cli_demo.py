"""Backup demo without Streamlit:  python demo/cli_demo.py"""
from demo_data import config, load, predict_row, presentation_examples


def main():
    configs, test, _ = load()
    print("Historical sensor data demonstration - not connected to live physical sensors.")
    for label, i in presentation_examples(test).items():
        row = test.loc[i]
        print(f"\n--- {label}: {row['timestamp']} ---")
        print(f"  Light (lux) S1-S4: {[int(row[c]) for c in config.SENSOR_GROUPS['Light']]}")
        print(f"  CO2: {int(row['S5_CO2'])} ppm   motion (PIR): {int(row['S6_PIR'])},{int(row['S7_PIR'])}")
        for name in configs:
            pred, _ = predict_row(configs, name, row)
            print(f"  {name:<45} predicts {pred}")
        print(f"  ACTUAL: {int(row[config.TARGET])}")


if __name__ == "__main__":
    main()
