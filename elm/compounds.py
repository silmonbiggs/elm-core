"""
ELM Compound Database (ITP-only public release)

This module contains the 6 NIA Interventions Testing Program (ITP) compounds
that ELM is calibrated against, with sex-specific validation targets and
pathway mappings.

Compound Categories:
- ITP-validated: Tested in NIA Interventions Testing Program with published results

Data Sources:
- ITP publications (PMIDs included)
"""

from typing import Dict, List, Optional, Any
from dataclasses import dataclass


# =============================================================================
# COMPOUND -> PATHWAY MAPPINGS
# =============================================================================

# Maps compound names to their pathway injection values.
# Values represent pathway activation strength (0-1 scale).
# All six are calibrated to match observed ITP lifespan extension.

COMPOUNDS: Dict[str, Dict[str, float]] = {
    'rapamycin': {
        'mtorc1_drug_inhibition': 0.4190,
        'ampk': 0.2792,
    },
    'acarbose': {
        'ampk': 0.1690,
        'gut_microbiome': 0.1690,
    },
    'canagliflozin': {
        'ampk': 0.0716,
        'antioxidant': 0.5254,
    },
    '17_alpha_estradiol': {
        'ampk': 0.1764,
        'antioxidant': 0.1764,
    },
    'aspirin': {
        'antioxidant': 0.0985,
        'ampk': 0.0591,
        'antiinflam': 0.0394,
    },
    'glycine': {
        'antioxidant': 0.2842,
        'ampk': 0.0316,
    },
}

# Alias for backward compatibility
COMPOUND_TO_INJECTIONS = COMPOUNDS


# =============================================================================
# ITP VALIDATION DATA
# =============================================================================

@dataclass
class ITPCompound:
    """ITP compound validation data."""
    name: str
    target_male: float          # Expected male lifespan extension (%)
    target_female: float        # Expected female lifespan extension (%)
    pmid: int                   # PubMed ID
    dose: str                   # Dose used in study
    start_age_months: int       # Age when treatment started
    notes: str = ""


# ITP validation targets with sex-specific data
ITP_VALIDATION: Dict[str, ITPCompound] = {
    'rapamycin': ITPCompound(
        name='Rapamycin',
        target_male=23.0,
        target_female=26.0,
        pmid=24341993,
        dose='42 ppm',
        start_age_months=9,
        notes='Higher blood levels in females. mTORC1 inhibitor.',
    ),
    'acarbose': ITPCompound(
        name='Acarbose',
        target_male=22.0,
        target_female=5.0,
        pmid=24245565,
        dose='1000 ppm',
        start_age_months=4,
        notes='Strong male bias (4.4x). Alpha-glucosidase inhibitor -> gut -> AMPK.',
    ),
    'canagliflozin': ITPCompound(
        name='Canagliflozin',
        target_male=14.0,
        target_female=9.0,
        pmid=32990681,
        dose='180 ppm',
        start_age_months=7,
        notes='SGLT2 inhibitor. Dual-action: 88% antioxidant/FGF21 + 12% AMPK (sweep-calibrated).',
    ),
    '17_alpha_estradiol': ITPCompound(
        name='17-alpha-Estradiol',
        target_male=19.0,
        target_female=0.0,
        pmid=27312235,
        dose='14.4 ppm',
        start_age_months=4,
        notes='Male-only at 14.4 ppm (Strong 2016). Testosterone-dependent mechanism (Garratt 2018).',
    ),
    'aspirin': ITPCompound(
        name='Aspirin',
        target_male=8.0,
        target_female=0.0,
        pmid=18631321,
        dose='20 ppm',
        start_age_months=4,
        notes='Male-only at low dose. Higher doses ineffective.',
    ),
    'glycine': ITPCompound(
        name='Glycine',
        target_male=6.0,
        target_female=4.0,
        pmid=30916479,
        dose='8% of diet',
        start_age_months=9,
        notes='Both sexes benefit. Reduced pulmonary adenocarcinoma.',
    ),
}


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def get_compound(name: str) -> Optional[Dict[str, float]]:
    """
    Get pathway injections for an ITP compound.

    Handles case-insensitive lookup and common name variations.

    Args:
        name: Compound name (e.g., 'rapamycin', 'Rapamycin', '17-alpha-estradiol')

    Returns:
        Dict of pathway -> injection value, or None if not found.
    """
    key = name.lower().replace('-', '_').replace(' ', '_')

    if key in COMPOUNDS:
        return COMPOUNDS[key].copy()

    variations = [
        key,
        key.replace('alpha', 'a'),
        key.replace('_', ''),
    ]

    for var in variations:
        if var in COMPOUNDS:
            return COMPOUNDS[var].copy()

    for k in COMPOUNDS:
        if k.lower() == key:
            return COMPOUNDS[k].copy()

    return None


def get_itp_targets(compound: str) -> Optional[Dict[str, float]]:
    """
    Get ITP validation targets for a compound.

    Args:
        compound: Compound name

    Returns:
        Dict with 'M' and 'F' target percentages, or None if not ITP compound.
    """
    key = compound.lower().replace('-', '_').replace(' ', '_')

    if key in ITP_VALIDATION:
        data = ITP_VALIDATION[key]
        return {
            'M': data.target_male,
            'F': data.target_female,
            'pmid': data.pmid,
        }

    return None


def list_compounds(category: Optional[str] = None) -> List[str]:
    """
    List available ITP compounds.

    Args:
        category: Optional filter ('itp' or None) — both return all 6.

    Returns:
        List of compound names.
    """
    return list(COMPOUNDS.keys())


def get_itp_start_time(compound: str, lifespan_months: float = 30.0) -> float:
    """
    Get normalized ITP treatment start time for a compound.

    Looks up start_age_months from ITP_VALIDATION and normalizes by
    the reference mouse lifespan (default 30 months).

    Args:
        compound: Compound name (case-insensitive, handles dashes/spaces)
        lifespan_months: Reference mouse lifespan for normalization

    Returns:
        Normalized start time (e.g., 0.30 for rapamycin at 9 months).
        Returns 0.30 for non-ITP compounds (legacy default).
    """
    key = compound.lower().replace('-', '_').replace(' ', '_')

    if key in ITP_VALIDATION:
        return ITP_VALIDATION[key].start_age_months / lifespan_months

    return 9.0 / 30.0  # Default: 9 months (standard ITP protocol age)


def get_sex_ratio(compound: str) -> Optional[float]:
    """
    Get male/female effect ratio for an ITP compound.

    Returns:
        M/F ratio, inf if F=0 and M>0, or None if not ITP compound.
    """
    targets = get_itp_targets(compound)
    if targets is None:
        return None

    m, f = targets['M'], targets['F']

    if f == 0:
        return float('inf') if m > 0 else 1.0
    return m / f
