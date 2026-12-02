"""Road-user-adjusted site screening, matched hotspot factor profiles and SHAP site explanations."""

from typing import NamedTuple

import numpy as np
import pandas as pd

ROAD_USER_UNIT_COLUMNS = {
    'Pedestrians': 'Count_Unit_Pedestrian',
    'Bicycles': 'Count_Unit_Bicycle',
    'Motorcycles or mopeds': 'Count_Unit_Motorcycle_Moped',
    'Trucks': 'Count_Unit_Truck',
    'Buses': 'Count_Unit_Bus',
    'Cars': 'Count_Unit_Car',
    'Other units': 'Count_Unit_Other',
}


def road_user_mix(frame):
    """Assign each crash one road-user stratum, prioritising vulnerable users."""
    unit_columns = list(ROAD_USER_UNIT_COLUMNS.values())
    missing = sorted(set(unit_columns) - set(frame.columns))
    if missing:
        raise KeyError(f'Missing road-user unit fields: {missing}')

    units = frame[unit_columns]
    involved = units.fillna(0).gt(0)
    mix = pd.Series('No classifiable unit type', index=frame.index, dtype='string')
    mix.loc[involved[['Count_Unit_Car', 'Count_Unit_Other']].any(axis=1)] = 'Car or other unit'
    mix.loc[involved[['Count_Unit_Truck', 'Count_Unit_Bus']].any(axis=1)] = 'Truck or bus'
    mix.loc[involved['Count_Unit_Motorcycle_Moped']] = 'Motorcycle or moped'
    mix.loc[involved[['Count_Unit_Pedestrian', 'Count_Unit_Bicycle']].any(axis=1)] = 'Pedestrian or cyclist'
    mix.loc[units.isna().all(axis=1)] = 'Unit type not recorded'
    return mix


def add_road_user_expectations(
    frame,
    context_columns,
    outcome_column='Serious',
    minimum_reference_crashes=30,
):
    """Add setting-only and road-user-adjusted expected probabilities to each crash."""
    required = set(context_columns) | {outcome_column, *ROAD_USER_UNIT_COLUMNS.values()}
    missing = sorted(required - set(frame.columns))
    if missing:
        raise KeyError(f'Missing screening fields: {missing}')

    result = frame.copy()
    result['Road-user mix'] = road_user_mix(result)
    result['Expected (road setting)'] = result.groupby(
        context_columns, dropna=False
    )[outcome_column].transform('mean')
    adjusted_columns = [*context_columns, 'Road-user mix']
    road_user_groups = result.groupby(adjusted_columns, dropna=False)[outcome_column]
    road_user_rate = road_user_groups.transform('mean')
    result['Road-user reference crashes'] = road_user_groups.transform('size')
    result['Road-user adjustment applied'] = result['Road-user reference crashes'].ge(
        minimum_reference_crashes
    )
    result['Expected (road-user adjusted)'] = result['Expected (road setting)']
    use_road_user_rate = result['Road-user adjustment applied'] & road_user_rate.notna()
    result.loc[use_road_user_rate, 'Expected (road-user adjusted)'] = road_user_rate.loc[use_road_user_rate]
    result['Variance (road setting)'] = (
        result['Expected (road setting)'] * (1 - result['Expected (road setting)'])
    )
    result['Variance (road-user adjusted)'] = (
        result['Expected (road-user adjusted)'] * (1 - result['Expected (road-user adjusted)'])
    )
    if result[['Expected (road setting)', 'Expected (road-user adjusted)']].isna().any().any():
        raise ValueError('Could not calculate an expected serious probability for every crash.')
    return result


def _wilson_interval(successes, totals):
    successes = np.asarray(successes, dtype=float)
    totals = np.asarray(totals, dtype=float)
    z = 1.959963984540054
    proportion = successes / totals
    denominator = 1 + z**2 / totals
    centre = (proportion + z**2 / (2 * totals)) / denominator
    half_width = z * np.sqrt(
        proportion * (1 - proportion) / totals + z**2 / (4 * totals**2)
    ) / denominator
    return 100 * (centre - half_width), 100 * (centre + half_width)


def _profile_rows(observed, known, expected, factor, hotspot_ids):
    rows = observed.to_frame().join(known.rename('Site crashes with known factor'), on='Site')
    rows = rows.join(expected.rename('Expected crashes'), on=['Site', 'Level'])
    rows = rows.loc[rows.index.get_level_values('Site').isin(hotspot_ids)].copy()
    rows['Expected crashes'] = rows['Expected crashes'].fillna(0)
    rows['Factor'] = factor
    rows['Share (%)'] = 100 * rows['Crashes'] / rows['Site crashes with known factor']
    rows['Matched expected share (%)'] = (
        100 * rows['Expected crashes'] / rows['Site crashes with known factor']
    )
    rows['Difference (percentage points)'] = (
        rows['Share (%)'] - rows['Matched expected share (%)']
    )
    lower, upper = _wilson_interval(rows['Crashes'], rows['Site crashes with known factor'])
    rows['95% lower (%)'] = lower
    rows['95% upper (%)'] = upper
    return rows.reset_index()


def build_hotspot_factor_profile(
    frame,
    context_columns,
    binary_fields,
    categorical_fields,
    hotspot_ids,
    site_column='Site',
    top_categories=5,
):
    """Compare hotspot factor prevalence with a year- and setting-matched reference.

    Binary fields are reported as "Involved" rates. Categorical fields retain up to
    ``top_categories`` observed levels per site, ranked by site crash count.
    """
    required = set(context_columns) | {site_column} | set(binary_fields.values()) | set(categorical_fields.values())
    missing = sorted(required - set(frame.columns))
    if missing:
        raise KeyError(f'Missing hotspot profile fields: {missing}')

    hotspot_ids = set(hotspot_ids)
    profiles = []
    for label, column in binary_fields.items():
        values = frame[column]
        valid = values.notna()
        if pd.api.types.is_numeric_dtype(values):
            involved = values.fillna(0).gt(0)
        else:
            involved = values.astype('string').str.casefold().isin({'yes', 'true', '1'})

        known_frame = frame.loc[valid, [site_column, *context_columns]].copy()
        known_frame['_involved'] = involved.loc[valid].astype(int)
        known_frame['_reference'] = known_frame.groupby(
            context_columns, dropna=False
        )['_involved'].transform('mean')

        grouped = known_frame.groupby(site_column, dropna=False).agg(
            **{
                'Site crashes with known factor': ('_involved', 'size'),
                'Crashes': ('_involved', 'sum'),
                'Expected crashes': ('_reference', 'sum'),
            }
        )
        grouped = grouped.loc[grouped.index.isin(hotspot_ids)]
        if grouped.empty:
            continue
        grouped['Level'] = 'Involved'
        grouped['Factor'] = label
        grouped['Share (%)'] = 100 * grouped['Crashes'] / grouped['Site crashes with known factor']
        grouped['Matched expected share (%)'] = (
            100 * grouped['Expected crashes'] / grouped['Site crashes with known factor']
        )
        grouped['Difference (percentage points)'] = (
            grouped['Share (%)'] - grouped['Matched expected share (%)']
        )
        lower, upper = _wilson_interval(grouped['Crashes'], grouped['Site crashes with known factor'])
        grouped['95% lower (%)'] = lower
        grouped['95% upper (%)'] = upper
        profiles.append(grouped.reset_index())

    for label, column in categorical_fields.items():
        valid_frame = frame.loc[frame[column].notna(), [site_column, *context_columns, column]].copy()
        valid_frame['Level'] = valid_frame[column].astype('string')
        site_context = valid_frame.groupby(
            [site_column, *context_columns], dropna=False, observed=True
        ).size().rename('Site crashes in context').reset_index()
        context_levels = valid_frame.groupby(
            [*context_columns, 'Level'], dropna=False, observed=True
        ).size().rename('Reference level crashes').reset_index()
        context_totals = valid_frame.groupby(
            context_columns, dropna=False, observed=True
        ).size().rename('Reference crashes').reset_index()
        reference = context_levels.merge(context_totals, on=context_columns, validate='many_to_one')
        reference['Reference share'] = reference['Reference level crashes'] / reference['Reference crashes']
        expected = site_context.merge(
            reference[[*context_columns, 'Level', 'Reference share']],
            on=context_columns,
            how='inner',
            validate='many_to_many',
        )
        expected['Expected crashes'] = expected['Site crashes in context'] * expected['Reference share']
        expected = expected.groupby([site_column, 'Level'], observed=True)['Expected crashes'].sum()

        observed = valid_frame.groupby(
            [site_column, 'Level'], dropna=False, observed=True
        ).size().rename('Crashes')
        known = valid_frame.groupby(site_column, dropna=False, observed=True).size()
        observed_frame = observed.rename('Crashes').reset_index()
        observed_frame = observed_frame.sort_values(
            [site_column, 'Crashes', 'Level'], ascending=[True, False, True]
        ).groupby(site_column, sort=False, observed=True).head(top_categories)
        observed = observed_frame.set_index([site_column, 'Level'])['Crashes']
        profile = _profile_rows(observed, known, expected, label, hotspot_ids)
        if not profile.empty:
            profiles.append(profile)

    columns = [
        'Site', 'Factor', 'Level', 'Site crashes with known factor', 'Crashes', 'Share (%)',
        '95% lower (%)', '95% upper (%)', 'Expected crashes', 'Matched expected share (%)',
        'Difference (percentage points)',
    ]
    if not profiles:
        return pd.DataFrame(columns=columns)
    result = pd.concat(profiles, ignore_index=True)
    return result[columns].sort_values(
        ['Site', 'Factor', 'Crashes', 'Level'], ascending=[True, True, False, True]
    ).reset_index(drop=True)


class EncodedFields(NamedTuple):
    """Design matrix plus what is needed to read it back field by field."""

    design: pd.DataFrame
    levels: pd.DataFrame
    reference_levels: dict
    term_fields: dict


def encode_fields(fields, flags=None, minimum_crashes=100):
    """One-hot encode named categorical fields for an unpenalised logistic regression.

    Missing values become ``Unknown``. Levels with fewer than ``minimum_crashes`` crashes are
    pooled; a pool that is itself smaller than the minimum joins the reference level. Each
    field's most common level is the reference. ``flags`` holds True/False columns that enter
    the design as they are, one field each.

    Returns the design, the pooled level of every crash per field (booleans for flags), the
    reference levels, and a term → field mapping for summing one-hot terms back into fields.
    """
    index = next(iter(fields.values())).index if fields else flags.index
    pooled_label = f'Other (fewer than {minimum_crashes})'
    design_parts, level_columns, reference_levels, term_fields = [], {}, {}, {}
    if flags is not None:
        flags = flags.reindex(index).fillna(False).astype(bool)
        design_parts.append(flags.astype(float))
        for column in flags:
            level_columns[column] = flags[column]
            term_fields[column] = column
    for name, values in fields.items():
        values = values.reindex(index).fillna('Unknown').astype(str)
        counts = values.value_counts()
        values = values.where(values.map(counts).ge(minimum_crashes), pooled_label)
        reference = values.value_counts().idxmax()
        pooled = values.eq(pooled_label)
        if 0 < pooled.sum() < minimum_crashes:
            values = values.mask(pooled, reference)
        reference_levels[name] = reference
        level_columns[name] = values
        dummies = pd.get_dummies(values, prefix=name, prefix_sep=': ', dtype=float)
        dummies = dummies.drop(columns=f'{name}: {reference}')
        design_parts.append(dummies)
        term_fields.update({term: name for term in dummies})
    design = pd.concat(design_parts, axis=1)
    design = design.loc[:, design.sum().gt(0)]
    term_fields = {term: field for term, field in term_fields.items() if term in design}
    return EncodedFields(design, pd.DataFrame(level_columns, index=index), reference_levels, term_fields)


def linear_shap(design, coefficients, intercept, term_fields=None):
    """Exact SHAP values of a logistic regression on the log-odds scale.

    With features treated as independent, a linear model's SHAP value for term j on crash i is
    ``coef_j * (x_ij - mean_j)``, measured against the average crash in ``design``. Each row then
    adds up to that crash's log-odds minus the returned base value. ``term_fields`` sums one-hot
    terms into one value per field, so a field is explained as a whole rather than per level.
    """
    values = design.to_numpy(dtype=float)
    coefficients = np.asarray(coefficients, dtype=float).ravel()
    if values.shape[1] != coefficients.size:
        raise ValueError(f'{coefficients.size} coefficients for {values.shape[1]} design columns.')
    means = values.mean(axis=0)
    contributions = pd.DataFrame((values - means) * coefficients, index=design.index, columns=design.columns)
    base_log_odds = float(np.asarray(intercept, dtype=float).ravel()[0] + means @ coefficients)
    if term_fields is None:
        return contributions, base_log_odds
    missing = sorted(set(design.columns) - set(term_fields))
    if missing:
        raise KeyError(f'Design terms without a field: {missing}')
    field_order = list(dict.fromkeys(term_fields[term] for term in design.columns))
    by_field = pd.DataFrame({
        field: contributions[[term for term in design.columns if term_fields[term] == field]].sum(axis=1)
        for field in field_order
    }, index=design.index)
    return by_field, base_log_odds


def _driving_levels(field_shap, levels, sites):
    """The level behind each site's mean contribution for every field.

    For each site and field, sum the SHAP values by level and keep the level that pushes hardest
    in the same direction as the site's total (most crashes on ties, e.g. a zero total). True/False
    fields read as Involved / Not involved.
    """
    rows = []
    for field in field_shap:
        values = levels[field]
        if pd.api.types.is_bool_dtype(values):
            values = values.map({True: 'Involved', False: 'Not involved'})
        frame = pd.DataFrame({'Site': sites, 'Level': values.astype(str), 'Contribution': field_shap[field]})
        by_level = frame.groupby(['Site', 'Level']).agg(
            Contribution=('Contribution', 'sum'), Crashes=('Contribution', 'size')
        ).reset_index()
        direction = np.sign(by_level.groupby('Site')['Contribution'].transform('sum'))
        by_level['Aligned'] = by_level['Contribution'] * direction
        chosen = by_level.sort_values(['Site', 'Aligned', 'Crashes', 'Level'],
                                      ascending=[True, False, False, True]).drop_duplicates('Site')
        rows.append(chosen[['Site', 'Level', 'Crashes']].assign(Field=field))
    return pd.concat(rows, ignore_index=True).rename(
        columns={'Level': 'Level driving contribution', 'Crashes': 'Crashes at level'}
    )


def site_shap_profile(field_shap, levels, sites, site_ids, field_groups):
    """Average each field's SHAP value over the crashes at each listed site.

    ``field_shap`` is crash × field log-odds contributions from :func:`linear_shap`, ``levels``
    the crash × field levels from :func:`encode_fields`, ``sites`` the site of each crash, and
    ``field_groups`` maps each field to a reporting group (for example a road-design lever or
    context). The odds multiplier is ``exp(mean contribution)``: how much that field moves the
    odds of a serious outcome for the site's typical crash, against the average screened crash.
    The level driving contribution is the level whose crashes push hardest in that direction,
    which need not be the site's most common level.
    """
    missing = sorted(set(field_shap.columns) - set(field_groups))
    if missing:
        raise KeyError(f'Fields without a group: {missing}')
    site_ids = pd.Index(site_ids).unique()
    in_scope = sites.reindex(field_shap.index).isin(site_ids)
    scoped = field_shap.loc[in_scope]
    scoped_sites = sites.reindex(scoped.index)
    means = scoped.groupby(scoped_sites).mean()
    totals = scoped.groupby(scoped_sites).size().rename('Site crashes')
    profile = means.rename_axis('Site').reset_index().melt(
        id_vars='Site', var_name='Field', value_name='Mean contribution (log-odds)'
    )
    profile = profile.merge(totals.rename_axis('Site').reset_index(), on='Site', validate='many_to_one')
    profile = profile.merge(_driving_levels(scoped, levels.reindex(scoped.index), scoped_sites),
                            on=['Site', 'Field'], how='left', validate='one_to_one')
    profile['Share at level (%)'] = 100 * profile['Crashes at level'] / profile['Site crashes']
    profile['Group'] = profile['Field'].map(field_groups)
    profile['Odds multiplier'] = np.exp(profile['Mean contribution (log-odds)'])
    profile['Rank in site'] = profile.groupby('Site')['Mean contribution (log-odds)'].rank(
        method='first', ascending=False
    ).astype(int)
    columns = ['Site', 'Rank in site', 'Field', 'Group', 'Level driving contribution', 'Crashes at level', 'Site crashes',
               'Share at level (%)', 'Mean contribution (log-odds)', 'Odds multiplier']
    return profile[columns].sort_values(['Site', 'Rank in site']).reset_index(drop=True)


def site_shap_summary(profile, predicted, observed, sites, context_groups=()):
    """One row per profiled site: how much of its serious share the model explains, and its main lever.

    ``Explained shift`` is the model-expected serious share minus the statewide share; the
    ``Unexplained`` remainder is the observed share minus the model-expected share, i.e. what
    the recorded fields do not account for and a site visit would need to explain. The leading
    lever is the field with the largest positive mean contribution outside ``context_groups``.
    """
    predicted = pd.Series(np.asarray(predicted, dtype=float), index=sites.index)
    observed = pd.Series(np.asarray(observed, dtype=float), index=sites.index)
    statewide = 100 * predicted.mean()
    site_ids = profile['Site'].unique()
    in_scope = sites.isin(site_ids)
    grouped = pd.DataFrame({'Predicted': predicted, 'Observed': observed, 'Site': sites}).loc[in_scope].groupby('Site')
    summary = pd.DataFrame({
        'Site crashes': grouped.size(),
        'Observed serious share (%)': 100 * grouped['Observed'].mean(),
        'Model-expected serious share (%)': 100 * grouped['Predicted'].mean(),
    })
    summary['Statewide serious share (%)'] = statewide
    summary['Explained shift (pp)'] = summary['Model-expected serious share (%)'] - statewide
    summary['Unexplained (pp)'] = summary['Observed serious share (%)'] - summary['Model-expected serious share (%)']
    group_totals = profile.pivot_table(index='Site', columns='Group', values='Mean contribution (log-odds)',
                                       aggfunc='sum')
    summary = summary.join(group_totals.add_suffix(' (log-odds)'))
    levers = profile.loc[~profile['Group'].isin(context_groups)
                         & profile['Mean contribution (log-odds)'].gt(0)]
    leading = levers.sort_values(['Site', 'Mean contribution (log-odds)'], ascending=[True, False]).drop_duplicates('Site')
    leading = leading.set_index('Site')
    summary['Leading lever'] = leading['Field']
    summary['Leading lever level'] = leading['Level driving contribution']
    summary['Leading lever odds multiplier'] = leading['Odds multiplier']
    return summary.rename_axis('Site').reset_index()
