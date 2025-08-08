from setuptools import setup, find_packages


setup(
    name="DotaBets",
    version="0.1.0",
    packages=find_packages(exclude=["venv", "venv.*", "*.egg-info"]),
    include_package_data=True,
    description="Dota 2 match prediction app and ML package",
    author="",
    author_email="",
    python_requires=">=3.10",
    install_requires=[
        # web group
        "Flask>=2.2",

        # data group
        "pandas>=2.0",
        "numpy>=1.24",

        # ml-core group
        "scikit-learn>=1.3",

        # database group
        "SQLAlchemy>=2.0",

        # api/scraping group
        "requests>=2.31",

        # cli/progress group
        "tqdm>=4.66",

        # optimization/hpo group
        "optuna>=3.0",
    ],
    extras_require={
        # automl group (heavy, optional)
        "automl": [
            "autogluon>=1.4.0",
            "lightgbm>=4.1.0",
            "xgboost>=2.0.0",
            "catboost>=1.2.5",
            "flaml>=2.3.0",
        ],
    },
)
