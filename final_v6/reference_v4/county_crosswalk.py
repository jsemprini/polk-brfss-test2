"""
county_crosswalk.py

Free-text county standardisation for the Iowa BRFSS cell-phone county field (CPCOUNTY).

Provenance: the constants and matching rules below are copied verbatim from the pilot's prior
audit_v4/brfss_v4.py (sections 1 and 3) so that this analysis uses the same, already-validated county
rule. The matching algorithm is retained. Geography constants below follow audit v4; the analysis.py geography function controls reporting domains. A regression test in the notebook confirms that this
module reproduces audit_v4's county assignments exactly on the 2011-2025 files.

Why this is needed: the public-use files contain no FIPS county code (no _CTYCODE). CPCOUNTY is a
free-text county name typed by the interviewer or respondent (misspellings, city names, numeric codes,
"refused" tokens). It is therefore standardised to Iowa FIPS codes by the rules below.
"""
from __future__ import annotations

import difflib
import re

import numpy as np
import pandas as pd

IOWA_COUNTIES = {
    1: "Adair", 3: "Adams", 5: "Allamakee", 7: "Appanoose", 9: "Audubon", 11: "Benton", 13: "Black Hawk",
    15: "Boone", 17: "Bremer", 19: "Buchanan", 21: "Buena Vista", 23: "Butler", 25: "Calhoun", 27: "Carroll",
    29: "Cass", 31: "Cedar", 33: "Cerro Gordo", 35: "Cherokee", 37: "Chickasaw", 39: "Clarke", 41: "Clay",
    43: "Clayton", 45: "Clinton", 47: "Crawford", 49: "Dallas", 51: "Davis", 53: "Decatur", 55: "Delaware",
    57: "Des Moines", 59: "Dickinson", 61: "Dubuque", 63: "Emmet", 65: "Fayette", 67: "Floyd", 69: "Franklin",
    71: "Fremont", 73: "Greene", 75: "Grundy", 77: "Guthrie", 79: "Hamilton", 81: "Hancock", 83: "Hardin",
    85: "Harrison", 87: "Henry", 89: "Howard", 91: "Humboldt", 93: "Ida", 95: "Iowa", 97: "Jackson",
    99: "Jasper", 101: "Jefferson", 103: "Johnson", 105: "Jones", 107: "Keokuk", 109: "Kossuth", 111: "Lee",
    113: "Linn", 115: "Louisa", 117: "Lucas", 119: "Lyon", 121: "Madison", 123: "Mahaska", 125: "Marion",
    127: "Marshall", 129: "Mills", 131: "Mitchell", 133: "Monona", 135: "Monroe", 137: "Montgomery",
    139: "Muscatine", 141: "O'Brien", 143: "Osceola", 145: "Page", 147: "Palo Alto", 149: "Plymouth",
    151: "Pocahontas", 153: "Polk", 155: "Pottawattamie", 157: "Poweshiek", 159: "Ringgold", 161: "Sac",
    163: "Scott", 165: "Shelby", 167: "Sioux", 169: "Story", 171: "Tama", 173: "Taylor", 175: "Union",
    177: "Van Buren", 179: "Wapello", 181: "Warren", 183: "Washington", 185: "Wayne", 187: "Webster",
    189: "Winnebago", 191: "Winneshiek", 193: "Woodbury", 195: "Worth", 197: "Wright",
}
assert len(IOWA_COUNTIES) == 99

# Geographic comparison groups (edit here to change definitions; the notebook reads these)
POLK = [153]
NEARBY = [15, 49, 99, 121, 169, 181]               # Boone, Dallas, Jasper, Madison, Story, Warren
NEARBY_WITH_MARION = [15, 49, 99, 121, 125, 169, 181] # sensitivity only
OTHER_METRO = [13, 61, 103, 113, 155, 163, 193]     # Black Hawk, Dubuque, Johnson, Linn, Pottawattamie, Scott, Woodbury
# Narrower lists exactly as written in the original request (used as a sensitivity analysis)
NEARBY_NARROW = [49, 181, 169, 121, 99, 15]         # Dallas, Warren, Story, Madison, Jasper, Boone
OTHER_METRO_NARROW = [113, 103, 163, 13]            # Linn, Johnson, Scott, Black Hawk

GEO_ORDER = ["Polk County", "Nearby counties", "Other metro counties", "Iowa overall"]

def _norm(s: str) -> str:
    s = str(s).lower().replace("&", "and")
    s = re.sub(r"[^a-z0-9]", "", s)
    s = re.sub(r"(county|cnty|cty|co)$", "", s) if len(s) > 5 else s
    return s


COUNTY_KEYS = {_norm(v): k for k, v in IOWA_COUNTIES.items()}

# Tokens meaning refused / don't know / missing
MISSING_TOKENS = {"", "r", "d", "dk", "refused", "refuse", "ref", "dontknow", "donknow", "dontknoe", "notsure",
                  "unknown", "unk", "none", "na", "nan", "idk", "dontk", "dontkno", "dknow", "x", "xx", "n", "no",
                  "iowa_unknown"}

# Common misspellings, abbreviations and Iowa cities -> candidate county FIPS (in priority order).
# Ambiguous tokens list several candidates; the respondent's _REGION decides (see assign_county()).
ALIASES = {
    # abbreviations / phonetic spellings
    "pott": [155], "pot": [155], "potta": [155], "pottcounty": [155], "pottawattamiecounty": [155],
    "lin": [113], "lynn": [113], "lion": [119], "sue": [167], "sack": [161], "mill": [129],
    "bh": [13], "blackhawk": [13], "cg": [33], "obrian": [141], "obrien": [141], "vanburen": [177],
    "buenavista": [21], "paloalto": [147], "cerrogordo": [33], "desmoines": [57, 153],
    "dsm": [153, 57], "clark": [39], "green": [73],
    # cities (county seat or largest city) -> county
    "westdesmoines": [153, 49], "wdm": [153, 49], "ankeny": [153], "urbandale": [153, 49], "johnston": [153, 103],
    "altoona": [153], "clive": [153, 49], "pleasanthill": [153], "grimes": [153, 49], "bondurant": [153],
    "windsorheights": [153], "polkcity": [153], "mitchellville": [153], "runnells": [153],
    "waukee": [49], "adel": [49], "perry": [49], "vanmeter": [49], "dallascenter": [49],
    "indianola": [181], "norwalk": [181], "carlisle": [181, 153],
    "newton": [99], "colfax": [99], "ames": [169], "nevada": [169], "huxley": [169], "story city": [169],
    "storycity": [169], "winterset": [121], "earlham": [121], "knoxville": [125], "pella": [125],
    "cedarrapids": [113], "hiawatha": [113], "marion": [125, 113], "iowacity": [103], "coralville": [103],
    "northliberty": [103], "davenport": [163], "bettendorf": [163], "eldridge": [163], "waterloo": [13],
    "cedarfalls": [13], "siouxcity": [193], "councilbluffs": [155], "burlington": [57], "ottumwa": [179],
    "ottoman": [179], "fortdodge": [187], "ftdodge": [187], "masoncity": [33], "marshalltown": [127],
    "spencer": [41], "stormlake": [21], "lemars": [149], "keokuk": [111, 107], "fortmadison": [111],
    "oskaloosa": [123], "decorah": [191], "creston": [175], "atlantic": [29], "denison": [47],
    "independence": [19], "waverly": [17], "charlescity": [67], "grinnell": [157], "mountpleasant": [87],
    "mtpleasant": [87], "fairfield": [101], "webstercity": [79], "algona": [109], "estherville": [63],
    "orangecity": [167], "sheldon": [141, 167], "redoak": [137], "shenandoah": [145], "clarinda": [145],
    "chariton": [117], "centerville": [7], "osceola": [143, 39], "boone": [15], "jefferson": [101, 73],
    "washington": [183], "clinton": [45], "muscatine": [139], "dubuque": [61], "maquoketa": [97],
    "anamosa": [105], "vinton": [11], "tipton": [31], "toledo": [171], "tama": [171], "harlan": [165],
    "glenwood": [129], "sidney": [71], "missourivalley": [85], "logan": [85], "onawa": [133],
    "rockrapids": [119], "sibley": [143], "spiritlake": [59], "okoboji": [59], "emmetsburg": [147],
    "pocahontas": [151], "rockwell city": [25], "rockwellcity": [25], "sacity": [161], "carroll": [27],
    "jefferson city": [101], "guthriecenter": [77], "audubon": [9], "greenfield": [1], "corning": [3],
    "bedford": [173], "mountayr": [159], "leon": [53], "corydon": [185], "albia": [135], "bloomfield": [51],
    "keosauqua": [177], "wapellocity": [115], "wapello": [179], "sigourney": [107], "montezuma": [157],
    "eldora": [83], "iowafalls": [83], "hampton": [69], "allison": [23], "grundycenter": [75],
    "waukon": [5], "elkader": [43], "westunion": [65], "oelwein": [65], "newhampton": [37], "cresco": [89],
    "osage": [131], "northwood": [195], "forestcity": [189], "garner": [81], "britt": [81], "clarion": [197],
    "eaglegrove": [197], "dakotacity": [91], "humboldt": [91], "ida grove": [93], "idagrove": [93],
    "cherokee": [35], "manchester": [55], "delhi": [55], "marengo": [95], "williamsburg": [95],
    "wellman": [183], "kalona": [183], "columbusjunction": [115], "lamoni": [53], "osceolacity": [39],
    "westliberty": [139], "siouxcenter": [167], "desmoinescity": [153], "cityofdesmoines": [153],
    "muskateen": [139], "buena": [21], "bv": [21], "cerro": [33], "lyn": [113], "craw": [47],
    "kiakuk": [111, 107], "keokuck": [111, 107], "john": [103], "wood": [193],
}
# Tokens that are not county names (Spanish "don't know", numeric DK/refused codes, the state name)
MISSING_TOKENS |= {"nosabe", "nose", "777", "999", "888", "77", "99", "88888", "7777", "9999"}


def build_region_lookup(df: pd.DataFrame) -> pd.DataFrame:
    """Modal _REGION for each county and year, estimated from exact (normalised) county-name matches.
    _REGION supplies a coarse consistency check, not verified county residence."""
    k = df["CPCOUNTY"].map(_norm)
    exact = k.map(COUNTY_KEYS)
    tmp = pd.DataFrame({"year": df["year"], "fips": exact, "region": df["_REGION"]}).dropna()
    mode = (tmp.groupby(["year", "fips"])["region"]
               .agg(lambda s: s.value_counts().idxmax()).rename("modal_region").reset_index())
    mode["fips"] = mode["fips"].astype(int)
    return mode


def _candidates(token: str) -> tuple[list[int], str]:
    """Return candidate county FIPS codes for a normalised token and the matching method."""
    if token in MISSING_TOKENS:
        return [], "missing"
    if token in COUNTY_KEYS:
        out = [COUNTY_KEYS[token]]
        if token in ALIASES:                       # e.g. 'desmoines' is both a county and a city
            out = list(dict.fromkeys(ALIASES[token] + out))
        return out, "exact"
    if token in ALIASES:
        return ALIASES[token], "alias"
    if token.isdigit():
        v = int(token) % 1000
        return ([v], "fips") if v in IOWA_COUNTIES else ([], "unmatched")
    if len(token) >= 3:                           # unambiguous-or-region-resolved prefixes ('pol', 'buch')
        pre = [k for k in COUNTY_KEYS if k.startswith(token)]
        if pre and len(token) <= 5:
            return [COUNTY_KEYS[k] for k in pre], "prefix"
    if len(token) >= 4:
        keys = list(COUNTY_KEYS) + list(ALIASES)
        hits = difflib.get_close_matches(token, keys, n=4, cutoff=0.70)
        out = []
        for h in hits:
            out += [COUNTY_KEYS[h]] if h in COUNTY_KEYS else ALIASES[h]
        if out:
            return list(dict.fromkeys(out)), "fuzzy"
    return [], "unmatched"


def _candidates_conservative(token: str) -> tuple[list[int], str]:
    if token in MISSING_TOKENS:
        return [], "missing"
    if token in COUNTY_KEYS or token in ALIASES:
        out = list(dict.fromkeys(ALIASES.get(token, []) + ([COUNTY_KEYS[token]] if token in COUNTY_KEYS else [])))
        return out, ("exact" if token in COUNTY_KEYS else "alias")
    if token.isdigit():
        v = int(token)
        return ([v % 1000], "fips") if (v % 1000 in IOWA_COUNTIES and (v < 1000 or v // 1000 == 19)) else ([], "unmatched")
    if len(token) >= 4:
        ranked = sorted(((difflib.SequenceMatcher(None, token, k).ratio(), v) for k, v in COUNTY_KEYS.items()), reverse=True)
        if ranked[0][0] >= 0.85 and ranked[0][0] - ranked[1][0] >= 0.10:
            return [ranked[0][1]], "fuzzy"
    return [], "unmatched"


def assign_county(df: pd.DataFrame, rule: str = "permissive") -> pd.DataFrame:
    """Add columns: county_text_norm, county_fips, county_method, region_consistent.

    Rules
      * Normalise text (lower case, letters/digits only, drop trailing 'county').
      * Candidates from exact name, alias/city list, FIPS digits, or fuzzy match (difflib ratio >= 0.70; or a 3-5 letter prefix).
      * Keep the first candidate whose modal _REGION (same survey year) equals the respondent's _REGION.
        If no candidate is region-consistent the record is left unassigned (county_fips = NaN).
      * Refused / don't know / blank -> unassigned.
    Unassigned respondents still count toward 'Iowa overall'.

    rule='conservative' reproduces the audit_v2 rule for comparison: aliases must resolve to exactly one
    region-consistent county (otherwise unassigned); fuzzy matching only against county names with
    similarity >= 0.85 and a >= 0.10 lead over the next name; no prefix matching.
    Both rules are validated against _LLCPM13 (see polk_reference / county_validation).
    """
    df = df.copy()
    lookup = build_region_lookup(df)
    reg = {(r.year, r.fips): r.modal_region for r in lookup.itertuples()}
    tok = df["CPCOUNTY"].map(_norm)
    cache = {t: (_candidates(t) if rule == "permissive" else _candidates_conservative(t)) for t in tok.unique()}
    fips, method, consistent = [], [], []
    for y, t, r in zip(df["year"].to_numpy(), tok.to_numpy(), df["_REGION"].to_numpy()):
        cands, m = cache[t]
        chosen = np.nan
        ok = False
        okc = [c for c in cands if reg.get((y, c)) == r]
        if rule == "permissive" and okc:
            chosen, ok = okc[0], True                    # first region-consistent candidate
        elif rule == "conservative" and len(okc) == 1:
            chosen, ok = okc[0], True                    # must be unique
        elif rule == "conservative" and len(okc) > 1:
            m = m + "_ambiguous"
        if cands and not ok and not m.endswith("_ambiguous"):
            m = m + "_region_mismatch"
        fips.append(chosen); method.append(m); consistent.append(ok)
    df["county_text_norm"] = tok
    df["county_fips"] = pd.array(fips, dtype="Int64")
    df["county_method"] = method
    df["region_consistent"] = consistent
    df["county_name"] = df["county_fips"].map(IOWA_COUNTIES)
    return df


