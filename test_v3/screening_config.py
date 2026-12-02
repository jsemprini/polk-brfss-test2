"""
screening_config.py

Study constants for the Polk County / Iowa BRFSS cancer-screening analysis (2011-2025).
Edit here to change definitions; the helper modules and the notebook read these values.
"""
from __future__ import annotations

# ---------------------------------------------------------------------------------------------
# Survey years
# ---------------------------------------------------------------------------------------------
ALL_YEARS = list(range(2011, 2026))

# Years in which the Iowa public-use files contain any cancer-screening module responses.
# Verified from the data (not from the codebook): every screening variable is completely blank
# in the odd-numbered years and in 2011 and 2025. Analysis waves are therefore the even years 2012-2024.
SCREENING_WAVES = [2012, 2014, 2016, 2018, 2020, 2022, 2024]
PSA_WAVES = [2012, 2014, 2016, 2018, 2020]           # PSA items are blank in 2022 and 2024
CRC_OLD_WAVES = [2012, 2014, 2016, 2018]              # HADSIGM3 / LASTSIG3 / BLDSTOOL / LSTBLDS3 items
CRC_MID_WAVES = [2020]                                # COLNSCPY / COLNTEST / SIGMTEST / LSTBLDS4 items
CRC_NEW_WAVES = [2022, 2024]                          # COLNSIGM / COLNTES1 / SIGMTES1 / _RFBLDS5-6 items
CERV_OLD_WAVES = [2012, 2014, 2016, 2018, 2020]       # HADPAP2 / LASTPAP2 items
CERV_NEW_WAVES = [2022, 2024]                         # CERVSCRN / CRVCLCNC items

# ---------------------------------------------------------------------------------------------
# Primary age windows (held constant across waves so that trends compare like with like)
# ---------------------------------------------------------------------------------------------
AGE_BREAST = (50, 74)      # women; mammogram within 2 years (USPSTF 2016 window)
AGE_CERVICAL = (21, 65)    # women without hysterectomy; Pap within 3 years (USPSTF 2012/2018)
AGE_PSA = (50, 74)         # men; PSA within 2 years (ACS-style window for trend comparison)
AGE_CRC = (50, 75)         # both sexes; up-to-date colorectal screening (USPSTF 2016 window)

# Guideline-aligned windows in force when each wave was fielded (sensitivity analysis).
# Breast: USPSTF 2024 extended to 40-74 (biennial). Colorectal: USPSTF 2021 extended to 45-75.
# PSA: USPSTF 2018 recommends shared decision-making for ages 55-69 (2012 recommended against
#      routine screening for all men, so 2012-2016 use the same 50-74 descriptive window).
GUIDELINE_WINDOWS = {
    "breast": {y: ((40, 74) if y >= 2024 else (50, 74)) for y in SCREENING_WAVES},
    "cervical": {y: (21, 65) for y in SCREENING_WAVES},
    "psa": {y: ((55, 69) if y >= 2018 else (50, 74)) for y in PSA_WAVES},
    "crc": {y: ((45, 75) if y >= 2022 else (50, 75)) for y in SCREENING_WAVES},
}

# ---------------------------------------------------------------------------------------------
# Missing / don't-know / refused codes used across BRFSS items
# ---------------------------------------------------------------------------------------------
DK_REF = {7, 9, 77, 99}

# ---------------------------------------------------------------------------------------------
# Geographic groups follow the original request: nearby = Boone, Dallas, Jasper, Madison, Story, Warren.
# The pilot's audit_v4 list also included Marion (FIPS 125); that wider nearby group is kept as a
# sensitivity analysis (NEARBY_WIDE_FIPS) rather than the primary definition.
# ---------------------------------------------------------------------------------------------
POLK_FIPS = 153
NEARBY_FIPS = [15, 49, 99, 121, 169, 181]          # Boone, Dallas, Jasper, Madison, Story, Warren (request)
NEARBY_WIDE_FIPS = [15, 49, 99, 121, 125, 169, 181]  # adds Marion (audit_v4 list), sensitivity only
OTHER_METRO_FIPS = [13, 61, 103, 113, 155, 163, 193]  # Black Hawk, Dubuque, Johnson, Linn, Pottawattamie, Scott, Woodbury
NEARBY_NARROW_FIPS = NEARBY_FIPS                   # same six counties; narrow sensitivity narrows other metros only
OTHER_METRO_NARROW_FIPS = [13, 103, 113, 163]      # Black Hawk, Johnson, Linn, Scott

GEO_ORDER = ["Polk County", "Nearby counties", "Other metro counties", "Iowa overall"]

# ---------------------------------------------------------------------------------------------
# Reporting rules for small domains
# ---------------------------------------------------------------------------------------------
MIN_N_REPORT = 30        # below this unweighted n, estimates are suppressed
MIN_N_STABLE = 50        # below this, estimates are flagged as unstable
MAX_RSE_STABLE = 0.30    # relative standard error above this is flagged as unstable

# ---------------------------------------------------------------------------------------------
# Known data-coverage facts (verified against the CSV files; printed again by the notebook)
# ---------------------------------------------------------------------------------------------
DATA_FILE_TEMPLATE = "iadata{yy:02d}_main.csv"
CSV_ENCODING = "latin-1"    # some files contain non-UTF-8 bytes (e.g., 2019)
