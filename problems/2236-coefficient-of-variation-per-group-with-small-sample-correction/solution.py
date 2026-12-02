import numpy as np

def grouped_cv(values, groups):
    """Return {group: bias-corrected coefficient of variation or None}."""
    val_dict={}
    for val, grp in zip(values, groups):
        if grp in val_dict:
            val_dict[grp].append(val)
        else:
            val_dict[grp] = [val]
    for grp, val in val_dict.items():
        if len(val)<2 or np.mean(val)==0:
            val_dict[grp] = None
        else:
            val_dict[grp] = ((1+(1/(4*len(val)))))*(np.std(val, ddof=1)/(np.abs(np.mean(val))))
    return val_dict

    
