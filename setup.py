from setuptools import setup, find_packages

setup(
    name="mic_dp",
    version="0.3.3",
    packages=find_packages(include=["mic_dp", "mic_dp.*"]),
    install_requires=[
        "diffprivlib",
        "scikit-learn<1.8",
        "pandas",
        "numpy",
        "matplotlib",
        "seaborn",
        "scipy",
        "lifelines",
        "statsmodels"
    ],
    author="Wenjun Yang, Eyhab Al-masri, Olivera Kotevska",
    author_email="wy927@uw.edu, ealmasri@uw.edu, kotevskao@ornl.gov",
    description="A Python package for maximum information coefficient differential privacy",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    keywords="differential-privacy mic machine-learning privacy-preserving feature-selection",
    url="https://github.com/uwtintres/mic-dp",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Security :: Cryptography",
        "Development Status :: 4 - Beta"
    ],
    python_requires=">=3.7",
    include_package_data=True,
)
