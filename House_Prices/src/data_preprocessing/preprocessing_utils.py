import numpy as np

def skew_and_zero_transform(var, data, reverse = False):
    
    # 1. 왜도(log1p) + "it is zero" feature (9개)
    skew_and_zero_cols = [
        'MasVnrArea',
        'BsmtFinSF1',
        'BsmtFinSF2',
        'WoodDeckSF',
        'OpenPorchSF',
        '3SsnPorch',
        'ScreenPorch',
        'PoolArea',
        'MiscVal',
    ]

# 2. 왜도(log1p)만 (7개)
    skew_only_cols = [
        'LotFrontage',
        'LotArea',
        'BsmtUnfSF',
        'TotalBsmtSF',
        '1stFlrSF',
        'GrLivArea',
        'SalePrice',  # 타겟 변수(y): X 전처리 시 제외하고 별도 변환 권장
    ]

# 3. "it is zero" feature만 (3개)
    zero_only_cols = [
        '2ndFlrSF',
        'LowQualFinSF',
        'EnclosedPorch',
    ]

    data_transformed = data.copy()

    if not reverse:

        if var in skew_and_zero_cols:
            data_transformed[var] = np.log1p(data_transformed[var])
            data_transformed[var + '_is_zero'] = (data_transformed[var] == 0).astype(int)
        elif var in skew_only_cols:
            data_transformed[var] = np.log1p(data_transformed[var])
        elif var in zero_only_cols:
            data_transformed[var + '_is_zero'] = (data_transformed[var] == 0).astype(int)

    else:
        if var in skew_and_zero_cols:
            data_transformed[var] = np.expm1(data_transformed[var])
            data_transformed.drop(columns=[var + '_is_zero'], inplace=True)
        elif var in skew_only_cols:
            data_transformed[var] = np.expm1(data_transformed[var])
        elif var in zero_only_cols:
            data_transformed.drop(columns=[var + '_is_zero'], inplace=True)

    return data_transformed

def filna(var, data):
    data_filed = data.copy()

    turn_na_to_None = [
    'Alley',
    'GarageType',
    'MiscFeature',
    'BsmtQual',
    'BsmtCond',
    'BsmtExposure',
    'BsmtFinType1',
    'BsmtFinType2',
    'FireplaceQu',
    'GarageFinish',
    'GarageQual',
    'GarageCond',
    'PoolQC',
    'Fence',
    'GarageYrBlt',
    'MasVnrType'
    ]

    few_Nans = [
    'MasVnrArea', 'Electrical', 'MSZoning', 'BsmtFullBath', 'Functional',
    'Utilities', 'BsmtHalfBath', 'BsmtUnfSF', 'BsmtFinSF2', 'GarageArea',
    'BsmtFinSF1', 'TotalBsmtSF', 'SaleType', 'Exterior1st', 'KitchenQual',
    'GarageCars', 'Exterior2nd'
    ]

    Many_Nans = ['LotFrontage']
