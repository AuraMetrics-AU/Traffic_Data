import unittest

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

from traffic_hotspot_profiles import (
    ROAD_USER_UNIT_COLUMNS,
    add_road_user_expectations,
    build_hotspot_factor_profile,
    encode_fields,
    linear_shap,
    road_user_mix,
    site_shap_profile,
    site_shap_summary,
)


CONTEXT = ['Crash_Year', 'Site type', 'Crash_Speed_Limit', 'Loc_ABS_Remoteness']


def sample_crashes():
    return pd.DataFrame({
        'Site': ['A', 'A', 'B', 'B'],
        'Crash_Year': [2024] * 4,
        'Site type': ['Link'] * 4,
        'Crash_Speed_Limit': ['60 km/h'] * 4,
        'Loc_ABS_Remoteness': ['Major cities'] * 4,
        'Serious': [1, 1, 0, 1],
        'Count_Unit_Pedestrian': [0, 0, 0, 0],
        'Count_Unit_Bicycle': [0, 0, 0, 0],
        'Count_Unit_Motorcycle_Moped': [1, 1, 0, 0],
        'Count_Unit_Truck': [0, 0, 0, 0],
        'Count_Unit_Bus': [0, 0, 0, 0],
        'Count_Unit_Car': [1, 1, 1, 1],
        'Count_Unit_Other': [0, 0, 0, 0],
        'Speeding': ['Yes', 'Yes', 'No', 'Yes'],
        'Crash_Nature': ['Head-on', 'Head-on', 'Rear-end', 'Head-on'],
    })


class RoadUserMixTests(unittest.TestCase):
    def test_mix_prioritises_vulnerable_users_and_preserves_missing_unit_data(self):
        frame = sample_crashes().iloc[:2].copy()
        frame.loc[1, 'Count_Unit_Pedestrian'] = 1
        frame.loc[1, 'Count_Unit_Motorcycle_Moped'] = 1
        frame.loc[1, 'Count_Unit_Car'] = 0
        frame.loc[0, list(ROAD_USER_UNIT_COLUMNS.values())] = float('nan')
        self.assertEqual(
            road_user_mix(frame).tolist(),
            ['Unit type not recorded', 'Pedestrian or cyclist'],
        )


class RoadUserExpectationTests(unittest.TestCase):
    def test_adjusted_expectation_separates_motorcycle_mix_when_supported(self):
        adjusted = add_road_user_expectations(sample_crashes(), CONTEXT, minimum_reference_crashes=2)
        motorcycle_rows = adjusted['Road-user mix'].eq('Motorcycle or moped')
        other_rows = adjusted['Road-user mix'].eq('Car or other unit')
        self.assertEqual(adjusted.loc[motorcycle_rows, 'Expected (road setting)'].tolist(), [0.75, 0.75])
        self.assertEqual(adjusted.loc[motorcycle_rows, 'Expected (road-user adjusted)'].tolist(), [1.0, 1.0])
        self.assertEqual(adjusted.loc[other_rows, 'Expected (road-user adjusted)'].tolist(), [0.5, 0.5])
        self.assertTrue(adjusted['Road-user adjustment applied'].all())

    def test_sparse_road_user_cells_fall_back_to_setting_expectation(self):
        adjusted = add_road_user_expectations(sample_crashes(), CONTEXT)
        self.assertEqual(adjusted['Expected (road-user adjusted)'].tolist(), [0.75] * 4)
        self.assertFalse(adjusted['Road-user adjustment applied'].any())


class HotspotFactorProfileTests(unittest.TestCase):
    def test_profile_compares_local_factor_rates_with_matched_reference(self):
        profile = build_hotspot_factor_profile(
            sample_crashes(),
            CONTEXT,
            binary_fields={'Speed involved': 'Speeding'},
            categorical_fields={'Crash nature': 'Crash_Nature'},
            hotspot_ids=['A'],
            top_categories=1,
        )
        speeding = profile.loc[profile['Factor'].eq('Speed involved')].iloc[0]
        head_on = profile.loc[
            profile['Factor'].eq('Crash nature') & profile['Level'].eq('Head-on')
        ].iloc[0]
        self.assertEqual(speeding['Crashes'], 2)
        self.assertEqual(speeding['Share (%)'], 100)
        self.assertEqual(speeding['Matched expected share (%)'], 75)
        self.assertEqual(speeding['Difference (percentage points)'], 25)
        self.assertEqual(head_on['Matched expected share (%)'], 75)
        self.assertAlmostEqual(head_on['95% lower (%)'], 34.24, places=2)


class EncodeFieldsTests(unittest.TestCase):
    def test_rare_levels_pool_and_small_pools_join_the_reference(self):
        speed = pd.Series(['60'] * 5 + ['100'] * 3 + ['80'] + [None])
        encoded = encode_fields({'Speed zone': speed}, minimum_crashes=3)
        # '80' and Unknown pool to 2 crashes, below the minimum, so they join the reference '60'.
        self.assertEqual(encoded.reference_levels, {'Speed zone': '60'})
        self.assertEqual(list(encoded.design.columns), ['Speed zone: 100'])
        self.assertEqual(encoded.levels['Speed zone'].tolist(), ['60'] * 5 + ['100'] * 3 + ['60', '60'])
        self.assertEqual(encoded.term_fields, {'Speed zone: 100': 'Speed zone'})

    def test_flags_enter_as_their_own_fields(self):
        flags = pd.DataFrame({'Pedestrian': [True, False, False]})
        encoded = encode_fields({'Lighting': pd.Series(['Day', 'Day', 'Night'])}, flags, minimum_crashes=1)
        self.assertEqual(list(encoded.design.columns), ['Pedestrian', 'Lighting: Night'])
        self.assertTrue(pd.api.types.is_bool_dtype(encoded.levels['Pedestrian']))


class LinearShapTests(unittest.TestCase):
    def test_field_contributions_add_up_to_each_crash_log_odds(self):
        rng = np.random.default_rng(0)
        fields = {'Speed zone': pd.Series(rng.choice(['60', '80', '100'], 400)),
                  'Lighting': pd.Series(rng.choice(['Day', 'Night'], 400))}
        flags = pd.DataFrame({'Motorcycle': rng.random(400) < .2})
        encoded = encode_fields(fields, flags, minimum_crashes=10)
        outcome = rng.random(400) < .4
        model = LogisticRegression(C=np.inf, solver='newton-cholesky').fit(encoded.design, outcome)
        by_field, base = linear_shap(encoded.design, model.coef_, model.intercept_, encoded.term_fields)
        self.assertEqual(list(by_field.columns), ['Motorcycle', 'Speed zone', 'Lighting'])
        np.testing.assert_allclose(base + by_field.sum(axis=1), model.decision_function(encoded.design))
        np.testing.assert_allclose(by_field.mean(), 0, atol=1e-12)

    def test_mismatched_coefficients_are_rejected(self):
        with self.assertRaises(ValueError):
            linear_shap(pd.DataFrame({'a': [0.0, 1.0]}), [1.0, 2.0], [0.0])


class SiteShapTests(unittest.TestCase):
    def setUp(self):
        self.sites = pd.Series(['A', 'A', 'A', 'B', 'C'])
        self.field_shap = pd.DataFrame({
            'Speed zone': [0.6, 0.6, 0.0, -0.4, -0.8],
            'Motorcycle': [0.9, -0.1, -0.1, -0.1, -0.6],
            'Crash year': [0.3, 0.3, 0.3, -0.2, -0.7],
        })
        self.levels = pd.DataFrame({
            'Speed zone': ['100', '100', '60', '60', '60'],
            'Motorcycle': [True, False, False, False, False],
            'Crash year': ['2024'] * 5,
        })
        self.groups = {'Speed zone': 'Road design', 'Motorcycle': 'Road users', 'Crash year': 'Context'}

    def test_profile_averages_site_contributions_and_reports_site_levels(self):
        profile = site_shap_profile(self.field_shap, self.levels, self.sites, ['A', 'B'], self.groups)
        self.assertEqual(set(profile['Site']), {'A', 'B'})
        site_a = profile.loc[profile['Site'].eq('A')].set_index('Field')
        self.assertAlmostEqual(site_a.loc['Speed zone', 'Mean contribution (log-odds)'], 0.4)
        self.assertAlmostEqual(site_a.loc['Speed zone', 'Odds multiplier'], np.exp(0.4))
        self.assertEqual(site_a.loc['Speed zone', 'Level driving contribution'], '100')
        self.assertAlmostEqual(site_a.loc['Speed zone', 'Share at level (%)'], 200 / 3)
        self.assertEqual(site_a.loc['Motorcycle', 'Level driving contribution'], 'Involved')
        self.assertEqual(site_a.loc['Motorcycle', 'Crashes at level'], 1)
        self.assertEqual(site_a['Rank in site'].to_dict(), {'Speed zone': 1, 'Crash year': 2, 'Motorcycle': 3})

    def test_driving_level_follows_the_contribution_not_the_most_common_level(self):
        field_shap = pd.DataFrame({'Roadway feature': [-0.05, -0.05, -0.05, 0.4]})
        levels = pd.DataFrame({'Roadway feature': ['None', 'None', 'None', 'Cross intersection']})
        profile = site_shap_profile(field_shap, levels, pd.Series(['A'] * 4), ['A'],
                                    {'Roadway feature': 'Road design'})
        self.assertEqual(profile.loc[0, 'Level driving contribution'], 'Cross intersection')
        self.assertEqual(profile.loc[0, 'Crashes at level'], 1)

    def test_summary_splits_explained_and_unexplained_shares_and_skips_context_levers(self):
        profile = site_shap_profile(self.field_shap, self.levels, self.sites, ['A', 'B'], self.groups)
        predicted = [0.7, 0.5, 0.3, 0.2, 0.3]  # statewide mean 40%
        observed = [1, 1, 1, 0, 0]
        summary = site_shap_summary(profile, predicted, observed, self.sites, context_groups=['Context']).set_index('Site')
        self.assertAlmostEqual(summary.loc['A', 'Model-expected serious share (%)'], 50)
        self.assertAlmostEqual(summary.loc['A', 'Explained shift (pp)'], 10)
        self.assertAlmostEqual(summary.loc['A', 'Unexplained (pp)'], 50)
        self.assertEqual(summary.loc['A', 'Leading lever'], 'Speed zone')
        self.assertAlmostEqual(summary.loc['A', 'Road design (log-odds)'], 0.4)
        # Site B has no positive non-context contribution, so it has no leading lever.
        self.assertTrue(pd.isna(summary.loc['B', 'Leading lever']))


if __name__ == '__main__':
    unittest.main()
