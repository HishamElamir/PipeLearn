"""
Catalog of sklearn components with their parameters and metadata
"""

COMPONENT_CATALOG = {
    "preprocessing": {
        "StandardScaler": {
            "class": "sklearn.preprocessing.StandardScaler",
            "description": "Standardize features by removing the mean and scaling to unit variance",
            "parameters": {
                "with_mean": {
                    "type": "boolean",
                    "default": True,
                    "description": "If True, center the data before scaling"
                },
                "with_std": {
                    "type": "boolean",
                    "default": True,
                    "description": "If True, scale the data to unit variance"
                }
            },
            "input": "numeric",
            "output": "numeric"
        },
        "MinMaxScaler": {
            "class": "sklearn.preprocessing.MinMaxScaler",
            "description": "Transform features by scaling each feature to a given range",
            "parameters": {
                "feature_range": {
                    "type": "tuple",
                    "default": [0, 1],
                    "description": "Desired range of transformed data"
                }
            },
            "input": "numeric",
            "output": "numeric"
        },
        "RobustScaler": {
            "class": "sklearn.preprocessing.RobustScaler",
            "description": "Scale features using statistics that are robust to outliers",
            "parameters": {
                "with_centering": {
                    "type": "boolean",
                    "default": True,
                    "description": "If True, center the data before scaling"
                },
                "with_scaling": {
                    "type": "boolean",
                    "default": True,
                    "description": "If True, scale the data to interquartile range"
                }
            },
            "input": "numeric",
            "output": "numeric"
        },
        "Normalizer": {
            "class": "sklearn.preprocessing.Normalizer",
            "description": "Normalize samples individually to unit norm",
            "parameters": {
                "norm": {
                    "type": "select",
                    "options": ["l1", "l2", "max"],
                    "default": "l2",
                    "description": "The norm to use to normalize each non zero sample"
                }
            },
            "input": "numeric",
            "output": "numeric"
        },
        "OneHotEncoder": {
            "class": "sklearn.preprocessing.OneHotEncoder",
            "description": "Encode categorical features as a one-hot numeric array",
            "parameters": {
                "drop": {
                    "type": "select",
                    "options": ["None", "first", "if_binary"],
                    "default": "None",
                    "description": "Specifies a methodology to drop one of the categories per feature"
                },
                "sparse": {
                    "type": "boolean",
                    "default": False,
                    "description": "Will return sparse matrix if set True else will return an array"
                }
            },
            "input": "categorical",
            "output": "numeric"
        },
        "LabelEncoder": {
            "class": "sklearn.preprocessing.LabelEncoder",
            "description": "Encode target labels with value between 0 and n_classes-1",
            "parameters": {},
            "input": "categorical",
            "output": "numeric"
        },
        "PolynomialFeatures": {
            "class": "sklearn.preprocessing.PolynomialFeatures",
            "description": "Generate polynomial and interaction features",
            "parameters": {
                "degree": {
                    "type": "number",
                    "default": 2,
                    "description": "The degree of the polynomial features"
                },
                "include_bias": {
                    "type": "boolean",
                    "default": True,
                    "description": "If True, then include a bias column"
                }
            },
            "input": "numeric",
            "output": "numeric"
        }
    },
    "feature_selection": {
        "SelectKBest": {
            "class": "sklearn.feature_selection.SelectKBest",
            "description": "Select features according to the k highest scores",
            "parameters": {
                "k": {
                    "type": "number",
                    "default": 10,
                    "description": "Number of top features to select"
                }
            },
            "input": "numeric",
            "output": "numeric"
        },
        "VarianceThreshold": {
            "class": "sklearn.feature_selection.VarianceThreshold",
            "description": "Feature selector that removes all low-variance features",
            "parameters": {
                "threshold": {
                    "type": "number",
                    "default": 0.0,
                    "description": "Features with a training-set variance lower than this threshold will be removed"
                }
            },
            "input": "numeric",
            "output": "numeric"
        },
        "RFE": {
            "class": "sklearn.feature_selection.RFE",
            "description": "Feature ranking with recursive feature elimination",
            "parameters": {
                "n_features_to_select": {
                    "type": "number",
                    "default": None,
                    "description": "The number of features to select"
                }
            },
            "input": "numeric",
            "output": "numeric"
        }
    },
    "decomposition": {
        "PCA": {
            "class": "sklearn.decomposition.PCA",
            "description": "Principal component analysis (PCA)",
            "parameters": {
                "n_components": {
                    "type": "number",
                    "default": None,
                    "description": "Number of components to keep"
                },
                "whiten": {
                    "type": "boolean",
                    "default": False,
                    "description": "When True the components_ vectors are multiplied by n_samples and divided by singular values"
                }
            },
            "input": "numeric",
            "output": "numeric"
        },
        "TruncatedSVD": {
            "class": "sklearn.decomposition.TruncatedSVD",
            "description": "Dimensionality reduction using truncated SVD",
            "parameters": {
                "n_components": {
                    "type": "number",
                    "default": 2,
                    "description": "Desired dimensionality of output data"
                }
            },
            "input": "numeric",
            "output": "numeric"
        }
    },
    "estimators": {
        "LogisticRegression": {
            "class": "sklearn.linear_model.LogisticRegression",
            "description": "Logistic Regression classifier",
            "parameters": {
                "C": {
                    "type": "number",
                    "default": 1.0,
                    "description": "Inverse of regularization strength"
                },
                "max_iter": {
                    "type": "number",
                    "default": 100,
                    "description": "Maximum number of iterations"
                },
                "random_state": {
                    "type": "number",
                    "default": None,
                    "description": "Random state for reproducibility"
                }
            },
            "input": "numeric",
            "output": "prediction",
            "type": "classifier"
        },
        "RandomForestClassifier": {
            "class": "sklearn.ensemble.RandomForestClassifier",
            "description": "Random Forest classifier",
            "parameters": {
                "n_estimators": {
                    "type": "number",
                    "default": 100,
                    "description": "The number of trees in the forest"
                },
                "max_depth": {
                    "type": "number",
                    "default": None,
                    "description": "The maximum depth of the tree"
                },
                "random_state": {
                    "type": "number",
                    "default": None,
                    "description": "Random state for reproducibility"
                }
            },
            "input": "numeric",
            "output": "prediction",
            "type": "classifier"
        },
        "SVC": {
            "class": "sklearn.svm.SVC",
            "description": "Support Vector Classification",
            "parameters": {
                "C": {
                    "type": "number",
                    "default": 1.0,
                    "description": "Regularization parameter"
                },
                "kernel": {
                    "type": "select",
                    "options": ["linear", "poly", "rbf", "sigmoid"],
                    "default": "rbf",
                    "description": "Specifies the kernel type"
                },
                "random_state": {
                    "type": "number",
                    "default": None,
                    "description": "Random state for reproducibility"
                }
            },
            "input": "numeric",
            "output": "prediction",
            "type": "classifier"
        },
        "LinearRegression": {
            "class": "sklearn.linear_model.LinearRegression",
            "description": "Ordinary least squares Linear Regression",
            "parameters": {
                "fit_intercept": {
                    "type": "boolean",
                    "default": True,
                    "description": "Whether to calculate the intercept"
                }
            },
            "input": "numeric",
            "output": "prediction",
            "type": "regressor"
        },
        "RandomForestRegressor": {
            "class": "sklearn.ensemble.RandomForestRegressor",
            "description": "Random Forest regressor",
            "parameters": {
                "n_estimators": {
                    "type": "number",
                    "default": 100,
                    "description": "The number of trees in the forest"
                },
                "max_depth": {
                    "type": "number",
                    "default": None,
                    "description": "The maximum depth of the tree"
                },
                "random_state": {
                    "type": "number",
                    "default": None,
                    "description": "Random state for reproducibility"
                }
            },
            "input": "numeric",
            "output": "prediction",
            "type": "regressor"
        },
        "GradientBoostingClassifier": {
            "class": "sklearn.ensemble.GradientBoostingClassifier",
            "description": "Gradient Boosting for classification",
            "parameters": {
                "n_estimators": {
                    "type": "number",
                    "default": 100,
                    "description": "The number of boosting stages"
                },
                "learning_rate": {
                    "type": "number",
                    "default": 0.1,
                    "description": "Learning rate shrinks the contribution of each tree"
                },
                "max_depth": {
                    "type": "number",
                    "default": 3,
                    "description": "Maximum depth of the individual regression estimators"
                },
                "random_state": {
                    "type": "number",
                    "default": None,
                    "description": "Random state for reproducibility"
                }
            },
            "input": "numeric",
            "output": "prediction",
            "type": "classifier"
        }
    },
    "imputation": {
        "SimpleImputer": {
            "class": "sklearn.impute.SimpleImputer",
            "description": "Imputation transformer for completing missing values",
            "parameters": {
                "strategy": {
                    "type": "select",
                    "options": ["mean", "median", "most_frequent", "constant"],
                    "default": "mean",
                    "description": "The imputation strategy"
                }
            },
            "input": "numeric",
            "output": "numeric"
        },
        "KNNImputer": {
            "class": "sklearn.impute.KNNImputer",
            "description": "Imputation for completing missing values using k-Nearest Neighbors",
            "parameters": {
                "n_neighbors": {
                    "type": "number",
                    "default": 5,
                    "description": "Number of neighboring samples to use for imputation"
                }
            },
            "input": "numeric",
            "output": "numeric"
        }
    }
}
