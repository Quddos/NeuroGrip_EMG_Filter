
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load the EMG dataset
df = pd.read_csv("neurogrip_calibration.csv")

# 2. Convert timestamp into datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# 3. Display dataset information
print("\nDATASET OVERVIEW")
print("----------------")
print("Total records:", len(df))
print("\nRecords per condition:")
print(df["condition"].value_counts())

# 4. Calculate descriptive statistics
conditions = ["REST", "CONTRACTION", "RECOVERY"]

print("\nDESCRIPTIVE STATISTICS")
print("----------------------")

for condition in conditions:

    data = df.loc[
        df["condition"] == condition,
        "envelope"
    ]

    print(f"\n{condition}")
    print("Mean:", round(data.mean(), 2))
    print("Median:", round(data.median(), 2))
    print("Standard deviation:", round(data.std(), 2))
    print("Minimum:", round(data.min(), 2))
    print("Maximum:", round(data.max(), 2))
    print("5th percentile:", round(data.quantile(0.05), 2))
    print("95th percentile:", round(data.quantile(0.95), 2))

# 5. Calculate proposed threshold
rest = df.loc[
    df["condition"] == "REST", "envelope"
]

contraction = df.loc[
    df["condition"] == "CONTRACTION", "envelope"
]

rest_95 = rest.quantile(0.95)
contraction_10 = contraction.quantile(0.10)

activation_threshold = (rest_95 + contraction_10) / 2

print("\nTHRESHOLD ANALYSIS")
print("------------------")
print("REST 95th percentile:", round(rest_95, 2))
print("CONTRACTION 10th percentile:", round(contraction_10, 2))
print("Provisional activation threshold:",
      round(activation_threshold, 2))

# # 6. Plot envelope distributions
# plt.figure(figsize=(10, 6))

# for condition in conditions:
#     data = df.loc[
#         df["condition"] == condition,
#         "envelope"
#     ]

#     plt.hist(
#         data,
#         bins=40,
#         alpha=0.45,
#         label=condition
#     )

# plt.axvline(
#     activation_threshold,
#     linestyle="--",
#     label="Proposed threshold"
# )

# plt.xlabel("EMG Envelope")
# plt.ylabel("Frequency")
# plt.title("EMG Envelope Distribution by Condition")
# plt.legend()
# plt.grid(alpha=0.2)
# plt.tight_layout()
# plt.show()

# HISTOGRAM ANALYSIS
# # SECOND ONE
# plt.figure(figsize=(11, 6))

# conditions = ["REST", "CONTRACTION", "RECOVERY"]

# for condition in conditions:

#     data = df.loc[
#         df["condition"] == condition,
#         "envelope"
#     ]

#     plt.hist(
#         data,
#         bins=40,
#         alpha=0.45,
#         label=condition
#     )

# plt.axvline(
#     83.39,
#     color="black",
#     linestyle="--",
#     linewidth=2,
#     label="Provisional threshold"
# )

# plt.xlabel("EMG Envelope")
# plt.ylabel("Frequency (number of observations)")
# plt.title("Distribution of EMG Envelope Across Experimental Conditions")

# plt.legend()
# plt.grid(alpha=0.25)
# plt.tight_layout()

# plt.show()


# # ZOOMED HISTOGRAM

# plt.figure(figsize=(11, 6))

# for condition in conditions:

#     data = df.loc[
#         df["condition"] == condition,
#         "envelope"
#     ]

#     plt.hist(
#         data,
#         bins=40,
#         range=(0, 400),
#         alpha=0.45,
#         label=condition
#     )

# plt.axvline(
#     83.39,
#     color="black",
#     linestyle="--",
#     linewidth=2,
#     label="Provisional threshold"
# )

# plt.xlabel("EMG Envelope")
# plt.ylabel("Frequency")
# plt.title("EMG Envelope Distribution: 0–400 Units")

# plt.legend()
# plt.grid(alpha=0.25)
# plt.tight_layout()

# plt.show()

# 3RD ONE

# NORMALIZED EMG DISTRIBUTIONS

plt.figure(figsize=(11, 6))

conditions = ["REST", "CONTRACTION", "RECOVERY"]

for condition in conditions:

    data = df.loc[
        df["condition"] == condition,
        "envelope"
    ]

    plt.hist(
        data,
        bins=40,
        density=True,
        alpha=0.45,
        label=condition
    )

plt.axvline(
    83.39,
    color="black",
    linestyle="--",
    linewidth=2,
    label="Provisional threshold"
)

plt.xlabel("EMG Envelope")
plt.ylabel("Probability Density")
plt.title("Normalized EMG Envelope Distributions")

plt.legend()
plt.grid(alpha=0.25)
plt.tight_layout()

plt.show()
