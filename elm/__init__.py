"""
ELM: Extensible Longevity Model — open-source ITP-calibrated core.

A mechanistic model of mouse longevity calibrated to NIA ITP intervention
data. Explains sex-specific effects through four mechanisms: AMPK saturation,
CYP3A pharmacokinetics, testosterone dependence, and COX-2 interference.

Basic usage:
    from elm import simulate, run_itp_compound

    # Simulate an ITP compound
    result, extension = run_itp_compound('rapamycin', sex='M')
    print(f"Lifespan extension: {extension:.1f}%")

    # Custom intervention
    result = simulate(interventions={'ampk': 0.5, 'mtorc1_drug_inhibition': 0.3})
"""

__version__ = "1.0.0"
__author__ = "Silmon James Biggs"

# Core simulation
from .model import (
    simulate,
    run_control,
    run_itp_compound,
    run_combination,
    run_combination_extension,
    calculate_lifespan_extension,
    SimulationResult,
)

# Compound database
from .compounds import (
    COMPOUNDS,
    ITP_VALIDATION,
    ITPCompound,
    get_compound,
    get_itp_targets,
    get_itp_start_time,
    get_sex_ratio,
    list_compounds,
)

# Sex mechanisms
from .sex_mechanisms import (
    MechanismType,
    SEX_MECHANISMS,
    SexMechanism,
    apply_sex_modifier,
    get_sex_effect,
    get_mechanism_info,
)

# Pathway parameters
from .pathways import (
    ALL_PATHWAY_PARAMS,
    NAD_PARAMS,
    AMPK_PARAMS,
    MTORC1_PARAMS,
    SIRTUIN_PARAMS,
    AUTOPHAGY_PARAMS,
    DNA_REPAIR_PARAMS,
    METHYLATION_PARAMS,
    HETEROPLASMY_PARAMS,
    UPRMT_PARAMS,
    SENESCENCE_PARAMS,
    SASP_PARAMS,
    BIOAGE_PARAMS,
    TSC2_PARAMS,
)

# Dose-response
from .dose_response import (
    DOSE_RESPONSE_PARAMS,
    hill_dose_response,
    effective_dose,
    get_dose_response_info,
)

# Plotting (publication figures only)
from .plotting import (
    plot_bioage_trajectory,
    plot_intermediates,
    plot_survival,
    plot_itp_calibration,
    plot_itp_scatter,
    plot_sex_comparison,
    save_all_paper_figures,
)

__all__ = [
    # Core
    'simulate',
    'run_control',
    'run_itp_compound',
    'run_combination',
    'run_combination_extension',
    'calculate_lifespan_extension',
    'SimulationResult',
    # Compounds
    'COMPOUNDS',
    'ITP_VALIDATION',
    'ITPCompound',
    'get_compound',
    'get_itp_targets',
    'get_itp_start_time',
    'get_sex_ratio',
    'list_compounds',
    # Sex mechanisms
    'MechanismType',
    'SEX_MECHANISMS',
    'SexMechanism',
    'apply_sex_modifier',
    'get_sex_effect',
    'get_mechanism_info',
    # Parameters
    'ALL_PATHWAY_PARAMS',
    'NAD_PARAMS',
    'AMPK_PARAMS',
    'MTORC1_PARAMS',
    'SIRTUIN_PARAMS',
    'AUTOPHAGY_PARAMS',
    'DNA_REPAIR_PARAMS',
    'METHYLATION_PARAMS',
    'HETEROPLASMY_PARAMS',
    'UPRMT_PARAMS',
    'SENESCENCE_PARAMS',
    'SASP_PARAMS',
    'BIOAGE_PARAMS',
    'TSC2_PARAMS',
    # Dose-response
    'DOSE_RESPONSE_PARAMS',
    'hill_dose_response',
    'effective_dose',
    'get_dose_response_info',
    # Plotting
    'plot_bioage_trajectory',
    'plot_intermediates',
    'plot_survival',
    'plot_itp_calibration',
    'plot_itp_scatter',
    'plot_sex_comparison',
    'save_all_paper_figures',
]
