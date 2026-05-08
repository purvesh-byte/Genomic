# final_gene-insights-gui-main

## 📑 Table of Contents

- [Description](#description)
- [Features](#features)
- [Quick Start](#quick-start)
- [Run Commands](#run-commands)
- [Screenshots](#screenshots)
- [Project Structure](#project-structure)
- [Contributing](#contributing)

## 📝 Description

Gene Insights GUI is a comprehensive bioinformatics platform designed for the exploration and interpretation of genomic data. This versatile tool offers multiple interfaces, including an intuitive web-based GUI for visual analysis and a robust command-line interface for automated workflows. With a focus on reliability and performance, the project features a fully integrated API, a secure database for managing large-scale biological datasets, and a rigorous testing suite to ensure data integrity. Gene Insights GUI provides a streamlined environment for researchers and scientists to gain deeper insights into genetic information.

## ✨ Features

- 🌐 Api
- 🗄️ Database
- 🧪 Testing
- 💻 Cli
- 🕸️ Web

## ⚡ Quick Start

```bash

# Clone the repository
git clone <repository-url>

# Install dependencies and run

# (See Development Setup below)
```

## 🚀 Run Commands

- **test**: `make test`

## 📸 Screenshots


<p align="center">
  <img src="https://www.image2url.com/r2/default/images/1778239591658-7edb512a-1d69-4751-9bb2-c58f319f94f0.png" alt="Main Application View" width="80%"/>
</p>

<p align="center">
  <img src="https://www.image2url.com/r2/default/images/1778239450457-dafeccf0-1908-4953-b9ef-9e38f992cfe8.png" alt="Feature Showcase" width="80%"/>
</p>

## 📁 Project Structure

```
final_gene-insights-gui-main
├── backend
│   ├── Dockerfile
│   ├── app.py
│   ├── config
│   │   └── config.py
│   ├── ensemble_predictor.py
│   ├── models
│   │   ├── disorder_subclass_ensemble.joblib
│   │   ├── disorder_subclass_mlp.joblib
│   │   ├── genetic_disorder_ensemble.joblib
│   │   └── genetic_disorder_mlp.joblib
│   ├── requirements.txt
│   ├── routes
│   │   └── prediction_routes.py
│   ├── services
│   │   ├── ai_service.py
│   │   └── prediction_service.py
│   ├── train.csv
│   ├── train_model.py
│   ├── utils
│   │   └── database.py
│   └── venv
│       ├── lib
│       │   └── python3.12
│       │       └── site-packages
│       │           ├── blinker
│       │           │   ├── __init__.py
│       │           │   ├── _utilities.py
│       │           │   ├── base.py
│       │           │   └── py.typed
│       │           ├── blinker-1.9.0.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE.txt
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   └── WHEEL
│       │           ├── click
│       │           │   ├── __init__.py
│       │           │   ├── _compat.py
│       │           │   ├── _termui_impl.py
│       │           │   ├── _textwrap.py
│       │           │   ├── _utils.py
│       │           │   ├── _winconsole.py
│       │           │   ├── core.py
│       │           │   ├── decorators.py
│       │           │   ├── exceptions.py
│       │           │   ├── formatting.py
│       │           │   ├── globals.py
│       │           │   ├── parser.py
│       │           │   ├── py.typed
│       │           │   ├── shell_completion.py
│       │           │   ├── termui.py
│       │           │   ├── testing.py
│       │           │   ├── types.py
│       │           │   └── utils.py
│       │           ├── click-8.3.1.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── WHEEL
│       │           │   └── licenses
│       │           │       └── LICENSE.txt
│       │           ├── dateutil
│       │           │   ├── __init__.py
│       │           │   ├── _common.py
│       │           │   ├── _version.py
│       │           │   ├── easter.py
│       │           │   ├── parser
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _parser.py
│       │           │   │   └── isoparser.py
│       │           │   ├── relativedelta.py
│       │           │   ├── rrule.py
│       │           │   ├── tz
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _common.py
│       │           │   │   ├── _factories.py
│       │           │   │   ├── tz.py
│       │           │   │   └── win.py
│       │           │   ├── tzwin.py
│       │           │   ├── utils.py
│       │           │   └── zoneinfo
│       │           │       ├── __init__.py
│       │           │       ├── dateutil-zoneinfo.tar.gz
│       │           │       └── rebuild.py
│       │           ├── flask
│       │           │   ├── __init__.py
│       │           │   ├── __main__.py
│       │           │   ├── app.py
│       │           │   ├── blueprints.py
│       │           │   ├── cli.py
│       │           │   ├── config.py
│       │           │   ├── ctx.py
│       │           │   ├── debughelpers.py
│       │           │   ├── globals.py
│       │           │   ├── helpers.py
│       │           │   ├── json
│       │           │   │   ├── __init__.py
│       │           │   │   ├── provider.py
│       │           │   │   └── tag.py
│       │           │   ├── logging.py
│       │           │   ├── py.typed
│       │           │   ├── sansio
│       │           │   │   ├── app.py
│       │           │   │   ├── blueprints.py
│       │           │   │   └── scaffold.py
│       │           │   ├── sessions.py
│       │           │   ├── signals.py
│       │           │   ├── templating.py
│       │           │   ├── testing.py
│       │           │   ├── typing.py
│       │           │   ├── views.py
│       │           │   └── wrappers.py
│       │           ├── flask-3.1.0.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE.txt
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── REQUESTED
│       │           │   ├── WHEEL
│       │           │   └── entry_points.txt
│       │           ├── flask_cors
│       │           │   ├── __init__.py
│       │           │   ├── core.py
│       │           │   ├── decorator.py
│       │           │   ├── extension.py
│       │           │   └── version.py
│       │           ├── flask_cors-5.0.1.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── REQUESTED
│       │           │   ├── WHEEL
│       │           │   └── top_level.txt
│       │           ├── gunicorn
│       │           │   ├── __init__.py
│       │           │   ├── __main__.py
│       │           │   ├── app
│       │           │   │   ├── __init__.py
│       │           │   │   ├── base.py
│       │           │   │   ├── pasterapp.py
│       │           │   │   └── wsgiapp.py
│       │           │   ├── arbiter.py
│       │           │   ├── config.py
│       │           │   ├── debug.py
│       │           │   ├── errors.py
│       │           │   ├── glogging.py
│       │           │   ├── http
│       │           │   │   ├── __init__.py
│       │           │   │   ├── body.py
│       │           │   │   ├── errors.py
│       │           │   │   ├── message.py
│       │           │   │   ├── parser.py
│       │           │   │   ├── unreader.py
│       │           │   │   └── wsgi.py
│       │           │   ├── instrument
│       │           │   │   ├── __init__.py
│       │           │   │   └── statsd.py
│       │           │   ├── pidfile.py
│       │           │   ├── reloader.py
│       │           │   ├── sock.py
│       │           │   ├── systemd.py
│       │           │   ├── util.py
│       │           │   └── workers
│       │           │       ├── __init__.py
│       │           │       ├── base.py
│       │           │       ├── base_async.py
│       │           │       ├── geventlet.py
│       │           │       ├── ggevent.py
│       │           │       ├── gthread.py
│       │           │       ├── gtornado.py
│       │           │       ├── sync.py
│       │           │       └── workertmp.py
│       │           ├── gunicorn-23.0.0.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── REQUESTED
│       │           │   ├── WHEEL
│       │           │   ├── entry_points.txt
│       │           │   └── top_level.txt
│       │           ├── imbalanced_learn-0.14.1.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── REQUESTED
│       │           │   ├── WHEEL
│       │           │   ├── licenses
│       │           │   │   ├── AUTHORS.rst
│       │           │   │   └── LICENSE
│       │           │   └── top_level.txt
│       │           ├── imblearn
│       │           │   ├── VERSION.txt
│       │           │   ├── __init__.py
│       │           │   ├── _version.py
│       │           │   ├── base.py
│       │           │   ├── combine
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _smote_enn.py
│       │           │   │   ├── _smote_tomek.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_smote_enn.py
│       │           │   │       └── test_smote_tomek.py
│       │           │   ├── datasets
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _imbalance.py
│       │           │   │   ├── _zenodo.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_imbalance.py
│       │           │   │       └── test_zenodo.py
│       │           │   ├── ensemble
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _bagging.py
│       │           │   │   ├── _common.py
│       │           │   │   ├── _easy_ensemble.py
│       │           │   │   ├── _forest.py
│       │           │   │   ├── _weight_boosting.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_bagging.py
│       │           │   │       ├── test_easy_ensemble.py
│       │           │   │       ├── test_forest.py
│       │           │   │       └── test_weight_boosting.py
│       │           │   ├── exceptions.py
│       │           │   ├── keras
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _generator.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       └── test_generator.py
│       │           │   ├── metrics
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _classification.py
│       │           │   │   ├── pairwise.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_classification.py
│       │           │   │       ├── test_pairwise.py
│       │           │   │       └── test_score_objects.py
│       │           │   ├── model_selection
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _split.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       └── test_split.py
│       │           │   ├── over_sampling
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _adasyn.py
│       │           │   │   ├── _random_over_sampler.py
│       │           │   │   ├── _smote
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── base.py
│       │           │   │   │   ├── cluster.py
│       │           │   │   │   ├── filter.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── test_borderline_smote.py
│       │           │   │   │       ├── test_kmeans_smote.py
│       │           │   │   │       ├── test_smote.py
│       │           │   │   │       ├── test_smote_nc.py
│       │           │   │   │       ├── test_smoten.py
│       │           │   │   │       └── test_svm_smote.py
│       │           │   │   ├── base.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_adasyn.py
│       │           │   │       ├── test_common.py
│       │           │   │       └── test_random_over_sampler.py
│       │           │   ├── pipeline.py
│       │           │   ├── tensorflow
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _generator.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       └── test_generator.py
│       │           │   ├── tests
│       │           │   │   ├── __init__.py
│       │           │   │   ├── test_base.py
│       │           │   │   ├── test_common.py
│       │           │   │   ├── test_docstring_parameters.py
│       │           │   │   ├── test_exceptions.py
│       │           │   │   ├── test_pipeline.py
│       │           │   │   └── test_public_functions.py
│       │           │   ├── under_sampling
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _prototype_generation
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _cluster_centroids.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       └── test_cluster_centroids.py
│       │           │   │   ├── _prototype_selection
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _condensed_nearest_neighbour.py
│       │           │   │   │   ├── _edited_nearest_neighbours.py
│       │           │   │   │   ├── _instance_hardness_threshold.py
│       │           │   │   │   ├── _nearmiss.py
│       │           │   │   │   ├── _neighbourhood_cleaning_rule.py
│       │           │   │   │   ├── _one_sided_selection.py
│       │           │   │   │   ├── _random_under_sampler.py
│       │           │   │   │   ├── _tomek_links.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── test_allknn.py
│       │           │   │   │       ├── test_condensed_nearest_neighbour.py
│       │           │   │   │       ├── test_edited_nearest_neighbours.py
│       │           │   │   │       ├── test_instance_hardness_threshold.py
│       │           │   │   │       ├── test_nearmiss.py
│       │           │   │   │       ├── test_neighbourhood_cleaning_rule.py
│       │           │   │   │       ├── test_one_sided_selection.py
│       │           │   │   │       ├── test_random_under_sampler.py
│       │           │   │   │       ├── test_repeated_edited_nearest_neighbours.py
│       │           │   │   │       └── test_tomek_links.py
│       │           │   │   └── base.py
│       │           │   └── utils
│       │           │       ├── __init__.py
│       │           │       ├── _docstring.py
│       │           │       ├── _show_versions.py
│       │           │       ├── _tags.py
│       │           │       ├── _test_common
│       │           │       │   ├── __init__.py
│       │           │       │   └── instance_generator.py
│       │           │       ├── _validation.py
│       │           │       ├── deprecation.py
│       │           │       ├── estimator_checks.py
│       │           │       ├── testing.py
│       │           │       └── tests
│       │           │           ├── __init__.py
│       │           │           ├── test_deprecation.py
│       │           │           ├── test_docstring.py
│       │           │           ├── test_estimator_checks.py
│       │           │           ├── test_min_dependencies.py
│       │           │           ├── test_show_versions.py
│       │           │           ├── test_testing.py
│       │           │           └── test_validation.py
│       │           ├── itsdangerous
│       │           │   ├── __init__.py
│       │           │   ├── _json.py
│       │           │   ├── encoding.py
│       │           │   ├── exc.py
│       │           │   ├── py.typed
│       │           │   ├── serializer.py
│       │           │   ├── signer.py
│       │           │   ├── timed.py
│       │           │   └── url_safe.py
│       │           ├── itsdangerous-2.2.0.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE.txt
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   └── WHEEL
│       │           ├── jinja2
│       │           │   ├── __init__.py
│       │           │   ├── _identifier.py
│       │           │   ├── async_utils.py
│       │           │   ├── bccache.py
│       │           │   ├── compiler.py
│       │           │   ├── constants.py
│       │           │   ├── debug.py
│       │           │   ├── defaults.py
│       │           │   ├── environment.py
│       │           │   ├── exceptions.py
│       │           │   ├── ext.py
│       │           │   ├── filters.py
│       │           │   ├── idtracking.py
│       │           │   ├── lexer.py
│       │           │   ├── loaders.py
│       │           │   ├── meta.py
│       │           │   ├── nativetypes.py
│       │           │   ├── nodes.py
│       │           │   ├── optimizer.py
│       │           │   ├── parser.py
│       │           │   ├── py.typed
│       │           │   ├── runtime.py
│       │           │   ├── sandbox.py
│       │           │   ├── tests.py
│       │           │   ├── utils.py
│       │           │   └── visitor.py
│       │           ├── jinja2-3.1.6.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── WHEEL
│       │           │   ├── entry_points.txt
│       │           │   └── licenses
│       │           │       └── LICENSE.txt
│       │           ├── joblib
│       │           │   ├── __init__.py
│       │           │   ├── _cloudpickle_wrapper.py
│       │           │   ├── _dask.py
│       │           │   ├── _memmapping_reducer.py
│       │           │   ├── _multiprocessing_helpers.py
│       │           │   ├── _parallel_backends.py
│       │           │   ├── _store_backends.py
│       │           │   ├── _utils.py
│       │           │   ├── backports.py
│       │           │   ├── compressor.py
│       │           │   ├── disk.py
│       │           │   ├── executor.py
│       │           │   ├── externals
│       │           │   │   ├── __init__.py
│       │           │   │   ├── cloudpickle
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── cloudpickle.py
│       │           │   │   │   └── cloudpickle_fast.py
│       │           │   │   └── loky
│       │           │   │       ├── __init__.py
│       │           │   │       ├── _base.py
│       │           │   │       ├── backend
│       │           │   │       │   ├── __init__.py
│       │           │   │       │   ├── _posix_reduction.py
│       │           │   │       │   ├── _win_reduction.py
│       │           │   │       │   ├── context.py
│       │           │   │       │   ├── fork_exec.py
│       │           │   │       │   ├── popen_loky_posix.py
│       │           │   │       │   ├── popen_loky_win32.py
│       │           │   │       │   ├── process.py
│       │           │   │       │   ├── queues.py
│       │           │   │       │   ├── reduction.py
│       │           │   │       │   ├── resource_tracker.py
│       │           │   │       │   ├── spawn.py
│       │           │   │       │   ├── synchronize.py
│       │           │   │       │   └── utils.py
│       │           │   │       ├── cloudpickle_wrapper.py
│       │           │   │       ├── initializers.py
│       │           │   │       ├── process_executor.py
│       │           │   │       └── reusable_executor.py
│       │           │   ├── func_inspect.py
│       │           │   ├── hashing.py
│       │           │   ├── logger.py
│       │           │   ├── memory.py
│       │           │   ├── numpy_pickle.py
│       │           │   ├── numpy_pickle_compat.py
│       │           │   ├── numpy_pickle_utils.py
│       │           │   ├── parallel.py
│       │           │   ├── pool.py
│       │           │   ├── test
│       │           │   │   ├── __init__.py
│       │           │   │   ├── common.py
│       │           │   │   ├── data
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── create_numpy_pickle.py
│       │           │   │   │   ├── joblib_0.10.0_compressed_pickle_py27_np16.gz
│       │           │   │   │   ├── joblib_0.10.0_compressed_pickle_py27_np17.gz
│       │           │   │   │   ├── joblib_0.10.0_compressed_pickle_py33_np18.gz
│       │           │   │   │   ├── joblib_0.10.0_compressed_pickle_py34_np19.gz
│       │           │   │   │   ├── joblib_0.10.0_compressed_pickle_py35_np19.gz
│       │           │   │   │   ├── joblib_0.10.0_pickle_py27_np17.pkl
│       │           │   │   │   ├── joblib_0.10.0_pickle_py27_np17.pkl.bz2
│       │           │   │   │   ├── joblib_0.10.0_pickle_py27_np17.pkl.gzip
│       │           │   │   │   ├── joblib_0.10.0_pickle_py27_np17.pkl.lzma
│       │           │   │   │   ├── joblib_0.10.0_pickle_py27_np17.pkl.xz
│       │           │   │   │   ├── joblib_0.10.0_pickle_py33_np18.pkl
│       │           │   │   │   ├── joblib_0.10.0_pickle_py33_np18.pkl.bz2
│       │           │   │   │   ├── joblib_0.10.0_pickle_py33_np18.pkl.gzip
│       │           │   │   │   ├── joblib_0.10.0_pickle_py33_np18.pkl.lzma
│       │           │   │   │   ├── joblib_0.10.0_pickle_py33_np18.pkl.xz
│       │           │   │   │   ├── joblib_0.10.0_pickle_py34_np19.pkl
│       │           │   │   │   ├── joblib_0.10.0_pickle_py34_np19.pkl.bz2
│       │           │   │   │   ├── joblib_0.10.0_pickle_py34_np19.pkl.gzip
│       │           │   │   │   ├── joblib_0.10.0_pickle_py34_np19.pkl.lzma
│       │           │   │   │   ├── joblib_0.10.0_pickle_py34_np19.pkl.xz
│       │           │   │   │   ├── joblib_0.10.0_pickle_py35_np19.pkl
│       │           │   │   │   ├── joblib_0.10.0_pickle_py35_np19.pkl.bz2
│       │           │   │   │   ├── joblib_0.10.0_pickle_py35_np19.pkl.gzip
│       │           │   │   │   ├── joblib_0.10.0_pickle_py35_np19.pkl.lzma
│       │           │   │   │   ├── joblib_0.10.0_pickle_py35_np19.pkl.xz
│       │           │   │   │   ├── joblib_0.11.0_compressed_pickle_py36_np111.gz
│       │           │   │   │   ├── joblib_0.11.0_pickle_py36_np111.pkl
│       │           │   │   │   ├── joblib_0.11.0_pickle_py36_np111.pkl.bz2
│       │           │   │   │   ├── joblib_0.11.0_pickle_py36_np111.pkl.gzip
│       │           │   │   │   ├── joblib_0.11.0_pickle_py36_np111.pkl.lzma
│       │           │   │   │   ├── joblib_0.11.0_pickle_py36_np111.pkl.xz
│       │           │   │   │   ├── joblib_0.8.4_compressed_pickle_py27_np17.gz
│       │           │   │   │   ├── joblib_0.9.2_compressed_pickle_py27_np16.gz
│       │           │   │   │   ├── joblib_0.9.2_compressed_pickle_py27_np17.gz
│       │           │   │   │   ├── joblib_0.9.2_compressed_pickle_py34_np19.gz
│       │           │   │   │   ├── joblib_0.9.2_compressed_pickle_py35_np19.gz
│       │           │   │   │   ├── joblib_0.9.2_pickle_py27_np16.pkl
│       │           │   │   │   ├── joblib_0.9.2_pickle_py27_np16.pkl_01.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py27_np16.pkl_02.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py27_np16.pkl_03.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py27_np16.pkl_04.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py27_np17.pkl
│       │           │   │   │   ├── joblib_0.9.2_pickle_py27_np17.pkl_01.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py27_np17.pkl_02.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py27_np17.pkl_03.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py27_np17.pkl_04.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py33_np18.pkl
│       │           │   │   │   ├── joblib_0.9.2_pickle_py33_np18.pkl_01.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py33_np18.pkl_02.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py33_np18.pkl_03.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py33_np18.pkl_04.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py34_np19.pkl
│       │           │   │   │   ├── joblib_0.9.2_pickle_py34_np19.pkl_01.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py34_np19.pkl_02.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py34_np19.pkl_03.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py34_np19.pkl_04.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py35_np19.pkl
│       │           │   │   │   ├── joblib_0.9.2_pickle_py35_np19.pkl_01.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py35_np19.pkl_02.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py35_np19.pkl_03.npy
│       │           │   │   │   ├── joblib_0.9.2_pickle_py35_np19.pkl_04.npy
│       │           │   │   │   ├── joblib_0.9.4.dev0_compressed_cache_size_pickle_py35_np19.gz
│       │           │   │   │   ├── joblib_0.9.4.dev0_compressed_cache_size_pickle_py35_np19.gz_01.npy.z
│       │           │   │   │   ├── joblib_0.9.4.dev0_compressed_cache_size_pickle_py35_np19.gz_02.npy.z
│       │           │   │   │   └── joblib_0.9.4.dev0_compressed_cache_size_pickle_py35_np19.gz_03.npy.z
│       │           │   │   ├── test_backports.py
│       │           │   │   ├── test_cloudpickle_wrapper.py
│       │           │   │   ├── test_config.py
│       │           │   │   ├── test_dask.py
│       │           │   │   ├── test_disk.py
│       │           │   │   ├── test_func_inspect.py
│       │           │   │   ├── test_func_inspect_special_encoding.py
│       │           │   │   ├── test_hashing.py
│       │           │   │   ├── test_init.py
│       │           │   │   ├── test_logger.py
│       │           │   │   ├── test_memmapping.py
│       │           │   │   ├── test_memory.py
│       │           │   │   ├── test_memory_async.py
│       │           │   │   ├── test_missing_multiprocessing.py
│       │           │   │   ├── test_module.py
│       │           │   │   ├── test_numpy_pickle.py
│       │           │   │   ├── test_numpy_pickle_compat.py
│       │           │   │   ├── test_numpy_pickle_utils.py
│       │           │   │   ├── test_parallel.py
│       │           │   │   ├── test_store_backends.py
│       │           │   │   ├── test_testing.py
│       │           │   │   ├── test_utils.py
│       │           │   │   └── testutils.py
│       │           │   └── testing.py
│       │           ├── joblib-1.4.2.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE.txt
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── REQUESTED
│       │           │   ├── WHEEL
│       │           │   └── top_level.txt
│       │           ├── markupsafe
│       │           │   ├── __init__.py
│       │           │   ├── _native.py
│       │           │   ├── _speedups.c
│       │           │   ├── _speedups.cpython-312-x86_64-linux-gnu.so
│       │           │   ├── _speedups.pyi
│       │           │   └── py.typed
│       │           ├── markupsafe-3.0.3.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── WHEEL
│       │           │   ├── licenses
│       │           │   │   └── LICENSE.txt
│       │           │   └── top_level.txt
│       │           ├── numpy
│       │           │   ├── __config__.py
│       │           │   ├── __config__.pyi
│       │           │   ├── __init__.cython-30.pxd
│       │           │   ├── __init__.pxd
│       │           │   ├── __init__.py
│       │           │   ├── __init__.pyi
│       │           │   ├── _array_api_info.py
│       │           │   ├── _array_api_info.pyi
│       │           │   ├── _configtool.py
│       │           │   ├── _configtool.pyi
│       │           │   ├── _core
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __init__.pyi
│       │           │   │   ├── _add_newdocs.py
│       │           │   │   ├── _add_newdocs_scalars.py
│       │           │   │   ├── _asarray.py
│       │           │   │   ├── _asarray.pyi
│       │           │   │   ├── _dtype.py
│       │           │   │   ├── _dtype_ctypes.py
│       │           │   │   ├── _exceptions.py
│       │           │   │   ├── _internal.py
│       │           │   │   ├── _internal.pyi
│       │           │   │   ├── _machar.py
│       │           │   │   ├── _methods.py
│       │           │   │   ├── _multiarray_tests.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _multiarray_umath.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _operand_flag_tests.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _rational_tests.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _simd.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _string_helpers.py
│       │           │   │   ├── _struct_ufunc_tests.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _type_aliases.py
│       │           │   │   ├── _type_aliases.pyi
│       │           │   │   ├── _ufunc_config.py
│       │           │   │   ├── _ufunc_config.pyi
│       │           │   │   ├── _umath_tests.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── arrayprint.py
│       │           │   │   ├── arrayprint.pyi
│       │           │   │   ├── cversions.py
│       │           │   │   ├── defchararray.py
│       │           │   │   ├── defchararray.pyi
│       │           │   │   ├── einsumfunc.py
│       │           │   │   ├── einsumfunc.pyi
│       │           │   │   ├── fromnumeric.py
│       │           │   │   ├── fromnumeric.pyi
│       │           │   │   ├── function_base.py
│       │           │   │   ├── function_base.pyi
│       │           │   │   ├── getlimits.py
│       │           │   │   ├── getlimits.pyi
│       │           │   │   ├── include
│       │           │   │   │   └── numpy
│       │           │   │   │       ├── __multiarray_api.c
│       │           │   │   │       ├── __multiarray_api.h
│       │           │   │   │       ├── __ufunc_api.c
│       │           │   │   │       ├── __ufunc_api.h
│       │           │   │   │       ├── _neighborhood_iterator_imp.h
│       │           │   │   │       ├── _numpyconfig.h
│       │           │   │   │       ├── _public_dtype_api_table.h
│       │           │   │   │       ├── arrayobject.h
│       │           │   │   │       ├── arrayscalars.h
│       │           │   │   │       ├── dtype_api.h
│       │           │   │   │       ├── halffloat.h
│       │           │   │   │       ├── ndarrayobject.h
│       │           │   │   │       ├── ndarraytypes.h
│       │           │   │   │       ├── npy_1_7_deprecated_api.h
│       │           │   │   │       ├── npy_2_compat.h
│       │           │   │   │       ├── npy_2_complexcompat.h
│       │           │   │   │       ├── npy_3kcompat.h
│       │           │   │   │       ├── npy_common.h
│       │           │   │   │       ├── npy_cpu.h
│       │           │   │   │       ├── npy_endian.h
│       │           │   │   │       ├── npy_math.h
│       │           │   │   │       ├── npy_no_deprecated_api.h
│       │           │   │   │       ├── npy_os.h
│       │           │   │   │       ├── numpyconfig.h
│       │           │   │   │       ├── random
│       │           │   │   │       │   ├── LICENSE.txt
│       │           │   │   │       │   ├── bitgen.h
│       │           │   │   │       │   ├── distributions.h
│       │           │   │   │       │   └── libdivide.h
│       │           │   │   │       ├── ufuncobject.h
│       │           │   │   │       └── utils.h
│       │           │   │   ├── lib
│       │           │   │   │   ├── libnpymath.a
│       │           │   │   │   └── pkgconfig
│       │           │   │   │       └── numpy.pc
│       │           │   │   ├── memmap.py
│       │           │   │   ├── memmap.pyi
│       │           │   │   ├── multiarray.py
│       │           │   │   ├── multiarray.pyi
│       │           │   │   ├── numeric.py
│       │           │   │   ├── numeric.pyi
│       │           │   │   ├── numerictypes.py
│       │           │   │   ├── numerictypes.pyi
│       │           │   │   ├── overrides.py
│       │           │   │   ├── printoptions.py
│       │           │   │   ├── records.py
│       │           │   │   ├── records.pyi
│       │           │   │   ├── shape_base.py
│       │           │   │   ├── shape_base.pyi
│       │           │   │   ├── strings.py
│       │           │   │   ├── strings.pyi
│       │           │   │   ├── tests
│       │           │   │   │   ├── _locales.py
│       │           │   │   │   ├── _natype.py
│       │           │   │   │   ├── data
│       │           │   │   │   │   ├── astype_copy.pkl
│       │           │   │   │   │   ├── generate_umath_validation_data.cpp
│       │           │   │   │   │   ├── recarray_from_file.fits
│       │           │   │   │   │   ├── umath-validation-set-README.txt
│       │           │   │   │   │   ├── umath-validation-set-arccos.csv
│       │           │   │   │   │   ├── umath-validation-set-arccosh.csv
│       │           │   │   │   │   ├── umath-validation-set-arcsin.csv
│       │           │   │   │   │   ├── umath-validation-set-arcsinh.csv
│       │           │   │   │   │   ├── umath-validation-set-arctan.csv
│       │           │   │   │   │   ├── umath-validation-set-arctanh.csv
│       │           │   │   │   │   ├── umath-validation-set-cbrt.csv
│       │           │   │   │   │   ├── umath-validation-set-cos.csv
│       │           │   │   │   │   ├── umath-validation-set-cosh.csv
│       │           │   │   │   │   ├── umath-validation-set-exp.csv
│       │           │   │   │   │   ├── umath-validation-set-exp2.csv
│       │           │   │   │   │   ├── umath-validation-set-expm1.csv
│       │           │   │   │   │   ├── umath-validation-set-log.csv
│       │           │   │   │   │   ├── umath-validation-set-log10.csv
│       │           │   │   │   │   ├── umath-validation-set-log1p.csv
│       │           │   │   │   │   ├── umath-validation-set-log2.csv
│       │           │   │   │   │   ├── umath-validation-set-sin.csv
│       │           │   │   │   │   ├── umath-validation-set-sinh.csv
│       │           │   │   │   │   ├── umath-validation-set-tan.csv
│       │           │   │   │   │   └── umath-validation-set-tanh.csv
│       │           │   │   │   ├── examples
│       │           │   │   │   │   ├── cython
│       │           │   │   │   │   │   ├── checks.pyx
│       │           │   │   │   │   │   ├── meson.build
│       │           │   │   │   │   │   └── setup.py
│       │           │   │   │   │   └── limited_api
│       │           │   │   │   │       ├── limited_api1.c
│       │           │   │   │   │       ├── limited_api2.pyx
│       │           │   │   │   │       ├── limited_api_latest.c
│       │           │   │   │   │       ├── meson.build
│       │           │   │   │   │       └── setup.py
│       │           │   │   │   ├── test__exceptions.py
│       │           │   │   │   ├── test_abc.py
│       │           │   │   │   ├── test_api.py
│       │           │   │   │   ├── test_argparse.py
│       │           │   │   │   ├── test_array_api_info.py
│       │           │   │   │   ├── test_array_coercion.py
│       │           │   │   │   ├── test_array_interface.py
│       │           │   │   │   ├── test_arraymethod.py
│       │           │   │   │   ├── test_arrayobject.py
│       │           │   │   │   ├── test_arrayprint.py
│       │           │   │   │   ├── test_casting_floatingpoint_errors.py
│       │           │   │   │   ├── test_casting_unittests.py
│       │           │   │   │   ├── test_conversion_utils.py
│       │           │   │   │   ├── test_cpu_dispatcher.py
│       │           │   │   │   ├── test_cpu_features.py
│       │           │   │   │   ├── test_custom_dtypes.py
│       │           │   │   │   ├── test_cython.py
│       │           │   │   │   ├── test_datetime.py
│       │           │   │   │   ├── test_defchararray.py
│       │           │   │   │   ├── test_deprecations.py
│       │           │   │   │   ├── test_dlpack.py
│       │           │   │   │   ├── test_dtype.py
│       │           │   │   │   ├── test_einsum.py
│       │           │   │   │   ├── test_errstate.py
│       │           │   │   │   ├── test_extint128.py
│       │           │   │   │   ├── test_function_base.py
│       │           │   │   │   ├── test_getlimits.py
│       │           │   │   │   ├── test_half.py
│       │           │   │   │   ├── test_hashtable.py
│       │           │   │   │   ├── test_indexerrors.py
│       │           │   │   │   ├── test_indexing.py
│       │           │   │   │   ├── test_item_selection.py
│       │           │   │   │   ├── test_limited_api.py
│       │           │   │   │   ├── test_longdouble.py
│       │           │   │   │   ├── test_machar.py
│       │           │   │   │   ├── test_mem_overlap.py
│       │           │   │   │   ├── test_mem_policy.py
│       │           │   │   │   ├── test_memmap.py
│       │           │   │   │   ├── test_multiarray.py
│       │           │   │   │   ├── test_multithreading.py
│       │           │   │   │   ├── test_nditer.py
│       │           │   │   │   ├── test_nep50_promotions.py
│       │           │   │   │   ├── test_numeric.py
│       │           │   │   │   ├── test_numerictypes.py
│       │           │   │   │   ├── test_overrides.py
│       │           │   │   │   ├── test_print.py
│       │           │   │   │   ├── test_protocols.py
│       │           │   │   │   ├── test_records.py
│       │           │   │   │   ├── test_regression.py
│       │           │   │   │   ├── test_scalar_ctors.py
│       │           │   │   │   ├── test_scalar_methods.py
│       │           │   │   │   ├── test_scalarbuffer.py
│       │           │   │   │   ├── test_scalarinherit.py
│       │           │   │   │   ├── test_scalarmath.py
│       │           │   │   │   ├── test_scalarprint.py
│       │           │   │   │   ├── test_shape_base.py
│       │           │   │   │   ├── test_simd.py
│       │           │   │   │   ├── test_simd_module.py
│       │           │   │   │   ├── test_stringdtype.py
│       │           │   │   │   ├── test_strings.py
│       │           │   │   │   ├── test_ufunc.py
│       │           │   │   │   ├── test_umath.py
│       │           │   │   │   ├── test_umath_accuracy.py
│       │           │   │   │   ├── test_umath_complex.py
│       │           │   │   │   └── test_unicode.py
│       │           │   │   └── umath.py
│       │           │   ├── _distributor_init.py
│       │           │   ├── _distributor_init.pyi
│       │           │   ├── _expired_attrs_2_0.py
│       │           │   ├── _expired_attrs_2_0.pyi
│       │           │   ├── _globals.py
│       │           │   ├── _globals.pyi
│       │           │   ├── _pyinstaller
│       │           │   │   ├── __init__.py
│       │           │   │   ├── hook-numpy.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── pyinstaller-smoke.py
│       │           │   │       └── test_pyinstaller.py
│       │           │   ├── _pytesttester.py
│       │           │   ├── _pytesttester.pyi
│       │           │   ├── _typing
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _add_docstring.py
│       │           │   │   ├── _array_like.py
│       │           │   │   ├── _callable.pyi
│       │           │   │   ├── _char_codes.py
│       │           │   │   ├── _dtype_like.py
│       │           │   │   ├── _extended_precision.py
│       │           │   │   ├── _nbit.py
│       │           │   │   ├── _nbit_base.py
│       │           │   │   ├── _nested_sequence.py
│       │           │   │   ├── _scalars.py
│       │           │   │   ├── _shape.py
│       │           │   │   ├── _ufunc.py
│       │           │   │   └── _ufunc.pyi
│       │           │   ├── _utils
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _convertions.py
│       │           │   │   ├── _inspect.py
│       │           │   │   └── _pep440.py
│       │           │   ├── char
│       │           │   │   ├── __init__.py
│       │           │   │   └── __init__.pyi
│       │           │   ├── compat
│       │           │   │   ├── __init__.py
│       │           │   │   ├── py3k.py
│       │           │   │   └── tests
│       │           │   │       └── __init__.py
│       │           │   ├── conftest.py
│       │           │   ├── core
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __init__.pyi
│       │           │   │   ├── _dtype.py
│       │           │   │   ├── _dtype_ctypes.py
│       │           │   │   ├── _internal.py
│       │           │   │   ├── _multiarray_umath.py
│       │           │   │   ├── _utils.py
│       │           │   │   ├── arrayprint.py
│       │           │   │   ├── defchararray.py
│       │           │   │   ├── einsumfunc.py
│       │           │   │   ├── fromnumeric.py
│       │           │   │   ├── function_base.py
│       │           │   │   ├── getlimits.py
│       │           │   │   ├── multiarray.py
│       │           │   │   ├── numeric.py
│       │           │   │   ├── numerictypes.py
│       │           │   │   ├── overrides.py
│       │           │   │   ├── records.py
│       │           │   │   ├── shape_base.py
│       │           │   │   └── umath.py
│       │           │   ├── ctypeslib.py
│       │           │   ├── ctypeslib.pyi
│       │           │   ├── doc
│       │           │   │   └── ufuncs.py
│       │           │   ├── dtypes.py
│       │           │   ├── dtypes.pyi
│       │           │   ├── exceptions.py
│       │           │   ├── exceptions.pyi
│       │           │   ├── f2py
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __init__.pyi
│       │           │   │   ├── __main__.py
│       │           │   │   ├── __version__.py
│       │           │   │   ├── _backends
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _backend.py
│       │           │   │   │   ├── _distutils.py
│       │           │   │   │   ├── _meson.py
│       │           │   │   │   └── meson.build.template
│       │           │   │   ├── _isocbind.py
│       │           │   │   ├── _src_pyf.py
│       │           │   │   ├── auxfuncs.py
│       │           │   │   ├── capi_maps.py
│       │           │   │   ├── cb_rules.py
│       │           │   │   ├── cfuncs.py
│       │           │   │   ├── common_rules.py
│       │           │   │   ├── crackfortran.py
│       │           │   │   ├── diagnose.py
│       │           │   │   ├── f2py2e.py
│       │           │   │   ├── f90mod_rules.py
│       │           │   │   ├── func2subr.py
│       │           │   │   ├── rules.py
│       │           │   │   ├── src
│       │           │   │   │   ├── fortranobject.c
│       │           │   │   │   └── fortranobject.h
│       │           │   │   ├── symbolic.py
│       │           │   │   ├── tests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── src
│       │           │   │   │   │   ├── abstract_interface
│       │           │   │   │   │   │   ├── foo.f90
│       │           │   │   │   │   │   └── gh18403_mod.f90
│       │           │   │   │   │   ├── array_from_pyobj
│       │           │   │   │   │   │   └── wrapmodule.c
│       │           │   │   │   │   ├── assumed_shape
│       │           │   │   │   │   │   ├── foo_free.f90
│       │           │   │   │   │   │   ├── foo_mod.f90
│       │           │   │   │   │   │   ├── foo_use.f90
│       │           │   │   │   │   │   └── precision.f90
│       │           │   │   │   │   ├── block_docstring
│       │           │   │   │   │   │   └── foo.f
│       │           │   │   │   │   ├── callback
│       │           │   │   │   │   │   ├── foo.f
│       │           │   │   │   │   │   ├── gh17797.f90
│       │           │   │   │   │   │   ├── gh18335.f90
│       │           │   │   │   │   │   ├── gh25211.f
│       │           │   │   │   │   │   ├── gh25211.pyf
│       │           │   │   │   │   │   └── gh26681.f90
│       │           │   │   │   │   ├── cli
│       │           │   │   │   │   │   ├── gh_22819.pyf
│       │           │   │   │   │   │   ├── hi77.f
│       │           │   │   │   │   │   └── hiworld.f90
│       │           │   │   │   │   ├── common
│       │           │   │   │   │   │   ├── block.f
│       │           │   │   │   │   │   └── gh19161.f90
│       │           │   │   │   │   ├── crackfortran
│       │           │   │   │   │   │   ├── accesstype.f90
│       │           │   │   │   │   │   ├── data_common.f
│       │           │   │   │   │   │   ├── data_multiplier.f
│       │           │   │   │   │   │   ├── data_stmts.f90
│       │           │   │   │   │   │   ├── data_with_comments.f
│       │           │   │   │   │   │   ├── foo_deps.f90
│       │           │   │   │   │   │   ├── gh15035.f
│       │           │   │   │   │   │   ├── gh17859.f
│       │           │   │   │   │   │   ├── gh22648.pyf
│       │           │   │   │   │   │   ├── gh23533.f
│       │           │   │   │   │   │   ├── gh23598.f90
│       │           │   │   │   │   │   ├── gh23598Warn.f90
│       │           │   │   │   │   │   ├── gh23879.f90
│       │           │   │   │   │   │   ├── gh27697.f90
│       │           │   │   │   │   │   ├── gh2848.f90
│       │           │   │   │   │   │   ├── operators.f90
│       │           │   │   │   │   │   ├── privatemod.f90
│       │           │   │   │   │   │   ├── publicmod.f90
│       │           │   │   │   │   │   ├── pubprivmod.f90
│       │           │   │   │   │   │   └── unicode_comment.f90
│       │           │   │   │   │   ├── f2cmap
│       │           │   │   │   │   │   └── isoFortranEnvMap.f90
│       │           │   │   │   │   ├── isocintrin
│       │           │   │   │   │   │   └── isoCtests.f90
│       │           │   │   │   │   ├── kind
│       │           │   │   │   │   │   └── foo.f90
│       │           │   │   │   │   ├── mixed
│       │           │   │   │   │   │   ├── foo.f
│       │           │   │   │   │   │   ├── foo_fixed.f90
│       │           │   │   │   │   │   └── foo_free.f90
│       │           │   │   │   │   ├── modules
│       │           │   │   │   │   │   ├── gh25337
│       │           │   │   │   │   │   │   ├── data.f90
│       │           │   │   │   │   │   │   └── use_data.f90
│       │           │   │   │   │   │   ├── gh26920
│       │           │   │   │   │   │   │   ├── two_mods_with_no_public_entities.f90
│       │           │   │   │   │   │   │   └── two_mods_with_one_public_routine.f90
│       │           │   │   │   │   │   ├── module_data_docstring.f90
│       │           │   │   │   │   │   └── use_modules.f90
│       │           │   │   │   │   ├── negative_bounds
│       │           │   │   │   │   │   └── issue_20853.f90
│       │           │   │   │   │   ├── parameter
│       │           │   │   │   │   │   ├── constant_array.f90
│       │           │   │   │   │   │   ├── constant_both.f90
│       │           │   │   │   │   │   ├── constant_compound.f90
│       │           │   │   │   │   │   ├── constant_integer.f90
│       │           │   │   │   │   │   ├── constant_non_compound.f90
│       │           │   │   │   │   │   └── constant_real.f90
│       │           │   │   │   │   ├── quoted_character
│       │           │   │   │   │   │   └── foo.f
│       │           │   │   │   │   ├── regression
│       │           │   │   │   │   │   ├── AB.inc
│       │           │   │   │   │   │   ├── assignOnlyModule.f90
│       │           │   │   │   │   │   ├── datonly.f90
│       │           │   │   │   │   │   ├── f77comments.f
│       │           │   │   │   │   │   ├── f77fixedform.f95
│       │           │   │   │   │   │   ├── f90continuation.f90
│       │           │   │   │   │   │   ├── incfile.f90
│       │           │   │   │   │   │   ├── inout.f90
│       │           │   │   │   │   │   └── lower_f2py_fortran.f90
│       │           │   │   │   │   ├── return_character
│       │           │   │   │   │   │   ├── foo77.f
│       │           │   │   │   │   │   └── foo90.f90
│       │           │   │   │   │   ├── return_complex
│       │           │   │   │   │   │   ├── foo77.f
│       │           │   │   │   │   │   └── foo90.f90
│       │           │   │   │   │   ├── return_integer
│       │           │   │   │   │   │   ├── foo77.f
│       │           │   │   │   │   │   └── foo90.f90
│       │           │   │   │   │   ├── return_logical
│       │           │   │   │   │   │   ├── foo77.f
│       │           │   │   │   │   │   └── foo90.f90
│       │           │   │   │   │   ├── return_real
│       │           │   │   │   │   │   ├── foo77.f
│       │           │   │   │   │   │   └── foo90.f90
│       │           │   │   │   │   ├── routines
│       │           │   │   │   │   │   ├── funcfortranname.f
│       │           │   │   │   │   │   ├── funcfortranname.pyf
│       │           │   │   │   │   │   ├── subrout.f
│       │           │   │   │   │   │   └── subrout.pyf
│       │           │   │   │   │   ├── size
│       │           │   │   │   │   │   └── foo.f90
│       │           │   │   │   │   ├── string
│       │           │   │   │   │   │   ├── char.f90
│       │           │   │   │   │   │   ├── fixed_string.f90
│       │           │   │   │   │   │   ├── gh24008.f
│       │           │   │   │   │   │   ├── gh24662.f90
│       │           │   │   │   │   │   ├── gh25286.f90
│       │           │   │   │   │   │   ├── gh25286.pyf
│       │           │   │   │   │   │   ├── gh25286_bc.pyf
│       │           │   │   │   │   │   ├── scalar_string.f90
│       │           │   │   │   │   │   └── string.f
│       │           │   │   │   │   └── value_attrspec
│       │           │   │   │   │       └── gh21665.f90
│       │           │   │   │   ├── test_abstract_interface.py
│       │           │   │   │   ├── test_array_from_pyobj.py
│       │           │   │   │   ├── test_assumed_shape.py
│       │           │   │   │   ├── test_block_docstring.py
│       │           │   │   │   ├── test_callback.py
│       │           │   │   │   ├── test_character.py
│       │           │   │   │   ├── test_common.py
│       │           │   │   │   ├── test_crackfortran.py
│       │           │   │   │   ├── test_data.py
│       │           │   │   │   ├── test_docs.py
│       │           │   │   │   ├── test_f2cmap.py
│       │           │   │   │   ├── test_f2py2e.py
│       │           │   │   │   ├── test_isoc.py
│       │           │   │   │   ├── test_kind.py
│       │           │   │   │   ├── test_mixed.py
│       │           │   │   │   ├── test_modules.py
│       │           │   │   │   ├── test_parameter.py
│       │           │   │   │   ├── test_pyf_src.py
│       │           │   │   │   ├── test_quoted_character.py
│       │           │   │   │   ├── test_regression.py
│       │           │   │   │   ├── test_return_character.py
│       │           │   │   │   ├── test_return_complex.py
│       │           │   │   │   ├── test_return_integer.py
│       │           │   │   │   ├── test_return_logical.py
│       │           │   │   │   ├── test_return_real.py
│       │           │   │   │   ├── test_routines.py
│       │           │   │   │   ├── test_semicolon_split.py
│       │           │   │   │   ├── test_size.py
│       │           │   │   │   ├── test_string.py
│       │           │   │   │   ├── test_symbolic.py
│       │           │   │   │   ├── test_value_attrspec.py
│       │           │   │   │   └── util.py
│       │           │   │   └── use_rules.py
│       │           │   ├── fft
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __init__.pyi
│       │           │   │   ├── _helper.py
│       │           │   │   ├── _helper.pyi
│       │           │   │   ├── _pocketfft.py
│       │           │   │   ├── _pocketfft.pyi
│       │           │   │   ├── _pocketfft_umath.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── helper.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_helper.py
│       │           │   │       └── test_pocketfft.py
│       │           │   ├── lib
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __init__.pyi
│       │           │   │   ├── _array_utils_impl.py
│       │           │   │   ├── _array_utils_impl.pyi
│       │           │   │   ├── _arraypad_impl.py
│       │           │   │   ├── _arraypad_impl.pyi
│       │           │   │   ├── _arraysetops_impl.py
│       │           │   │   ├── _arraysetops_impl.pyi
│       │           │   │   ├── _arrayterator_impl.py
│       │           │   │   ├── _arrayterator_impl.pyi
│       │           │   │   ├── _datasource.py
│       │           │   │   ├── _datasource.pyi
│       │           │   │   ├── _function_base_impl.py
│       │           │   │   ├── _function_base_impl.pyi
│       │           │   │   ├── _histograms_impl.py
│       │           │   │   ├── _histograms_impl.pyi
│       │           │   │   ├── _index_tricks_impl.py
│       │           │   │   ├── _index_tricks_impl.pyi
│       │           │   │   ├── _iotools.py
│       │           │   │   ├── _iotools.pyi
│       │           │   │   ├── _nanfunctions_impl.py
│       │           │   │   ├── _nanfunctions_impl.pyi
│       │           │   │   ├── _npyio_impl.py
│       │           │   │   ├── _npyio_impl.pyi
│       │           │   │   ├── _polynomial_impl.py
│       │           │   │   ├── _polynomial_impl.pyi
│       │           │   │   ├── _scimath_impl.py
│       │           │   │   ├── _scimath_impl.pyi
│       │           │   │   ├── _shape_base_impl.py
│       │           │   │   ├── _shape_base_impl.pyi
│       │           │   │   ├── _stride_tricks_impl.py
│       │           │   │   ├── _stride_tricks_impl.pyi
│       │           │   │   ├── _twodim_base_impl.py
│       │           │   │   ├── _twodim_base_impl.pyi
│       │           │   │   ├── _type_check_impl.py
│       │           │   │   ├── _type_check_impl.pyi
│       │           │   │   ├── _ufunclike_impl.py
│       │           │   │   ├── _ufunclike_impl.pyi
│       │           │   │   ├── _user_array_impl.py
│       │           │   │   ├── _user_array_impl.pyi
│       │           │   │   ├── _utils_impl.py
│       │           │   │   ├── _utils_impl.pyi
│       │           │   │   ├── _version.py
│       │           │   │   ├── _version.pyi
│       │           │   │   ├── array_utils.py
│       │           │   │   ├── array_utils.pyi
│       │           │   │   ├── format.py
│       │           │   │   ├── format.pyi
│       │           │   │   ├── introspect.py
│       │           │   │   ├── introspect.pyi
│       │           │   │   ├── mixins.py
│       │           │   │   ├── mixins.pyi
│       │           │   │   ├── npyio.py
│       │           │   │   ├── npyio.pyi
│       │           │   │   ├── recfunctions.py
│       │           │   │   ├── recfunctions.pyi
│       │           │   │   ├── scimath.py
│       │           │   │   ├── scimath.pyi
│       │           │   │   ├── stride_tricks.py
│       │           │   │   ├── stride_tricks.pyi
│       │           │   │   ├── tests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── data
│       │           │   │   │   │   ├── py2-np0-objarr.npy
│       │           │   │   │   │   ├── py2-objarr.npy
│       │           │   │   │   │   ├── py2-objarr.npz
│       │           │   │   │   │   ├── py3-objarr.npy
│       │           │   │   │   │   ├── py3-objarr.npz
│       │           │   │   │   │   ├── python3.npy
│       │           │   │   │   │   └── win64python2.npy
│       │           │   │   │   ├── test__datasource.py
│       │           │   │   │   ├── test__iotools.py
│       │           │   │   │   ├── test__version.py
│       │           │   │   │   ├── test_array_utils.py
│       │           │   │   │   ├── test_arraypad.py
│       │           │   │   │   ├── test_arraysetops.py
│       │           │   │   │   ├── test_arrayterator.py
│       │           │   │   │   ├── test_format.py
│       │           │   │   │   ├── test_function_base.py
│       │           │   │   │   ├── test_histograms.py
│       │           │   │   │   ├── test_index_tricks.py
│       │           │   │   │   ├── test_io.py
│       │           │   │   │   ├── test_loadtxt.py
│       │           │   │   │   ├── test_mixins.py
│       │           │   │   │   ├── test_nanfunctions.py
│       │           │   │   │   ├── test_packbits.py
│       │           │   │   │   ├── test_polynomial.py
│       │           │   │   │   ├── test_recfunctions.py
│       │           │   │   │   ├── test_regression.py
│       │           │   │   │   ├── test_shape_base.py
│       │           │   │   │   ├── test_stride_tricks.py
│       │           │   │   │   ├── test_twodim_base.py
│       │           │   │   │   ├── test_type_check.py
│       │           │   │   │   ├── test_ufunclike.py
│       │           │   │   │   └── test_utils.py
│       │           │   │   ├── user_array.py
│       │           │   │   └── user_array.pyi
│       │           │   ├── linalg
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __init__.pyi
│       │           │   │   ├── _linalg.py
│       │           │   │   ├── _linalg.pyi
│       │           │   │   ├── _umath_linalg.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── lapack_lite.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── linalg.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_deprecations.py
│       │           │   │       ├── test_linalg.py
│       │           │   │       └── test_regression.py
│       │           │   ├── ma
│       │           │   │   ├── API_CHANGES.txt
│       │           │   │   ├── LICENSE
│       │           │   │   ├── README.rst
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __init__.pyi
│       │           │   │   ├── core.py
│       │           │   │   ├── core.pyi
│       │           │   │   ├── extras.py
│       │           │   │   ├── extras.pyi
│       │           │   │   ├── mrecords.py
│       │           │   │   ├── mrecords.pyi
│       │           │   │   ├── tests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_arrayobject.py
│       │           │   │   │   ├── test_core.py
│       │           │   │   │   ├── test_deprecations.py
│       │           │   │   │   ├── test_extras.py
│       │           │   │   │   ├── test_mrecords.py
│       │           │   │   │   ├── test_old_ma.py
│       │           │   │   │   ├── test_regression.py
│       │           │   │   │   └── test_subclassing.py
│       │           │   │   ├── testutils.py
│       │           │   │   └── timer_comparison.py
│       │           │   ├── matlib.py
│       │           │   ├── matlib.pyi
│       │           │   ├── matrixlib
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __init__.pyi
│       │           │   │   ├── defmatrix.py
│       │           │   │   ├── defmatrix.pyi
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_defmatrix.py
│       │           │   │       ├── test_interaction.py
│       │           │   │       ├── test_masked_matrix.py
│       │           │   │       ├── test_matrix_linalg.py
│       │           │   │       ├── test_multiarray.py
│       │           │   │       ├── test_numeric.py
│       │           │   │       └── test_regression.py
│       │           │   ├── polynomial
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __init__.pyi
│       │           │   │   ├── _polybase.py
│       │           │   │   ├── _polybase.pyi
│       │           │   │   ├── _polytypes.pyi
│       │           │   │   ├── chebyshev.py
│       │           │   │   ├── chebyshev.pyi
│       │           │   │   ├── hermite.py
│       │           │   │   ├── hermite.pyi
│       │           │   │   ├── hermite_e.py
│       │           │   │   ├── hermite_e.pyi
│       │           │   │   ├── laguerre.py
│       │           │   │   ├── laguerre.pyi
│       │           │   │   ├── legendre.py
│       │           │   │   ├── legendre.pyi
│       │           │   │   ├── polynomial.py
│       │           │   │   ├── polynomial.pyi
│       │           │   │   ├── polyutils.py
│       │           │   │   ├── polyutils.pyi
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_chebyshev.py
│       │           │   │       ├── test_classes.py
│       │           │   │       ├── test_hermite.py
│       │           │   │       ├── test_hermite_e.py
│       │           │   │       ├── test_laguerre.py
│       │           │   │       ├── test_legendre.py
│       │           │   │       ├── test_polynomial.py
│       │           │   │       ├── test_polyutils.py
│       │           │   │       ├── test_printing.py
│       │           │   │       └── test_symbol.py
│       │           │   ├── py.typed
│       │           │   ├── random
│       │           │   │   ├── LICENSE.md
│       │           │   │   ├── __init__.pxd
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __init__.pyi
│       │           │   │   ├── _bounded_integers.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _bounded_integers.pxd
│       │           │   │   ├── _common.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _common.pxd
│       │           │   │   ├── _examples
│       │           │   │   │   ├── cffi
│       │           │   │   │   │   ├── extending.py
│       │           │   │   │   │   └── parse.py
│       │           │   │   │   ├── cython
│       │           │   │   │   │   ├── extending.pyx
│       │           │   │   │   │   ├── extending_distributions.pyx
│       │           │   │   │   │   └── meson.build
│       │           │   │   │   └── numba
│       │           │   │   │       ├── extending.py
│       │           │   │   │       └── extending_distributions.py
│       │           │   │   ├── _generator.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _generator.pyi
│       │           │   │   ├── _mt19937.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _mt19937.pyi
│       │           │   │   ├── _pcg64.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _pcg64.pyi
│       │           │   │   ├── _philox.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _philox.pyi
│       │           │   │   ├── _pickle.py
│       │           │   │   ├── _sfc64.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _sfc64.pyi
│       │           │   │   ├── bit_generator.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── bit_generator.pxd
│       │           │   │   ├── bit_generator.pyi
│       │           │   │   ├── c_distributions.pxd
│       │           │   │   ├── lib
│       │           │   │   │   └── libnpyrandom.a
│       │           │   │   ├── mtrand.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── mtrand.pyi
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── data
│       │           │   │       │   ├── __init__.py
│       │           │   │       │   ├── generator_pcg64_np121.pkl.gz
│       │           │   │       │   ├── generator_pcg64_np126.pkl.gz
│       │           │   │       │   ├── mt19937-testset-1.csv
│       │           │   │       │   ├── mt19937-testset-2.csv
│       │           │   │       │   ├── pcg64-testset-1.csv
│       │           │   │       │   ├── pcg64-testset-2.csv
│       │           │   │       │   ├── pcg64dxsm-testset-1.csv
│       │           │   │       │   ├── pcg64dxsm-testset-2.csv
│       │           │   │       │   ├── philox-testset-1.csv
│       │           │   │       │   ├── philox-testset-2.csv
│       │           │   │       │   ├── sfc64-testset-1.csv
│       │           │   │       │   ├── sfc64-testset-2.csv
│       │           │   │       │   └── sfc64_np126.pkl.gz
│       │           │   │       ├── test_direct.py
│       │           │   │       ├── test_extending.py
│       │           │   │       ├── test_generator_mt19937.py
│       │           │   │       ├── test_generator_mt19937_regressions.py
│       │           │   │       ├── test_random.py
│       │           │   │       ├── test_randomstate.py
│       │           │   │       ├── test_randomstate_regression.py
│       │           │   │       ├── test_regression.py
│       │           │   │       ├── test_seed_sequence.py
│       │           │   │       └── test_smoke.py
│       │           │   ├── rec
│       │           │   │   ├── __init__.py
│       │           │   │   └── __init__.pyi
│       │           │   ├── strings
│       │           │   │   ├── __init__.py
│       │           │   │   └── __init__.pyi
│       │           │   ├── testing
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __init__.pyi
│       │           │   │   ├── _private
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── __init__.pyi
│       │           │   │   │   ├── extbuild.py
│       │           │   │   │   ├── extbuild.pyi
│       │           │   │   │   ├── utils.py
│       │           │   │   │   └── utils.pyi
│       │           │   │   ├── overrides.py
│       │           │   │   ├── overrides.pyi
│       │           │   │   ├── print_coercion_tables.py
│       │           │   │   ├── print_coercion_tables.pyi
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       └── test_utils.py
│       │           │   ├── tests
│       │           │   │   ├── __init__.py
│       │           │   │   ├── test__all__.py
│       │           │   │   ├── test_configtool.py
│       │           │   │   ├── test_ctypeslib.py
│       │           │   │   ├── test_lazyloading.py
│       │           │   │   ├── test_matlib.py
│       │           │   │   ├── test_numpy_config.py
│       │           │   │   ├── test_numpy_version.py
│       │           │   │   ├── test_public_api.py
│       │           │   │   ├── test_reloading.py
│       │           │   │   ├── test_scripts.py
│       │           │   │   └── test_warnings.py
│       │           │   ├── typing
│       │           │   │   ├── __init__.py
│       │           │   │   ├── mypy_plugin.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── data
│       │           │   │       │   ├── fail
│       │           │   │       │   │   ├── arithmetic.pyi
│       │           │   │       │   │   ├── array_constructors.pyi
│       │           │   │       │   │   ├── array_like.pyi
│       │           │   │       │   │   ├── array_pad.pyi
│       │           │   │       │   │   ├── arrayprint.pyi
│       │           │   │       │   │   ├── arrayterator.pyi
│       │           │   │       │   │   ├── bitwise_ops.pyi
│       │           │   │       │   │   ├── char.pyi
│       │           │   │       │   │   ├── chararray.pyi
│       │           │   │       │   │   ├── comparisons.pyi
│       │           │   │       │   │   ├── constants.pyi
│       │           │   │       │   │   ├── datasource.pyi
│       │           │   │       │   │   ├── dtype.pyi
│       │           │   │       │   │   ├── einsumfunc.pyi
│       │           │   │       │   │   ├── flatiter.pyi
│       │           │   │       │   │   ├── fromnumeric.pyi
│       │           │   │       │   │   ├── histograms.pyi
│       │           │   │       │   │   ├── index_tricks.pyi
│       │           │   │       │   │   ├── lib_function_base.pyi
│       │           │   │       │   │   ├── lib_polynomial.pyi
│       │           │   │       │   │   ├── lib_utils.pyi
│       │           │   │       │   │   ├── lib_version.pyi
│       │           │   │       │   │   ├── linalg.pyi
│       │           │   │       │   │   ├── memmap.pyi
│       │           │   │       │   │   ├── modules.pyi
│       │           │   │       │   │   ├── multiarray.pyi
│       │           │   │       │   │   ├── ndarray.pyi
│       │           │   │       │   │   ├── ndarray_misc.pyi
│       │           │   │       │   │   ├── nditer.pyi
│       │           │   │       │   │   ├── nested_sequence.pyi
│       │           │   │       │   │   ├── npyio.pyi
│       │           │   │       │   │   ├── numerictypes.pyi
│       │           │   │       │   │   ├── random.pyi
│       │           │   │       │   │   ├── rec.pyi
│       │           │   │       │   │   ├── scalars.pyi
│       │           │   │       │   │   ├── shape.pyi
│       │           │   │       │   │   ├── shape_base.pyi
│       │           │   │       │   │   ├── stride_tricks.pyi
│       │           │   │       │   │   ├── strings.pyi
│       │           │   │       │   │   ├── testing.pyi
│       │           │   │       │   │   ├── twodim_base.pyi
│       │           │   │       │   │   ├── type_check.pyi
│       │           │   │       │   │   ├── ufunc_config.pyi
│       │           │   │       │   │   ├── ufunclike.pyi
│       │           │   │       │   │   ├── ufuncs.pyi
│       │           │   │       │   │   └── warnings_and_errors.pyi
│       │           │   │       │   ├── misc
│       │           │   │       │   │   └── extended_precision.pyi
│       │           │   │       │   ├── pass
│       │           │   │       │   │   ├── arithmetic.py
│       │           │   │       │   │   ├── array_constructors.py
│       │           │   │       │   │   ├── array_like.py
│       │           │   │       │   │   ├── arrayprint.py
│       │           │   │       │   │   ├── arrayterator.py
│       │           │   │       │   │   ├── bitwise_ops.py
│       │           │   │       │   │   ├── comparisons.py
│       │           │   │       │   │   ├── dtype.py
│       │           │   │       │   │   ├── einsumfunc.py
│       │           │   │       │   │   ├── flatiter.py
│       │           │   │       │   │   ├── fromnumeric.py
│       │           │   │       │   │   ├── index_tricks.py
│       │           │   │       │   │   ├── lib_user_array.py
│       │           │   │       │   │   ├── lib_utils.py
│       │           │   │       │   │   ├── lib_version.py
│       │           │   │       │   │   ├── literal.py
│       │           │   │       │   │   ├── ma.py
│       │           │   │       │   │   ├── mod.py
│       │           │   │       │   │   ├── modules.py
│       │           │   │       │   │   ├── multiarray.py
│       │           │   │       │   │   ├── ndarray_conversion.py
│       │           │   │       │   │   ├── ndarray_misc.py
│       │           │   │       │   │   ├── ndarray_shape_manipulation.py
│       │           │   │       │   │   ├── nditer.py
│       │           │   │       │   │   ├── numeric.py
│       │           │   │       │   │   ├── numerictypes.py
│       │           │   │       │   │   ├── random.py
│       │           │   │       │   │   ├── recfunctions.py
│       │           │   │       │   │   ├── scalars.py
│       │           │   │       │   │   ├── shape.py
│       │           │   │       │   │   ├── simple.py
│       │           │   │       │   │   ├── simple_py3.py
│       │           │   │       │   │   ├── ufunc_config.py
│       │           │   │       │   │   ├── ufunclike.py
│       │           │   │       │   │   ├── ufuncs.py
│       │           │   │       │   │   └── warnings_and_errors.py
│       │           │   │       │   └── reveal
│       │           │   │       │       ├── arithmetic.pyi
│       │           │   │       │       ├── array_api_info.pyi
│       │           │   │       │       ├── array_constructors.pyi
│       │           │   │       │       ├── arraypad.pyi
│       │           │   │       │       ├── arrayprint.pyi
│       │           │   │       │       ├── arraysetops.pyi
│       │           │   │       │       ├── arrayterator.pyi
│       │           │   │       │       ├── bitwise_ops.pyi
│       │           │   │       │       ├── char.pyi
│       │           │   │       │       ├── chararray.pyi
│       │           │   │       │       ├── comparisons.pyi
│       │           │   │       │       ├── constants.pyi
│       │           │   │       │       ├── ctypeslib.pyi
│       │           │   │       │       ├── datasource.pyi
│       │           │   │       │       ├── dtype.pyi
│       │           │   │       │       ├── einsumfunc.pyi
│       │           │   │       │       ├── emath.pyi
│       │           │   │       │       ├── fft.pyi
│       │           │   │       │       ├── flatiter.pyi
│       │           │   │       │       ├── fromnumeric.pyi
│       │           │   │       │       ├── getlimits.pyi
│       │           │   │       │       ├── histograms.pyi
│       │           │   │       │       ├── index_tricks.pyi
│       │           │   │       │       ├── lib_function_base.pyi
│       │           │   │       │       ├── lib_polynomial.pyi
│       │           │   │       │       ├── lib_utils.pyi
│       │           │   │       │       ├── lib_version.pyi
│       │           │   │       │       ├── linalg.pyi
│       │           │   │       │       ├── matrix.pyi
│       │           │   │       │       ├── memmap.pyi
│       │           │   │       │       ├── mod.pyi
│       │           │   │       │       ├── modules.pyi
│       │           │   │       │       ├── multiarray.pyi
│       │           │   │       │       ├── nbit_base_example.pyi
│       │           │   │       │       ├── ndarray_assignability.pyi
│       │           │   │       │       ├── ndarray_conversion.pyi
│       │           │   │       │       ├── ndarray_misc.pyi
│       │           │   │       │       ├── ndarray_shape_manipulation.pyi
│       │           │   │       │       ├── nditer.pyi
│       │           │   │       │       ├── nested_sequence.pyi
│       │           │   │       │       ├── npyio.pyi
│       │           │   │       │       ├── numeric.pyi
│       │           │   │       │       ├── numerictypes.pyi
│       │           │   │       │       ├── polynomial_polybase.pyi
│       │           │   │       │       ├── polynomial_polyutils.pyi
│       │           │   │       │       ├── polynomial_series.pyi
│       │           │   │       │       ├── random.pyi
│       │           │   │       │       ├── rec.pyi
│       │           │   │       │       ├── scalars.pyi
│       │           │   │       │       ├── shape.pyi
│       │           │   │       │       ├── shape_base.pyi
│       │           │   │       │       ├── stride_tricks.pyi
│       │           │   │       │       ├── strings.pyi
│       │           │   │       │       ├── testing.pyi
│       │           │   │       │       ├── twodim_base.pyi
│       │           │   │       │       ├── type_check.pyi
│       │           │   │       │       ├── ufunc_config.pyi
│       │           │   │       │       ├── ufunclike.pyi
│       │           │   │       │       ├── ufuncs.pyi
│       │           │   │       │       └── warnings_and_errors.pyi
│       │           │   │       ├── test_isfile.py
│       │           │   │       ├── test_runtime.py
│       │           │   │       └── test_typing.py
│       │           │   ├── version.py
│       │           │   └── version.pyi
│       │           ├── numpy-2.2.3.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE.txt
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── REQUESTED
│       │           │   ├── WHEEL
│       │           │   └── entry_points.txt
│       │           ├── numpy.libs
│       │           │   ├── libgfortran-040039e1-0352e75f.so.5.0.0
│       │           │   ├── libquadmath-96973f99-934c22de.so.0.0.0
│       │           │   └── libscipy_openblas64_-6bb31eeb.so
│       │           ├── packaging
│       │           │   ├── __init__.py
│       │           │   ├── _elffile.py
│       │           │   ├── _manylinux.py
│       │           │   ├── _musllinux.py
│       │           │   ├── _parser.py
│       │           │   ├── _structures.py
│       │           │   ├── _tokenizer.py
│       │           │   ├── licenses
│       │           │   │   ├── __init__.py
│       │           │   │   └── _spdx.py
│       │           │   ├── markers.py
│       │           │   ├── metadata.py
│       │           │   ├── py.typed
│       │           │   ├── pylock.py
│       │           │   ├── requirements.py
│       │           │   ├── specifiers.py
│       │           │   ├── tags.py
│       │           │   ├── utils.py
│       │           │   └── version.py
│       │           ├── packaging-26.0.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── WHEEL
│       │           │   └── licenses
│       │           │       ├── LICENSE
│       │           │       ├── LICENSE.APACHE
│       │           │       └── LICENSE.BSD
│       │           ├── pandas
│       │           │   ├── __init__.py
│       │           │   ├── _config
│       │           │   │   ├── __init__.py
│       │           │   │   ├── config.py
│       │           │   │   ├── dates.py
│       │           │   │   ├── display.py
│       │           │   │   └── localization.py
│       │           │   ├── _libs
│       │           │   │   ├── __init__.py
│       │           │   │   ├── algos.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── algos.pyi
│       │           │   │   ├── arrays.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── arrays.pyi
│       │           │   │   ├── byteswap.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── byteswap.pyi
│       │           │   │   ├── groupby.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── groupby.pyi
│       │           │   │   ├── hashing.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── hashing.pyi
│       │           │   │   ├── hashtable.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── hashtable.pyi
│       │           │   │   ├── index.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── index.pyi
│       │           │   │   ├── indexing.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── indexing.pyi
│       │           │   │   ├── internals.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── internals.pyi
│       │           │   │   ├── interval.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── interval.pyi
│       │           │   │   ├── join.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── join.pyi
│       │           │   │   ├── json.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── json.pyi
│       │           │   │   ├── lib.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── lib.pyi
│       │           │   │   ├── missing.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── missing.pyi
│       │           │   │   ├── ops.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── ops.pyi
│       │           │   │   ├── ops_dispatch.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── ops_dispatch.pyi
│       │           │   │   ├── pandas_datetime.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── pandas_parser.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── parsers.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── parsers.pyi
│       │           │   │   ├── properties.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── properties.pyi
│       │           │   │   ├── reshape.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── reshape.pyi
│       │           │   │   ├── sas.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── sas.pyi
│       │           │   │   ├── sparse.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── sparse.pyi
│       │           │   │   ├── testing.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── testing.pyi
│       │           │   │   ├── tslib.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── tslib.pyi
│       │           │   │   ├── tslibs
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── base.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── ccalendar.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── ccalendar.pyi
│       │           │   │   │   ├── conversion.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── conversion.pyi
│       │           │   │   │   ├── dtypes.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── dtypes.pyi
│       │           │   │   │   ├── fields.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── fields.pyi
│       │           │   │   │   ├── nattype.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── nattype.pyi
│       │           │   │   │   ├── np_datetime.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── np_datetime.pyi
│       │           │   │   │   ├── offsets.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── offsets.pyi
│       │           │   │   │   ├── parsing.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── parsing.pyi
│       │           │   │   │   ├── period.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── period.pyi
│       │           │   │   │   ├── strptime.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── strptime.pyi
│       │           │   │   │   ├── timedeltas.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── timedeltas.pyi
│       │           │   │   │   ├── timestamps.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── timestamps.pyi
│       │           │   │   │   ├── timezones.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── timezones.pyi
│       │           │   │   │   ├── tzconversion.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── tzconversion.pyi
│       │           │   │   │   ├── vectorized.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   └── vectorized.pyi
│       │           │   │   ├── window
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── aggregations.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── aggregations.pyi
│       │           │   │   │   ├── indexers.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   └── indexers.pyi
│       │           │   │   ├── writers.cpython-312-x86_64-linux-gnu.so
│       │           │   │   └── writers.pyi
│       │           │   ├── _testing
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _hypothesis.py
│       │           │   │   ├── _io.py
│       │           │   │   ├── _warnings.py
│       │           │   │   ├── asserters.py
│       │           │   │   ├── compat.py
│       │           │   │   └── contexts.py
│       │           │   ├── _typing.py
│       │           │   ├── _version.py
│       │           │   ├── _version_meson.py
│       │           │   ├── api
│       │           │   │   ├── __init__.py
│       │           │   │   ├── extensions
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── indexers
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── interchange
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── types
│       │           │   │   │   └── __init__.py
│       │           │   │   └── typing
│       │           │   │       └── __init__.py
│       │           │   ├── arrays
│       │           │   │   └── __init__.py
│       │           │   ├── compat
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _constants.py
│       │           │   │   ├── _optional.py
│       │           │   │   ├── compressors.py
│       │           │   │   ├── numpy
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   └── function.py
│       │           │   │   ├── pickle_compat.py
│       │           │   │   └── pyarrow.py
│       │           │   ├── conftest.py
│       │           │   ├── core
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _numba
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── executor.py
│       │           │   │   │   ├── extensions.py
│       │           │   │   │   └── kernels
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── mean_.py
│       │           │   │   │       ├── min_max_.py
│       │           │   │   │       ├── shared.py
│       │           │   │   │       ├── sum_.py
│       │           │   │   │       └── var_.py
│       │           │   │   ├── accessor.py
│       │           │   │   ├── algorithms.py
│       │           │   │   ├── api.py
│       │           │   │   ├── apply.py
│       │           │   │   ├── array_algos
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── datetimelike_accumulations.py
│       │           │   │   │   ├── masked_accumulations.py
│       │           │   │   │   ├── masked_reductions.py
│       │           │   │   │   ├── putmask.py
│       │           │   │   │   ├── quantile.py
│       │           │   │   │   ├── replace.py
│       │           │   │   │   ├── take.py
│       │           │   │   │   └── transforms.py
│       │           │   │   ├── arraylike.py
│       │           │   │   ├── arrays
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _arrow_string_mixins.py
│       │           │   │   │   ├── _mixins.py
│       │           │   │   │   ├── _ranges.py
│       │           │   │   │   ├── _utils.py
│       │           │   │   │   ├── arrow
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _arrow_utils.py
│       │           │   │   │   │   ├── accessors.py
│       │           │   │   │   │   ├── array.py
│       │           │   │   │   │   └── extension_types.py
│       │           │   │   │   ├── base.py
│       │           │   │   │   ├── boolean.py
│       │           │   │   │   ├── categorical.py
│       │           │   │   │   ├── datetimelike.py
│       │           │   │   │   ├── datetimes.py
│       │           │   │   │   ├── floating.py
│       │           │   │   │   ├── integer.py
│       │           │   │   │   ├── interval.py
│       │           │   │   │   ├── masked.py
│       │           │   │   │   ├── numeric.py
│       │           │   │   │   ├── numpy_.py
│       │           │   │   │   ├── period.py
│       │           │   │   │   ├── sparse
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── accessor.py
│       │           │   │   │   │   ├── array.py
│       │           │   │   │   │   └── scipy_sparse.py
│       │           │   │   │   ├── string_.py
│       │           │   │   │   ├── string_arrow.py
│       │           │   │   │   └── timedeltas.py
│       │           │   │   ├── base.py
│       │           │   │   ├── common.py
│       │           │   │   ├── computation
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── align.py
│       │           │   │   │   ├── api.py
│       │           │   │   │   ├── check.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── engines.py
│       │           │   │   │   ├── eval.py
│       │           │   │   │   ├── expr.py
│       │           │   │   │   ├── expressions.py
│       │           │   │   │   ├── ops.py
│       │           │   │   │   ├── parsing.py
│       │           │   │   │   ├── pytables.py
│       │           │   │   │   └── scope.py
│       │           │   │   ├── config_init.py
│       │           │   │   ├── construction.py
│       │           │   │   ├── dtypes
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── api.py
│       │           │   │   │   ├── astype.py
│       │           │   │   │   ├── base.py
│       │           │   │   │   ├── cast.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── concat.py
│       │           │   │   │   ├── dtypes.py
│       │           │   │   │   ├── generic.py
│       │           │   │   │   ├── inference.py
│       │           │   │   │   └── missing.py
│       │           │   │   ├── flags.py
│       │           │   │   ├── frame.py
│       │           │   │   ├── generic.py
│       │           │   │   ├── groupby
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── base.py
│       │           │   │   │   ├── categorical.py
│       │           │   │   │   ├── generic.py
│       │           │   │   │   ├── groupby.py
│       │           │   │   │   ├── grouper.py
│       │           │   │   │   ├── indexing.py
│       │           │   │   │   ├── numba_.py
│       │           │   │   │   └── ops.py
│       │           │   │   ├── indexers
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── objects.py
│       │           │   │   │   └── utils.py
│       │           │   │   ├── indexes
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── accessors.py
│       │           │   │   │   ├── api.py
│       │           │   │   │   ├── base.py
│       │           │   │   │   ├── category.py
│       │           │   │   │   ├── datetimelike.py
│       │           │   │   │   ├── datetimes.py
│       │           │   │   │   ├── extension.py
│       │           │   │   │   ├── frozen.py
│       │           │   │   │   ├── interval.py
│       │           │   │   │   ├── multi.py
│       │           │   │   │   ├── period.py
│       │           │   │   │   ├── range.py
│       │           │   │   │   └── timedeltas.py
│       │           │   │   ├── indexing.py
│       │           │   │   ├── interchange
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── buffer.py
│       │           │   │   │   ├── column.py
│       │           │   │   │   ├── dataframe.py
│       │           │   │   │   ├── dataframe_protocol.py
│       │           │   │   │   ├── from_dataframe.py
│       │           │   │   │   └── utils.py
│       │           │   │   ├── internals
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── api.py
│       │           │   │   │   ├── array_manager.py
│       │           │   │   │   ├── base.py
│       │           │   │   │   ├── blocks.py
│       │           │   │   │   ├── concat.py
│       │           │   │   │   ├── construction.py
│       │           │   │   │   ├── managers.py
│       │           │   │   │   └── ops.py
│       │           │   │   ├── methods
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── describe.py
│       │           │   │   │   ├── selectn.py
│       │           │   │   │   └── to_dict.py
│       │           │   │   ├── missing.py
│       │           │   │   ├── nanops.py
│       │           │   │   ├── ops
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── array_ops.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── dispatch.py
│       │           │   │   │   ├── docstrings.py
│       │           │   │   │   ├── invalid.py
│       │           │   │   │   ├── mask_ops.py
│       │           │   │   │   └── missing.py
│       │           │   │   ├── resample.py
│       │           │   │   ├── reshape
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── api.py
│       │           │   │   │   ├── concat.py
│       │           │   │   │   ├── encoding.py
│       │           │   │   │   ├── melt.py
│       │           │   │   │   ├── merge.py
│       │           │   │   │   ├── pivot.py
│       │           │   │   │   ├── reshape.py
│       │           │   │   │   ├── tile.py
│       │           │   │   │   └── util.py
│       │           │   │   ├── roperator.py
│       │           │   │   ├── sample.py
│       │           │   │   ├── series.py
│       │           │   │   ├── shared_docs.py
│       │           │   │   ├── sorting.py
│       │           │   │   ├── sparse
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   └── api.py
│       │           │   │   ├── strings
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── accessor.py
│       │           │   │   │   ├── base.py
│       │           │   │   │   └── object_array.py
│       │           │   │   ├── tools
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── datetimes.py
│       │           │   │   │   ├── numeric.py
│       │           │   │   │   ├── timedeltas.py
│       │           │   │   │   └── times.py
│       │           │   │   ├── util
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── hashing.py
│       │           │   │   │   └── numba_.py
│       │           │   │   └── window
│       │           │   │       ├── __init__.py
│       │           │   │       ├── common.py
│       │           │   │       ├── doc.py
│       │           │   │       ├── ewm.py
│       │           │   │       ├── expanding.py
│       │           │   │       ├── numba_.py
│       │           │   │       ├── online.py
│       │           │   │       └── rolling.py
│       │           │   ├── errors
│       │           │   │   └── __init__.py
│       │           │   ├── io
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _util.py
│       │           │   │   ├── api.py
│       │           │   │   ├── clipboard
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── clipboards.py
│       │           │   │   ├── common.py
│       │           │   │   ├── excel
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _base.py
│       │           │   │   │   ├── _calamine.py
│       │           │   │   │   ├── _odfreader.py
│       │           │   │   │   ├── _odswriter.py
│       │           │   │   │   ├── _openpyxl.py
│       │           │   │   │   ├── _pyxlsb.py
│       │           │   │   │   ├── _util.py
│       │           │   │   │   ├── _xlrd.py
│       │           │   │   │   └── _xlsxwriter.py
│       │           │   │   ├── feather_format.py
│       │           │   │   ├── formats
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _color_data.py
│       │           │   │   │   ├── console.py
│       │           │   │   │   ├── css.py
│       │           │   │   │   ├── csvs.py
│       │           │   │   │   ├── excel.py
│       │           │   │   │   ├── format.py
│       │           │   │   │   ├── html.py
│       │           │   │   │   ├── info.py
│       │           │   │   │   ├── printing.py
│       │           │   │   │   ├── string.py
│       │           │   │   │   ├── style.py
│       │           │   │   │   ├── style_render.py
│       │           │   │   │   ├── templates
│       │           │   │   │   │   ├── html.tpl
│       │           │   │   │   │   ├── html_style.tpl
│       │           │   │   │   │   ├── html_table.tpl
│       │           │   │   │   │   ├── latex.tpl
│       │           │   │   │   │   ├── latex_longtable.tpl
│       │           │   │   │   │   ├── latex_table.tpl
│       │           │   │   │   │   └── string.tpl
│       │           │   │   │   └── xml.py
│       │           │   │   ├── gbq.py
│       │           │   │   ├── html.py
│       │           │   │   ├── json
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _json.py
│       │           │   │   │   ├── _normalize.py
│       │           │   │   │   └── _table_schema.py
│       │           │   │   ├── orc.py
│       │           │   │   ├── parquet.py
│       │           │   │   ├── parsers
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── arrow_parser_wrapper.py
│       │           │   │   │   ├── base_parser.py
│       │           │   │   │   ├── c_parser_wrapper.py
│       │           │   │   │   ├── python_parser.py
│       │           │   │   │   └── readers.py
│       │           │   │   ├── pickle.py
│       │           │   │   ├── pytables.py
│       │           │   │   ├── sas
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── sas7bdat.py
│       │           │   │   │   ├── sas_constants.py
│       │           │   │   │   ├── sas_xport.py
│       │           │   │   │   └── sasreader.py
│       │           │   │   ├── spss.py
│       │           │   │   ├── sql.py
│       │           │   │   ├── stata.py
│       │           │   │   └── xml.py
│       │           │   ├── plotting
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _core.py
│       │           │   │   ├── _matplotlib
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── boxplot.py
│       │           │   │   │   ├── converter.py
│       │           │   │   │   ├── core.py
│       │           │   │   │   ├── groupby.py
│       │           │   │   │   ├── hist.py
│       │           │   │   │   ├── misc.py
│       │           │   │   │   ├── style.py
│       │           │   │   │   ├── timeseries.py
│       │           │   │   │   └── tools.py
│       │           │   │   └── _misc.py
│       │           │   ├── pyproject.toml
│       │           │   ├── testing.py
│       │           │   ├── tests
│       │           │   │   ├── __init__.py
│       │           │   │   ├── api
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_api.py
│       │           │   │   │   └── test_types.py
│       │           │   │   ├── apply
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── test_frame_apply.py
│       │           │   │   │   ├── test_frame_apply_relabeling.py
│       │           │   │   │   ├── test_frame_transform.py
│       │           │   │   │   ├── test_invalid_arg.py
│       │           │   │   │   ├── test_numba.py
│       │           │   │   │   ├── test_series_apply.py
│       │           │   │   │   ├── test_series_apply_relabeling.py
│       │           │   │   │   ├── test_series_transform.py
│       │           │   │   │   └── test_str.py
│       │           │   │   ├── arithmetic
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── conftest.py
│       │           │   │   │   ├── test_array_ops.py
│       │           │   │   │   ├── test_categorical.py
│       │           │   │   │   ├── test_datetime64.py
│       │           │   │   │   ├── test_interval.py
│       │           │   │   │   ├── test_numeric.py
│       │           │   │   │   ├── test_object.py
│       │           │   │   │   ├── test_period.py
│       │           │   │   │   └── test_timedelta64.py
│       │           │   │   ├── arrays
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── boolean
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_arithmetic.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_comparison.py
│       │           │   │   │   │   ├── test_construction.py
│       │           │   │   │   │   ├── test_function.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_logical.py
│       │           │   │   │   │   ├── test_ops.py
│       │           │   │   │   │   ├── test_reduction.py
│       │           │   │   │   │   └── test_repr.py
│       │           │   │   │   ├── categorical
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_algos.py
│       │           │   │   │   │   ├── test_analytics.py
│       │           │   │   │   │   ├── test_api.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_dtypes.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_map.py
│       │           │   │   │   │   ├── test_missing.py
│       │           │   │   │   │   ├── test_operators.py
│       │           │   │   │   │   ├── test_replace.py
│       │           │   │   │   │   ├── test_repr.py
│       │           │   │   │   │   ├── test_sorting.py
│       │           │   │   │   │   ├── test_subclass.py
│       │           │   │   │   │   ├── test_take.py
│       │           │   │   │   │   └── test_warnings.py
│       │           │   │   │   ├── datetimes
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_cumulative.py
│       │           │   │   │   │   └── test_reductions.py
│       │           │   │   │   ├── floating
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── conftest.py
│       │           │   │   │   │   ├── test_arithmetic.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_comparison.py
│       │           │   │   │   │   ├── test_concat.py
│       │           │   │   │   │   ├── test_construction.py
│       │           │   │   │   │   ├── test_contains.py
│       │           │   │   │   │   ├── test_function.py
│       │           │   │   │   │   ├── test_repr.py
│       │           │   │   │   │   └── test_to_numpy.py
│       │           │   │   │   ├── integer
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── conftest.py
│       │           │   │   │   │   ├── test_arithmetic.py
│       │           │   │   │   │   ├── test_comparison.py
│       │           │   │   │   │   ├── test_concat.py
│       │           │   │   │   │   ├── test_construction.py
│       │           │   │   │   │   ├── test_dtypes.py
│       │           │   │   │   │   ├── test_function.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_reduction.py
│       │           │   │   │   │   └── test_repr.py
│       │           │   │   │   ├── interval
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_formats.py
│       │           │   │   │   │   ├── test_interval.py
│       │           │   │   │   │   ├── test_interval_pyarrow.py
│       │           │   │   │   │   └── test_overlaps.py
│       │           │   │   │   ├── masked
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_arithmetic.py
│       │           │   │   │   │   ├── test_arrow_compat.py
│       │           │   │   │   │   ├── test_function.py
│       │           │   │   │   │   └── test_indexing.py
│       │           │   │   │   ├── masked_shared.py
│       │           │   │   │   ├── numpy_
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   └── test_numpy.py
│       │           │   │   │   ├── period
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_arrow_compat.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   └── test_reductions.py
│       │           │   │   │   ├── sparse
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_accessor.py
│       │           │   │   │   │   ├── test_arithmetics.py
│       │           │   │   │   │   ├── test_array.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_combine_concat.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_dtype.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_libsparse.py
│       │           │   │   │   │   ├── test_reductions.py
│       │           │   │   │   │   └── test_unary.py
│       │           │   │   │   ├── string_
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_string.py
│       │           │   │   │   │   └── test_string_arrow.py
│       │           │   │   │   ├── test_array.py
│       │           │   │   │   ├── test_datetimelike.py
│       │           │   │   │   ├── test_datetimes.py
│       │           │   │   │   ├── test_ndarray_backed.py
│       │           │   │   │   ├── test_period.py
│       │           │   │   │   ├── test_timedeltas.py
│       │           │   │   │   └── timedeltas
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── test_constructors.py
│       │           │   │   │       ├── test_cumulative.py
│       │           │   │   │       └── test_reductions.py
│       │           │   │   ├── base
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── test_constructors.py
│       │           │   │   │   ├── test_conversion.py
│       │           │   │   │   ├── test_fillna.py
│       │           │   │   │   ├── test_misc.py
│       │           │   │   │   ├── test_transpose.py
│       │           │   │   │   ├── test_unique.py
│       │           │   │   │   └── test_value_counts.py
│       │           │   │   ├── computation
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_compat.py
│       │           │   │   │   └── test_eval.py
│       │           │   │   ├── config
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_config.py
│       │           │   │   │   └── test_localization.py
│       │           │   │   ├── construction
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   └── test_extract_array.py
│       │           │   │   ├── copy_view
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── index
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_datetimeindex.py
│       │           │   │   │   │   ├── test_index.py
│       │           │   │   │   │   ├── test_periodindex.py
│       │           │   │   │   │   └── test_timedeltaindex.py
│       │           │   │   │   ├── test_array.py
│       │           │   │   │   ├── test_astype.py
│       │           │   │   │   ├── test_chained_assignment_deprecation.py
│       │           │   │   │   ├── test_clip.py
│       │           │   │   │   ├── test_constructors.py
│       │           │   │   │   ├── test_core_functionalities.py
│       │           │   │   │   ├── test_functions.py
│       │           │   │   │   ├── test_indexing.py
│       │           │   │   │   ├── test_internals.py
│       │           │   │   │   ├── test_interp_fillna.py
│       │           │   │   │   ├── test_methods.py
│       │           │   │   │   ├── test_replace.py
│       │           │   │   │   ├── test_setitem.py
│       │           │   │   │   ├── test_util.py
│       │           │   │   │   └── util.py
│       │           │   │   ├── dtypes
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── cast
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_can_hold_element.py
│       │           │   │   │   │   ├── test_construct_from_scalar.py
│       │           │   │   │   │   ├── test_construct_ndarray.py
│       │           │   │   │   │   ├── test_construct_object_arr.py
│       │           │   │   │   │   ├── test_dict_compat.py
│       │           │   │   │   │   ├── test_downcast.py
│       │           │   │   │   │   ├── test_find_common_type.py
│       │           │   │   │   │   ├── test_infer_datetimelike.py
│       │           │   │   │   │   ├── test_infer_dtype.py
│       │           │   │   │   │   ├── test_maybe_box_native.py
│       │           │   │   │   │   └── test_promote.py
│       │           │   │   │   ├── test_common.py
│       │           │   │   │   ├── test_concat.py
│       │           │   │   │   ├── test_dtypes.py
│       │           │   │   │   ├── test_generic.py
│       │           │   │   │   ├── test_inference.py
│       │           │   │   │   └── test_missing.py
│       │           │   │   ├── extension
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── array_with_attr
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── array.py
│       │           │   │   │   │   └── test_array_with_attr.py
│       │           │   │   │   ├── base
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── accumulate.py
│       │           │   │   │   │   ├── base.py
│       │           │   │   │   │   ├── casting.py
│       │           │   │   │   │   ├── constructors.py
│       │           │   │   │   │   ├── dim2.py
│       │           │   │   │   │   ├── dtype.py
│       │           │   │   │   │   ├── getitem.py
│       │           │   │   │   │   ├── groupby.py
│       │           │   │   │   │   ├── index.py
│       │           │   │   │   │   ├── interface.py
│       │           │   │   │   │   ├── io.py
│       │           │   │   │   │   ├── methods.py
│       │           │   │   │   │   ├── missing.py
│       │           │   │   │   │   ├── ops.py
│       │           │   │   │   │   ├── printing.py
│       │           │   │   │   │   ├── reduce.py
│       │           │   │   │   │   ├── reshaping.py
│       │           │   │   │   │   └── setitem.py
│       │           │   │   │   ├── conftest.py
│       │           │   │   │   ├── date
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   └── array.py
│       │           │   │   │   ├── decimal
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── array.py
│       │           │   │   │   │   └── test_decimal.py
│       │           │   │   │   ├── json
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── array.py
│       │           │   │   │   │   └── test_json.py
│       │           │   │   │   ├── list
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── array.py
│       │           │   │   │   │   └── test_list.py
│       │           │   │   │   ├── test_arrow.py
│       │           │   │   │   ├── test_categorical.py
│       │           │   │   │   ├── test_common.py
│       │           │   │   │   ├── test_datetime.py
│       │           │   │   │   ├── test_extension.py
│       │           │   │   │   ├── test_interval.py
│       │           │   │   │   ├── test_masked.py
│       │           │   │   │   ├── test_numpy.py
│       │           │   │   │   ├── test_period.py
│       │           │   │   │   ├── test_sparse.py
│       │           │   │   │   └── test_string.py
│       │           │   │   ├── frame
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── conftest.py
│       │           │   │   │   ├── constructors
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_from_dict.py
│       │           │   │   │   │   └── test_from_records.py
│       │           │   │   │   ├── indexing
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_coercion.py
│       │           │   │   │   │   ├── test_delitem.py
│       │           │   │   │   │   ├── test_get.py
│       │           │   │   │   │   ├── test_get_value.py
│       │           │   │   │   │   ├── test_getitem.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_insert.py
│       │           │   │   │   │   ├── test_mask.py
│       │           │   │   │   │   ├── test_set_value.py
│       │           │   │   │   │   ├── test_setitem.py
│       │           │   │   │   │   ├── test_take.py
│       │           │   │   │   │   ├── test_where.py
│       │           │   │   │   │   └── test_xs.py
│       │           │   │   │   ├── methods
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_add_prefix_suffix.py
│       │           │   │   │   │   ├── test_align.py
│       │           │   │   │   │   ├── test_asfreq.py
│       │           │   │   │   │   ├── test_asof.py
│       │           │   │   │   │   ├── test_assign.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_at_time.py
│       │           │   │   │   │   ├── test_between_time.py
│       │           │   │   │   │   ├── test_clip.py
│       │           │   │   │   │   ├── test_combine.py
│       │           │   │   │   │   ├── test_combine_first.py
│       │           │   │   │   │   ├── test_compare.py
│       │           │   │   │   │   ├── test_convert_dtypes.py
│       │           │   │   │   │   ├── test_copy.py
│       │           │   │   │   │   ├── test_count.py
│       │           │   │   │   │   ├── test_cov_corr.py
│       │           │   │   │   │   ├── test_describe.py
│       │           │   │   │   │   ├── test_diff.py
│       │           │   │   │   │   ├── test_dot.py
│       │           │   │   │   │   ├── test_drop.py
│       │           │   │   │   │   ├── test_drop_duplicates.py
│       │           │   │   │   │   ├── test_droplevel.py
│       │           │   │   │   │   ├── test_dropna.py
│       │           │   │   │   │   ├── test_dtypes.py
│       │           │   │   │   │   ├── test_duplicated.py
│       │           │   │   │   │   ├── test_equals.py
│       │           │   │   │   │   ├── test_explode.py
│       │           │   │   │   │   ├── test_fillna.py
│       │           │   │   │   │   ├── test_filter.py
│       │           │   │   │   │   ├── test_first_and_last.py
│       │           │   │   │   │   ├── test_first_valid_index.py
│       │           │   │   │   │   ├── test_get_numeric_data.py
│       │           │   │   │   │   ├── test_head_tail.py
│       │           │   │   │   │   ├── test_infer_objects.py
│       │           │   │   │   │   ├── test_info.py
│       │           │   │   │   │   ├── test_interpolate.py
│       │           │   │   │   │   ├── test_is_homogeneous_dtype.py
│       │           │   │   │   │   ├── test_isetitem.py
│       │           │   │   │   │   ├── test_isin.py
│       │           │   │   │   │   ├── test_iterrows.py
│       │           │   │   │   │   ├── test_join.py
│       │           │   │   │   │   ├── test_map.py
│       │           │   │   │   │   ├── test_matmul.py
│       │           │   │   │   │   ├── test_nlargest.py
│       │           │   │   │   │   ├── test_pct_change.py
│       │           │   │   │   │   ├── test_pipe.py
│       │           │   │   │   │   ├── test_pop.py
│       │           │   │   │   │   ├── test_quantile.py
│       │           │   │   │   │   ├── test_rank.py
│       │           │   │   │   │   ├── test_reindex.py
│       │           │   │   │   │   ├── test_reindex_like.py
│       │           │   │   │   │   ├── test_rename.py
│       │           │   │   │   │   ├── test_rename_axis.py
│       │           │   │   │   │   ├── test_reorder_levels.py
│       │           │   │   │   │   ├── test_replace.py
│       │           │   │   │   │   ├── test_reset_index.py
│       │           │   │   │   │   ├── test_round.py
│       │           │   │   │   │   ├── test_sample.py
│       │           │   │   │   │   ├── test_select_dtypes.py
│       │           │   │   │   │   ├── test_set_axis.py
│       │           │   │   │   │   ├── test_set_index.py
│       │           │   │   │   │   ├── test_shift.py
│       │           │   │   │   │   ├── test_size.py
│       │           │   │   │   │   ├── test_sort_index.py
│       │           │   │   │   │   ├── test_sort_values.py
│       │           │   │   │   │   ├── test_swapaxes.py
│       │           │   │   │   │   ├── test_swaplevel.py
│       │           │   │   │   │   ├── test_to_csv.py
│       │           │   │   │   │   ├── test_to_dict.py
│       │           │   │   │   │   ├── test_to_dict_of_blocks.py
│       │           │   │   │   │   ├── test_to_numpy.py
│       │           │   │   │   │   ├── test_to_period.py
│       │           │   │   │   │   ├── test_to_records.py
│       │           │   │   │   │   ├── test_to_timestamp.py
│       │           │   │   │   │   ├── test_transpose.py
│       │           │   │   │   │   ├── test_truncate.py
│       │           │   │   │   │   ├── test_tz_convert.py
│       │           │   │   │   │   ├── test_tz_localize.py
│       │           │   │   │   │   ├── test_update.py
│       │           │   │   │   │   ├── test_value_counts.py
│       │           │   │   │   │   └── test_values.py
│       │           │   │   │   ├── test_alter_axes.py
│       │           │   │   │   ├── test_api.py
│       │           │   │   │   ├── test_arithmetic.py
│       │           │   │   │   ├── test_arrow_interface.py
│       │           │   │   │   ├── test_block_internals.py
│       │           │   │   │   ├── test_constructors.py
│       │           │   │   │   ├── test_cumulative.py
│       │           │   │   │   ├── test_iteration.py
│       │           │   │   │   ├── test_logical_ops.py
│       │           │   │   │   ├── test_nonunique_indexes.py
│       │           │   │   │   ├── test_npfuncs.py
│       │           │   │   │   ├── test_query_eval.py
│       │           │   │   │   ├── test_reductions.py
│       │           │   │   │   ├── test_repr.py
│       │           │   │   │   ├── test_stack_unstack.py
│       │           │   │   │   ├── test_subclass.py
│       │           │   │   │   ├── test_ufunc.py
│       │           │   │   │   ├── test_unary.py
│       │           │   │   │   └── test_validate.py
│       │           │   │   ├── generic
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_duplicate_labels.py
│       │           │   │   │   ├── test_finalize.py
│       │           │   │   │   ├── test_frame.py
│       │           │   │   │   ├── test_generic.py
│       │           │   │   │   ├── test_label_or_level_utils.py
│       │           │   │   │   ├── test_series.py
│       │           │   │   │   └── test_to_xarray.py
│       │           │   │   ├── groupby
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── aggregate
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_aggregate.py
│       │           │   │   │   │   ├── test_cython.py
│       │           │   │   │   │   ├── test_numba.py
│       │           │   │   │   │   └── test_other.py
│       │           │   │   │   ├── conftest.py
│       │           │   │   │   ├── methods
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_corrwith.py
│       │           │   │   │   │   ├── test_describe.py
│       │           │   │   │   │   ├── test_groupby_shift_diff.py
│       │           │   │   │   │   ├── test_is_monotonic.py
│       │           │   │   │   │   ├── test_nlargest_nsmallest.py
│       │           │   │   │   │   ├── test_nth.py
│       │           │   │   │   │   ├── test_quantile.py
│       │           │   │   │   │   ├── test_rank.py
│       │           │   │   │   │   ├── test_sample.py
│       │           │   │   │   │   ├── test_size.py
│       │           │   │   │   │   ├── test_skew.py
│       │           │   │   │   │   └── test_value_counts.py
│       │           │   │   │   ├── test_all_methods.py
│       │           │   │   │   ├── test_api.py
│       │           │   │   │   ├── test_apply.py
│       │           │   │   │   ├── test_apply_mutate.py
│       │           │   │   │   ├── test_bin_groupby.py
│       │           │   │   │   ├── test_categorical.py
│       │           │   │   │   ├── test_counting.py
│       │           │   │   │   ├── test_cumulative.py
│       │           │   │   │   ├── test_filters.py
│       │           │   │   │   ├── test_groupby.py
│       │           │   │   │   ├── test_groupby_dropna.py
│       │           │   │   │   ├── test_groupby_subclass.py
│       │           │   │   │   ├── test_grouping.py
│       │           │   │   │   ├── test_index_as_string.py
│       │           │   │   │   ├── test_indexing.py
│       │           │   │   │   ├── test_libgroupby.py
│       │           │   │   │   ├── test_missing.py
│       │           │   │   │   ├── test_numba.py
│       │           │   │   │   ├── test_numeric_only.py
│       │           │   │   │   ├── test_pipe.py
│       │           │   │   │   ├── test_raises.py
│       │           │   │   │   ├── test_reductions.py
│       │           │   │   │   ├── test_timegrouper.py
│       │           │   │   │   └── transform
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── test_numba.py
│       │           │   │   │       └── test_transform.py
│       │           │   │   ├── indexes
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── base_class
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_formats.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_pickle.py
│       │           │   │   │   │   ├── test_reshape.py
│       │           │   │   │   │   ├── test_setops.py
│       │           │   │   │   │   └── test_where.py
│       │           │   │   │   ├── categorical
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_append.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_category.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_equals.py
│       │           │   │   │   │   ├── test_fillna.py
│       │           │   │   │   │   ├── test_formats.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_map.py
│       │           │   │   │   │   ├── test_reindex.py
│       │           │   │   │   │   └── test_setops.py
│       │           │   │   │   ├── conftest.py
│       │           │   │   │   ├── datetimelike_
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_drop_duplicates.py
│       │           │   │   │   │   ├── test_equals.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_is_monotonic.py
│       │           │   │   │   │   ├── test_nat.py
│       │           │   │   │   │   ├── test_sort_values.py
│       │           │   │   │   │   └── test_value_counts.py
│       │           │   │   │   ├── datetimes
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── methods
│       │           │   │   │   │   │   ├── __init__.py
│       │           │   │   │   │   │   ├── test_asof.py
│       │           │   │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   │   ├── test_delete.py
│       │           │   │   │   │   │   ├── test_factorize.py
│       │           │   │   │   │   │   ├── test_fillna.py
│       │           │   │   │   │   │   ├── test_insert.py
│       │           │   │   │   │   │   ├── test_isocalendar.py
│       │           │   │   │   │   │   ├── test_map.py
│       │           │   │   │   │   │   ├── test_normalize.py
│       │           │   │   │   │   │   ├── test_repeat.py
│       │           │   │   │   │   │   ├── test_resolution.py
│       │           │   │   │   │   │   ├── test_round.py
│       │           │   │   │   │   │   ├── test_shift.py
│       │           │   │   │   │   │   ├── test_snap.py
│       │           │   │   │   │   │   ├── test_to_frame.py
│       │           │   │   │   │   │   ├── test_to_julian_date.py
│       │           │   │   │   │   │   ├── test_to_period.py
│       │           │   │   │   │   │   ├── test_to_pydatetime.py
│       │           │   │   │   │   │   ├── test_to_series.py
│       │           │   │   │   │   │   ├── test_tz_convert.py
│       │           │   │   │   │   │   ├── test_tz_localize.py
│       │           │   │   │   │   │   └── test_unique.py
│       │           │   │   │   │   ├── test_arithmetic.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_date_range.py
│       │           │   │   │   │   ├── test_datetime.py
│       │           │   │   │   │   ├── test_formats.py
│       │           │   │   │   │   ├── test_freq_attr.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_iter.py
│       │           │   │   │   │   ├── test_join.py
│       │           │   │   │   │   ├── test_npfuncs.py
│       │           │   │   │   │   ├── test_ops.py
│       │           │   │   │   │   ├── test_partial_slicing.py
│       │           │   │   │   │   ├── test_pickle.py
│       │           │   │   │   │   ├── test_reindex.py
│       │           │   │   │   │   ├── test_scalar_compat.py
│       │           │   │   │   │   ├── test_setops.py
│       │           │   │   │   │   └── test_timezones.py
│       │           │   │   │   ├── interval
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_equals.py
│       │           │   │   │   │   ├── test_formats.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_interval.py
│       │           │   │   │   │   ├── test_interval_range.py
│       │           │   │   │   │   ├── test_interval_tree.py
│       │           │   │   │   │   ├── test_join.py
│       │           │   │   │   │   ├── test_pickle.py
│       │           │   │   │   │   └── test_setops.py
│       │           │   │   │   ├── multi
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── conftest.py
│       │           │   │   │   │   ├── test_analytics.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_compat.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_conversion.py
│       │           │   │   │   │   ├── test_copy.py
│       │           │   │   │   │   ├── test_drop.py
│       │           │   │   │   │   ├── test_duplicates.py
│       │           │   │   │   │   ├── test_equivalence.py
│       │           │   │   │   │   ├── test_formats.py
│       │           │   │   │   │   ├── test_get_level_values.py
│       │           │   │   │   │   ├── test_get_set.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_integrity.py
│       │           │   │   │   │   ├── test_isin.py
│       │           │   │   │   │   ├── test_join.py
│       │           │   │   │   │   ├── test_lexsort.py
│       │           │   │   │   │   ├── test_missing.py
│       │           │   │   │   │   ├── test_monotonic.py
│       │           │   │   │   │   ├── test_names.py
│       │           │   │   │   │   ├── test_partial_indexing.py
│       │           │   │   │   │   ├── test_pickle.py
│       │           │   │   │   │   ├── test_reindex.py
│       │           │   │   │   │   ├── test_reshape.py
│       │           │   │   │   │   ├── test_setops.py
│       │           │   │   │   │   ├── test_sorting.py
│       │           │   │   │   │   └── test_take.py
│       │           │   │   │   ├── numeric
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_join.py
│       │           │   │   │   │   ├── test_numeric.py
│       │           │   │   │   │   └── test_setops.py
│       │           │   │   │   ├── object
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   └── test_indexing.py
│       │           │   │   │   ├── period
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── methods
│       │           │   │   │   │   │   ├── __init__.py
│       │           │   │   │   │   │   ├── test_asfreq.py
│       │           │   │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   │   ├── test_factorize.py
│       │           │   │   │   │   │   ├── test_fillna.py
│       │           │   │   │   │   │   ├── test_insert.py
│       │           │   │   │   │   │   ├── test_is_full.py
│       │           │   │   │   │   │   ├── test_repeat.py
│       │           │   │   │   │   │   ├── test_shift.py
│       │           │   │   │   │   │   └── test_to_timestamp.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_formats.py
│       │           │   │   │   │   ├── test_freq_attr.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_join.py
│       │           │   │   │   │   ├── test_monotonic.py
│       │           │   │   │   │   ├── test_partial_slicing.py
│       │           │   │   │   │   ├── test_period.py
│       │           │   │   │   │   ├── test_period_range.py
│       │           │   │   │   │   ├── test_pickle.py
│       │           │   │   │   │   ├── test_resolution.py
│       │           │   │   │   │   ├── test_scalar_compat.py
│       │           │   │   │   │   ├── test_searchsorted.py
│       │           │   │   │   │   ├── test_setops.py
│       │           │   │   │   │   └── test_tools.py
│       │           │   │   │   ├── ranges
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_join.py
│       │           │   │   │   │   ├── test_range.py
│       │           │   │   │   │   └── test_setops.py
│       │           │   │   │   ├── test_any_index.py
│       │           │   │   │   ├── test_base.py
│       │           │   │   │   ├── test_common.py
│       │           │   │   │   ├── test_datetimelike.py
│       │           │   │   │   ├── test_engines.py
│       │           │   │   │   ├── test_frozen.py
│       │           │   │   │   ├── test_index_new.py
│       │           │   │   │   ├── test_indexing.py
│       │           │   │   │   ├── test_numpy_compat.py
│       │           │   │   │   ├── test_old_base.py
│       │           │   │   │   ├── test_setops.py
│       │           │   │   │   ├── test_subclass.py
│       │           │   │   │   └── timedeltas
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── methods
│       │           │   │   │       │   ├── __init__.py
│       │           │   │   │       │   ├── test_astype.py
│       │           │   │   │       │   ├── test_factorize.py
│       │           │   │   │       │   ├── test_fillna.py
│       │           │   │   │       │   ├── test_insert.py
│       │           │   │   │       │   ├── test_repeat.py
│       │           │   │   │       │   └── test_shift.py
│       │           │   │   │       ├── test_arithmetic.py
│       │           │   │   │       ├── test_constructors.py
│       │           │   │   │       ├── test_delete.py
│       │           │   │   │       ├── test_formats.py
│       │           │   │   │       ├── test_freq_attr.py
│       │           │   │   │       ├── test_indexing.py
│       │           │   │   │       ├── test_join.py
│       │           │   │   │       ├── test_ops.py
│       │           │   │   │       ├── test_pickle.py
│       │           │   │   │       ├── test_scalar_compat.py
│       │           │   │   │       ├── test_searchsorted.py
│       │           │   │   │       ├── test_setops.py
│       │           │   │   │       ├── test_timedelta.py
│       │           │   │   │       └── test_timedelta_range.py
│       │           │   │   ├── indexing
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── conftest.py
│       │           │   │   │   ├── interval
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_interval.py
│       │           │   │   │   │   └── test_interval_new.py
│       │           │   │   │   ├── multiindex
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_chaining_and_caching.py
│       │           │   │   │   │   ├── test_datetime.py
│       │           │   │   │   │   ├── test_getitem.py
│       │           │   │   │   │   ├── test_iloc.py
│       │           │   │   │   │   ├── test_indexing_slow.py
│       │           │   │   │   │   ├── test_loc.py
│       │           │   │   │   │   ├── test_multiindex.py
│       │           │   │   │   │   ├── test_partial.py
│       │           │   │   │   │   ├── test_setitem.py
│       │           │   │   │   │   ├── test_slice.py
│       │           │   │   │   │   └── test_sorted.py
│       │           │   │   │   ├── test_at.py
│       │           │   │   │   ├── test_categorical.py
│       │           │   │   │   ├── test_chaining_and_caching.py
│       │           │   │   │   ├── test_check_indexer.py
│       │           │   │   │   ├── test_coercion.py
│       │           │   │   │   ├── test_datetime.py
│       │           │   │   │   ├── test_floats.py
│       │           │   │   │   ├── test_iat.py
│       │           │   │   │   ├── test_iloc.py
│       │           │   │   │   ├── test_indexers.py
│       │           │   │   │   ├── test_indexing.py
│       │           │   │   │   ├── test_loc.py
│       │           │   │   │   ├── test_na_indexing.py
│       │           │   │   │   ├── test_partial.py
│       │           │   │   │   └── test_scalar.py
│       │           │   │   ├── interchange
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_impl.py
│       │           │   │   │   ├── test_spec_conformance.py
│       │           │   │   │   └── test_utils.py
│       │           │   │   ├── internals
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_api.py
│       │           │   │   │   ├── test_internals.py
│       │           │   │   │   └── test_managers.py
│       │           │   │   ├── io
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── conftest.py
│       │           │   │   │   ├── excel
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_odf.py
│       │           │   │   │   │   ├── test_odswriter.py
│       │           │   │   │   │   ├── test_openpyxl.py
│       │           │   │   │   │   ├── test_readers.py
│       │           │   │   │   │   ├── test_style.py
│       │           │   │   │   │   ├── test_writers.py
│       │           │   │   │   │   ├── test_xlrd.py
│       │           │   │   │   │   └── test_xlsxwriter.py
│       │           │   │   │   ├── formats
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── style
│       │           │   │   │   │   │   ├── __init__.py
│       │           │   │   │   │   │   ├── test_bar.py
│       │           │   │   │   │   │   ├── test_exceptions.py
│       │           │   │   │   │   │   ├── test_format.py
│       │           │   │   │   │   │   ├── test_highlight.py
│       │           │   │   │   │   │   ├── test_html.py
│       │           │   │   │   │   │   ├── test_matplotlib.py
│       │           │   │   │   │   │   ├── test_non_unique.py
│       │           │   │   │   │   │   ├── test_style.py
│       │           │   │   │   │   │   ├── test_to_latex.py
│       │           │   │   │   │   │   ├── test_to_string.py
│       │           │   │   │   │   │   └── test_tooltip.py
│       │           │   │   │   │   ├── test_console.py
│       │           │   │   │   │   ├── test_css.py
│       │           │   │   │   │   ├── test_eng_formatting.py
│       │           │   │   │   │   ├── test_format.py
│       │           │   │   │   │   ├── test_ipython_compat.py
│       │           │   │   │   │   ├── test_printing.py
│       │           │   │   │   │   ├── test_to_csv.py
│       │           │   │   │   │   ├── test_to_excel.py
│       │           │   │   │   │   ├── test_to_html.py
│       │           │   │   │   │   ├── test_to_latex.py
│       │           │   │   │   │   ├── test_to_markdown.py
│       │           │   │   │   │   └── test_to_string.py
│       │           │   │   │   ├── generate_legacy_storage_files.py
│       │           │   │   │   ├── json
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── conftest.py
│       │           │   │   │   │   ├── test_compression.py
│       │           │   │   │   │   ├── test_deprecated_kwargs.py
│       │           │   │   │   │   ├── test_json_table_schema.py
│       │           │   │   │   │   ├── test_json_table_schema_ext_dtype.py
│       │           │   │   │   │   ├── test_normalize.py
│       │           │   │   │   │   ├── test_pandas.py
│       │           │   │   │   │   ├── test_readlines.py
│       │           │   │   │   │   └── test_ujson.py
│       │           │   │   │   ├── parser
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── common
│       │           │   │   │   │   │   ├── __init__.py
│       │           │   │   │   │   │   ├── test_chunksize.py
│       │           │   │   │   │   │   ├── test_common_basic.py
│       │           │   │   │   │   │   ├── test_data_list.py
│       │           │   │   │   │   │   ├── test_decimal.py
│       │           │   │   │   │   │   ├── test_file_buffer_url.py
│       │           │   │   │   │   │   ├── test_float.py
│       │           │   │   │   │   │   ├── test_index.py
│       │           │   │   │   │   │   ├── test_inf.py
│       │           │   │   │   │   │   ├── test_ints.py
│       │           │   │   │   │   │   ├── test_iterator.py
│       │           │   │   │   │   │   ├── test_read_errors.py
│       │           │   │   │   │   │   └── test_verbose.py
│       │           │   │   │   │   ├── conftest.py
│       │           │   │   │   │   ├── dtypes
│       │           │   │   │   │   │   ├── __init__.py
│       │           │   │   │   │   │   ├── test_categorical.py
│       │           │   │   │   │   │   ├── test_dtypes_basic.py
│       │           │   │   │   │   │   └── test_empty.py
│       │           │   │   │   │   ├── test_c_parser_only.py
│       │           │   │   │   │   ├── test_comment.py
│       │           │   │   │   │   ├── test_compression.py
│       │           │   │   │   │   ├── test_concatenate_chunks.py
│       │           │   │   │   │   ├── test_converters.py
│       │           │   │   │   │   ├── test_dialect.py
│       │           │   │   │   │   ├── test_encoding.py
│       │           │   │   │   │   ├── test_header.py
│       │           │   │   │   │   ├── test_index_col.py
│       │           │   │   │   │   ├── test_mangle_dupes.py
│       │           │   │   │   │   ├── test_multi_thread.py
│       │           │   │   │   │   ├── test_na_values.py
│       │           │   │   │   │   ├── test_network.py
│       │           │   │   │   │   ├── test_parse_dates.py
│       │           │   │   │   │   ├── test_python_parser_only.py
│       │           │   │   │   │   ├── test_quoting.py
│       │           │   │   │   │   ├── test_read_fwf.py
│       │           │   │   │   │   ├── test_skiprows.py
│       │           │   │   │   │   ├── test_textreader.py
│       │           │   │   │   │   ├── test_unsupported.py
│       │           │   │   │   │   ├── test_upcast.py
│       │           │   │   │   │   └── usecols
│       │           │   │   │   │       ├── __init__.py
│       │           │   │   │   │       ├── test_parse_dates.py
│       │           │   │   │   │       ├── test_strings.py
│       │           │   │   │   │       └── test_usecols_basic.py
│       │           │   │   │   ├── pytables
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── common.py
│       │           │   │   │   │   ├── conftest.py
│       │           │   │   │   │   ├── test_append.py
│       │           │   │   │   │   ├── test_categorical.py
│       │           │   │   │   │   ├── test_compat.py
│       │           │   │   │   │   ├── test_complex.py
│       │           │   │   │   │   ├── test_errors.py
│       │           │   │   │   │   ├── test_file_handling.py
│       │           │   │   │   │   ├── test_keys.py
│       │           │   │   │   │   ├── test_put.py
│       │           │   │   │   │   ├── test_pytables_missing.py
│       │           │   │   │   │   ├── test_read.py
│       │           │   │   │   │   ├── test_retain_attributes.py
│       │           │   │   │   │   ├── test_round_trip.py
│       │           │   │   │   │   ├── test_select.py
│       │           │   │   │   │   ├── test_store.py
│       │           │   │   │   │   ├── test_subclass.py
│       │           │   │   │   │   ├── test_time_series.py
│       │           │   │   │   │   └── test_timezones.py
│       │           │   │   │   ├── sas
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_byteswap.py
│       │           │   │   │   │   ├── test_sas.py
│       │           │   │   │   │   ├── test_sas7bdat.py
│       │           │   │   │   │   └── test_xport.py
│       │           │   │   │   ├── test_clipboard.py
│       │           │   │   │   ├── test_common.py
│       │           │   │   │   ├── test_compression.py
│       │           │   │   │   ├── test_feather.py
│       │           │   │   │   ├── test_fsspec.py
│       │           │   │   │   ├── test_gbq.py
│       │           │   │   │   ├── test_gcs.py
│       │           │   │   │   ├── test_html.py
│       │           │   │   │   ├── test_http_headers.py
│       │           │   │   │   ├── test_orc.py
│       │           │   │   │   ├── test_parquet.py
│       │           │   │   │   ├── test_pickle.py
│       │           │   │   │   ├── test_s3.py
│       │           │   │   │   ├── test_spss.py
│       │           │   │   │   ├── test_sql.py
│       │           │   │   │   ├── test_stata.py
│       │           │   │   │   └── xml
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── conftest.py
│       │           │   │   │       ├── test_to_xml.py
│       │           │   │   │       ├── test_xml.py
│       │           │   │   │       └── test_xml_dtypes.py
│       │           │   │   ├── libs
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_hashtable.py
│       │           │   │   │   ├── test_join.py
│       │           │   │   │   ├── test_lib.py
│       │           │   │   │   └── test_libalgos.py
│       │           │   │   ├── plotting
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── conftest.py
│       │           │   │   │   ├── frame
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_frame.py
│       │           │   │   │   │   ├── test_frame_color.py
│       │           │   │   │   │   ├── test_frame_groupby.py
│       │           │   │   │   │   ├── test_frame_legend.py
│       │           │   │   │   │   ├── test_frame_subplots.py
│       │           │   │   │   │   └── test_hist_box_by.py
│       │           │   │   │   ├── test_backend.py
│       │           │   │   │   ├── test_boxplot_method.py
│       │           │   │   │   ├── test_common.py
│       │           │   │   │   ├── test_converter.py
│       │           │   │   │   ├── test_datetimelike.py
│       │           │   │   │   ├── test_groupby.py
│       │           │   │   │   ├── test_hist_method.py
│       │           │   │   │   ├── test_misc.py
│       │           │   │   │   ├── test_series.py
│       │           │   │   │   └── test_style.py
│       │           │   │   ├── reductions
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_reductions.py
│       │           │   │   │   └── test_stat_reductions.py
│       │           │   │   ├── resample
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── conftest.py
│       │           │   │   │   ├── test_base.py
│       │           │   │   │   ├── test_datetime_index.py
│       │           │   │   │   ├── test_period_index.py
│       │           │   │   │   ├── test_resample_api.py
│       │           │   │   │   ├── test_resampler_grouper.py
│       │           │   │   │   ├── test_time_grouper.py
│       │           │   │   │   └── test_timedelta.py
│       │           │   │   ├── reshape
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── concat
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── conftest.py
│       │           │   │   │   │   ├── test_append.py
│       │           │   │   │   │   ├── test_append_common.py
│       │           │   │   │   │   ├── test_categorical.py
│       │           │   │   │   │   ├── test_concat.py
│       │           │   │   │   │   ├── test_dataframe.py
│       │           │   │   │   │   ├── test_datetimes.py
│       │           │   │   │   │   ├── test_empty.py
│       │           │   │   │   │   ├── test_index.py
│       │           │   │   │   │   ├── test_invalid.py
│       │           │   │   │   │   ├── test_series.py
│       │           │   │   │   │   └── test_sort.py
│       │           │   │   │   ├── merge
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_join.py
│       │           │   │   │   │   ├── test_merge.py
│       │           │   │   │   │   ├── test_merge_asof.py
│       │           │   │   │   │   ├── test_merge_cross.py
│       │           │   │   │   │   ├── test_merge_index_as_string.py
│       │           │   │   │   │   ├── test_merge_ordered.py
│       │           │   │   │   │   └── test_multi.py
│       │           │   │   │   ├── test_crosstab.py
│       │           │   │   │   ├── test_cut.py
│       │           │   │   │   ├── test_from_dummies.py
│       │           │   │   │   ├── test_get_dummies.py
│       │           │   │   │   ├── test_melt.py
│       │           │   │   │   ├── test_pivot.py
│       │           │   │   │   ├── test_pivot_multilevel.py
│       │           │   │   │   ├── test_qcut.py
│       │           │   │   │   ├── test_union_categoricals.py
│       │           │   │   │   └── test_util.py
│       │           │   │   ├── scalar
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── interval
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_arithmetic.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_contains.py
│       │           │   │   │   │   ├── test_formats.py
│       │           │   │   │   │   ├── test_interval.py
│       │           │   │   │   │   └── test_overlaps.py
│       │           │   │   │   ├── period
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_arithmetic.py
│       │           │   │   │   │   ├── test_asfreq.py
│       │           │   │   │   │   └── test_period.py
│       │           │   │   │   ├── test_na_scalar.py
│       │           │   │   │   ├── test_nat.py
│       │           │   │   │   ├── timedelta
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── methods
│       │           │   │   │   │   │   ├── __init__.py
│       │           │   │   │   │   │   ├── test_as_unit.py
│       │           │   │   │   │   │   └── test_round.py
│       │           │   │   │   │   ├── test_arithmetic.py
│       │           │   │   │   │   ├── test_constructors.py
│       │           │   │   │   │   ├── test_formats.py
│       │           │   │   │   │   └── test_timedelta.py
│       │           │   │   │   └── timestamp
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── methods
│       │           │   │   │       │   ├── __init__.py
│       │           │   │   │       │   ├── test_as_unit.py
│       │           │   │   │       │   ├── test_normalize.py
│       │           │   │   │       │   ├── test_replace.py
│       │           │   │   │       │   ├── test_round.py
│       │           │   │   │       │   ├── test_timestamp_method.py
│       │           │   │   │       │   ├── test_to_julian_date.py
│       │           │   │   │       │   ├── test_to_pydatetime.py
│       │           │   │   │       │   ├── test_tz_convert.py
│       │           │   │   │       │   └── test_tz_localize.py
│       │           │   │   │       ├── test_arithmetic.py
│       │           │   │   │       ├── test_comparisons.py
│       │           │   │   │       ├── test_constructors.py
│       │           │   │   │       ├── test_formats.py
│       │           │   │   │       ├── test_timestamp.py
│       │           │   │   │       └── test_timezones.py
│       │           │   │   ├── series
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── accessors
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_cat_accessor.py
│       │           │   │   │   │   ├── test_dt_accessor.py
│       │           │   │   │   │   ├── test_list_accessor.py
│       │           │   │   │   │   ├── test_sparse_accessor.py
│       │           │   │   │   │   ├── test_str_accessor.py
│       │           │   │   │   │   └── test_struct_accessor.py
│       │           │   │   │   ├── indexing
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_datetime.py
│       │           │   │   │   │   ├── test_delitem.py
│       │           │   │   │   │   ├── test_get.py
│       │           │   │   │   │   ├── test_getitem.py
│       │           │   │   │   │   ├── test_indexing.py
│       │           │   │   │   │   ├── test_mask.py
│       │           │   │   │   │   ├── test_set_value.py
│       │           │   │   │   │   ├── test_setitem.py
│       │           │   │   │   │   ├── test_take.py
│       │           │   │   │   │   ├── test_where.py
│       │           │   │   │   │   └── test_xs.py
│       │           │   │   │   ├── methods
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_add_prefix_suffix.py
│       │           │   │   │   │   ├── test_align.py
│       │           │   │   │   │   ├── test_argsort.py
│       │           │   │   │   │   ├── test_asof.py
│       │           │   │   │   │   ├── test_astype.py
│       │           │   │   │   │   ├── test_autocorr.py
│       │           │   │   │   │   ├── test_between.py
│       │           │   │   │   │   ├── test_case_when.py
│       │           │   │   │   │   ├── test_clip.py
│       │           │   │   │   │   ├── test_combine.py
│       │           │   │   │   │   ├── test_combine_first.py
│       │           │   │   │   │   ├── test_compare.py
│       │           │   │   │   │   ├── test_convert_dtypes.py
│       │           │   │   │   │   ├── test_copy.py
│       │           │   │   │   │   ├── test_count.py
│       │           │   │   │   │   ├── test_cov_corr.py
│       │           │   │   │   │   ├── test_describe.py
│       │           │   │   │   │   ├── test_diff.py
│       │           │   │   │   │   ├── test_drop.py
│       │           │   │   │   │   ├── test_drop_duplicates.py
│       │           │   │   │   │   ├── test_dropna.py
│       │           │   │   │   │   ├── test_dtypes.py
│       │           │   │   │   │   ├── test_duplicated.py
│       │           │   │   │   │   ├── test_equals.py
│       │           │   │   │   │   ├── test_explode.py
│       │           │   │   │   │   ├── test_fillna.py
│       │           │   │   │   │   ├── test_get_numeric_data.py
│       │           │   │   │   │   ├── test_head_tail.py
│       │           │   │   │   │   ├── test_infer_objects.py
│       │           │   │   │   │   ├── test_info.py
│       │           │   │   │   │   ├── test_interpolate.py
│       │           │   │   │   │   ├── test_is_monotonic.py
│       │           │   │   │   │   ├── test_is_unique.py
│       │           │   │   │   │   ├── test_isin.py
│       │           │   │   │   │   ├── test_isna.py
│       │           │   │   │   │   ├── test_item.py
│       │           │   │   │   │   ├── test_map.py
│       │           │   │   │   │   ├── test_matmul.py
│       │           │   │   │   │   ├── test_nlargest.py
│       │           │   │   │   │   ├── test_nunique.py
│       │           │   │   │   │   ├── test_pct_change.py
│       │           │   │   │   │   ├── test_pop.py
│       │           │   │   │   │   ├── test_quantile.py
│       │           │   │   │   │   ├── test_rank.py
│       │           │   │   │   │   ├── test_reindex.py
│       │           │   │   │   │   ├── test_reindex_like.py
│       │           │   │   │   │   ├── test_rename.py
│       │           │   │   │   │   ├── test_rename_axis.py
│       │           │   │   │   │   ├── test_repeat.py
│       │           │   │   │   │   ├── test_replace.py
│       │           │   │   │   │   ├── test_reset_index.py
│       │           │   │   │   │   ├── test_round.py
│       │           │   │   │   │   ├── test_searchsorted.py
│       │           │   │   │   │   ├── test_set_name.py
│       │           │   │   │   │   ├── test_size.py
│       │           │   │   │   │   ├── test_sort_index.py
│       │           │   │   │   │   ├── test_sort_values.py
│       │           │   │   │   │   ├── test_to_csv.py
│       │           │   │   │   │   ├── test_to_dict.py
│       │           │   │   │   │   ├── test_to_frame.py
│       │           │   │   │   │   ├── test_to_numpy.py
│       │           │   │   │   │   ├── test_tolist.py
│       │           │   │   │   │   ├── test_truncate.py
│       │           │   │   │   │   ├── test_tz_localize.py
│       │           │   │   │   │   ├── test_unique.py
│       │           │   │   │   │   ├── test_unstack.py
│       │           │   │   │   │   ├── test_update.py
│       │           │   │   │   │   ├── test_value_counts.py
│       │           │   │   │   │   ├── test_values.py
│       │           │   │   │   │   └── test_view.py
│       │           │   │   │   ├── test_api.py
│       │           │   │   │   ├── test_arithmetic.py
│       │           │   │   │   ├── test_constructors.py
│       │           │   │   │   ├── test_cumulative.py
│       │           │   │   │   ├── test_formats.py
│       │           │   │   │   ├── test_iteration.py
│       │           │   │   │   ├── test_logical_ops.py
│       │           │   │   │   ├── test_missing.py
│       │           │   │   │   ├── test_npfuncs.py
│       │           │   │   │   ├── test_reductions.py
│       │           │   │   │   ├── test_subclass.py
│       │           │   │   │   ├── test_ufunc.py
│       │           │   │   │   ├── test_unary.py
│       │           │   │   │   └── test_validate.py
│       │           │   │   ├── strings
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── conftest.py
│       │           │   │   │   ├── test_api.py
│       │           │   │   │   ├── test_case_justify.py
│       │           │   │   │   ├── test_cat.py
│       │           │   │   │   ├── test_extract.py
│       │           │   │   │   ├── test_find_replace.py
│       │           │   │   │   ├── test_get_dummies.py
│       │           │   │   │   ├── test_split_partition.py
│       │           │   │   │   ├── test_string_array.py
│       │           │   │   │   └── test_strings.py
│       │           │   │   ├── test_aggregation.py
│       │           │   │   ├── test_algos.py
│       │           │   │   ├── test_common.py
│       │           │   │   ├── test_downstream.py
│       │           │   │   ├── test_errors.py
│       │           │   │   ├── test_expressions.py
│       │           │   │   ├── test_flags.py
│       │           │   │   ├── test_multilevel.py
│       │           │   │   ├── test_nanops.py
│       │           │   │   ├── test_optional_dependency.py
│       │           │   │   ├── test_register_accessor.py
│       │           │   │   ├── test_sorting.py
│       │           │   │   ├── test_take.py
│       │           │   │   ├── tools
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_to_datetime.py
│       │           │   │   │   ├── test_to_numeric.py
│       │           │   │   │   ├── test_to_time.py
│       │           │   │   │   └── test_to_timedelta.py
│       │           │   │   ├── tseries
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── frequencies
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_freq_code.py
│       │           │   │   │   │   ├── test_frequencies.py
│       │           │   │   │   │   └── test_inference.py
│       │           │   │   │   ├── holiday
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_calendar.py
│       │           │   │   │   │   ├── test_federal.py
│       │           │   │   │   │   ├── test_holiday.py
│       │           │   │   │   │   └── test_observance.py
│       │           │   │   │   └── offsets
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── common.py
│       │           │   │   │       ├── test_business_day.py
│       │           │   │   │       ├── test_business_hour.py
│       │           │   │   │       ├── test_business_month.py
│       │           │   │   │       ├── test_business_quarter.py
│       │           │   │   │       ├── test_business_year.py
│       │           │   │   │       ├── test_common.py
│       │           │   │   │       ├── test_custom_business_day.py
│       │           │   │   │       ├── test_custom_business_hour.py
│       │           │   │   │       ├── test_custom_business_month.py
│       │           │   │   │       ├── test_dst.py
│       │           │   │   │       ├── test_easter.py
│       │           │   │   │       ├── test_fiscal.py
│       │           │   │   │       ├── test_index.py
│       │           │   │   │       ├── test_month.py
│       │           │   │   │       ├── test_offsets.py
│       │           │   │   │       ├── test_offsets_properties.py
│       │           │   │   │       ├── test_quarter.py
│       │           │   │   │       ├── test_ticks.py
│       │           │   │   │       ├── test_week.py
│       │           │   │   │       └── test_year.py
│       │           │   │   ├── tslibs
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_api.py
│       │           │   │   │   ├── test_array_to_datetime.py
│       │           │   │   │   ├── test_ccalendar.py
│       │           │   │   │   ├── test_conversion.py
│       │           │   │   │   ├── test_fields.py
│       │           │   │   │   ├── test_libfrequencies.py
│       │           │   │   │   ├── test_liboffsets.py
│       │           │   │   │   ├── test_np_datetime.py
│       │           │   │   │   ├── test_npy_units.py
│       │           │   │   │   ├── test_parse_iso8601.py
│       │           │   │   │   ├── test_parsing.py
│       │           │   │   │   ├── test_period.py
│       │           │   │   │   ├── test_resolution.py
│       │           │   │   │   ├── test_strptime.py
│       │           │   │   │   ├── test_timedeltas.py
│       │           │   │   │   ├── test_timezones.py
│       │           │   │   │   ├── test_to_offset.py
│       │           │   │   │   └── test_tzconversion.py
│       │           │   │   ├── util
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── conftest.py
│       │           │   │   │   ├── test_assert_almost_equal.py
│       │           │   │   │   ├── test_assert_attr_equal.py
│       │           │   │   │   ├── test_assert_categorical_equal.py
│       │           │   │   │   ├── test_assert_extension_array_equal.py
│       │           │   │   │   ├── test_assert_frame_equal.py
│       │           │   │   │   ├── test_assert_index_equal.py
│       │           │   │   │   ├── test_assert_interval_array_equal.py
│       │           │   │   │   ├── test_assert_numpy_array_equal.py
│       │           │   │   │   ├── test_assert_produces_warning.py
│       │           │   │   │   ├── test_assert_series_equal.py
│       │           │   │   │   ├── test_deprecate.py
│       │           │   │   │   ├── test_deprecate_kwarg.py
│       │           │   │   │   ├── test_deprecate_nonkeyword_arguments.py
│       │           │   │   │   ├── test_doc.py
│       │           │   │   │   ├── test_hashing.py
│       │           │   │   │   ├── test_numba.py
│       │           │   │   │   ├── test_rewrite_warning.py
│       │           │   │   │   ├── test_shares_memory.py
│       │           │   │   │   ├── test_show_versions.py
│       │           │   │   │   ├── test_util.py
│       │           │   │   │   ├── test_validate_args.py
│       │           │   │   │   ├── test_validate_args_and_kwargs.py
│       │           │   │   │   ├── test_validate_inclusive.py
│       │           │   │   │   └── test_validate_kwargs.py
│       │           │   │   └── window
│       │           │   │       ├── __init__.py
│       │           │   │       ├── conftest.py
│       │           │   │       ├── moments
│       │           │   │       │   ├── __init__.py
│       │           │   │       │   ├── conftest.py
│       │           │   │       │   ├── test_moments_consistency_ewm.py
│       │           │   │       │   ├── test_moments_consistency_expanding.py
│       │           │   │       │   └── test_moments_consistency_rolling.py
│       │           │   │       ├── test_api.py
│       │           │   │       ├── test_apply.py
│       │           │   │       ├── test_base_indexer.py
│       │           │   │       ├── test_cython_aggregations.py
│       │           │   │       ├── test_dtypes.py
│       │           │   │       ├── test_ewm.py
│       │           │   │       ├── test_expanding.py
│       │           │   │       ├── test_groupby.py
│       │           │   │       ├── test_numba.py
│       │           │   │       ├── test_online.py
│       │           │   │       ├── test_pairwise.py
│       │           │   │       ├── test_rolling.py
│       │           │   │       ├── test_rolling_functions.py
│       │           │   │       ├── test_rolling_quantile.py
│       │           │   │       ├── test_rolling_skew_kurt.py
│       │           │   │       ├── test_timeseries_window.py
│       │           │   │       └── test_win_type.py
│       │           │   ├── tseries
│       │           │   │   ├── __init__.py
│       │           │   │   ├── api.py
│       │           │   │   ├── frequencies.py
│       │           │   │   ├── holiday.py
│       │           │   │   └── offsets.py
│       │           │   └── util
│       │           │       ├── __init__.py
│       │           │       ├── _decorators.py
│       │           │       ├── _doctools.py
│       │           │       ├── _exceptions.py
│       │           │       ├── _print_versions.py
│       │           │       ├── _test_decorators.py
│       │           │       ├── _tester.py
│       │           │       ├── _validators.py
│       │           │       └── version
│       │           │           └── __init__.py
│       │           ├── pandas-2.2.3.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── REQUESTED
│       │           │   ├── WHEEL
│       │           │   └── entry_points.txt
│       │           ├── pip
│       │           │   ├── __init__.py
│       │           │   ├── __main__.py
│       │           │   ├── __pip-runner__.py
│       │           │   ├── _internal
│       │           │   │   ├── __init__.py
│       │           │   │   ├── build_env.py
│       │           │   │   ├── cache.py
│       │           │   │   ├── cli
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── autocompletion.py
│       │           │   │   │   ├── base_command.py
│       │           │   │   │   ├── cmdoptions.py
│       │           │   │   │   ├── command_context.py
│       │           │   │   │   ├── main.py
│       │           │   │   │   ├── main_parser.py
│       │           │   │   │   ├── parser.py
│       │           │   │   │   ├── progress_bars.py
│       │           │   │   │   ├── req_command.py
│       │           │   │   │   ├── spinners.py
│       │           │   │   │   └── status_codes.py
│       │           │   │   ├── commands
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── cache.py
│       │           │   │   │   ├── check.py
│       │           │   │   │   ├── completion.py
│       │           │   │   │   ├── configuration.py
│       │           │   │   │   ├── debug.py
│       │           │   │   │   ├── download.py
│       │           │   │   │   ├── freeze.py
│       │           │   │   │   ├── hash.py
│       │           │   │   │   ├── help.py
│       │           │   │   │   ├── index.py
│       │           │   │   │   ├── inspect.py
│       │           │   │   │   ├── install.py
│       │           │   │   │   ├── list.py
│       │           │   │   │   ├── search.py
│       │           │   │   │   ├── show.py
│       │           │   │   │   ├── uninstall.py
│       │           │   │   │   └── wheel.py
│       │           │   │   ├── configuration.py
│       │           │   │   ├── distributions
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── base.py
│       │           │   │   │   ├── installed.py
│       │           │   │   │   ├── sdist.py
│       │           │   │   │   └── wheel.py
│       │           │   │   ├── exceptions.py
│       │           │   │   ├── index
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── collector.py
│       │           │   │   │   ├── package_finder.py
│       │           │   │   │   └── sources.py
│       │           │   │   ├── locations
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _distutils.py
│       │           │   │   │   ├── _sysconfig.py
│       │           │   │   │   └── base.py
│       │           │   │   ├── main.py
│       │           │   │   ├── metadata
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _json.py
│       │           │   │   │   ├── base.py
│       │           │   │   │   ├── importlib
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _compat.py
│       │           │   │   │   │   ├── _dists.py
│       │           │   │   │   │   └── _envs.py
│       │           │   │   │   └── pkg_resources.py
│       │           │   │   ├── models
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── candidate.py
│       │           │   │   │   ├── direct_url.py
│       │           │   │   │   ├── format_control.py
│       │           │   │   │   ├── index.py
│       │           │   │   │   ├── installation_report.py
│       │           │   │   │   ├── link.py
│       │           │   │   │   ├── scheme.py
│       │           │   │   │   ├── search_scope.py
│       │           │   │   │   ├── selection_prefs.py
│       │           │   │   │   ├── target_python.py
│       │           │   │   │   └── wheel.py
│       │           │   │   ├── network
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── auth.py
│       │           │   │   │   ├── cache.py
│       │           │   │   │   ├── download.py
│       │           │   │   │   ├── lazy_wheel.py
│       │           │   │   │   ├── session.py
│       │           │   │   │   ├── utils.py
│       │           │   │   │   └── xmlrpc.py
│       │           │   │   ├── operations
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── check.py
│       │           │   │   │   ├── freeze.py
│       │           │   │   │   ├── install
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── editable_legacy.py
│       │           │   │   │   │   └── wheel.py
│       │           │   │   │   └── prepare.py
│       │           │   │   ├── pyproject.py
│       │           │   │   ├── req
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── constructors.py
│       │           │   │   │   ├── req_file.py
│       │           │   │   │   ├── req_install.py
│       │           │   │   │   ├── req_set.py
│       │           │   │   │   └── req_uninstall.py
│       │           │   │   ├── resolution
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── base.py
│       │           │   │   │   ├── legacy
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   └── resolver.py
│       │           │   │   │   └── resolvelib
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── base.py
│       │           │   │   │       ├── candidates.py
│       │           │   │   │       ├── factory.py
│       │           │   │   │       ├── found_candidates.py
│       │           │   │   │       ├── provider.py
│       │           │   │   │       ├── reporter.py
│       │           │   │   │       ├── requirements.py
│       │           │   │   │       └── resolver.py
│       │           │   │   ├── self_outdated_check.py
│       │           │   │   ├── utils
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _jaraco_text.py
│       │           │   │   │   ├── _log.py
│       │           │   │   │   ├── appdirs.py
│       │           │   │   │   ├── compat.py
│       │           │   │   │   ├── compatibility_tags.py
│       │           │   │   │   ├── datetime.py
│       │           │   │   │   ├── deprecation.py
│       │           │   │   │   ├── direct_url_helpers.py
│       │           │   │   │   ├── egg_link.py
│       │           │   │   │   ├── encoding.py
│       │           │   │   │   ├── entrypoints.py
│       │           │   │   │   ├── filesystem.py
│       │           │   │   │   ├── filetypes.py
│       │           │   │   │   ├── glibc.py
│       │           │   │   │   ├── hashes.py
│       │           │   │   │   ├── logging.py
│       │           │   │   │   ├── misc.py
│       │           │   │   │   ├── models.py
│       │           │   │   │   ├── packaging.py
│       │           │   │   │   ├── setuptools_build.py
│       │           │   │   │   ├── subprocess.py
│       │           │   │   │   ├── temp_dir.py
│       │           │   │   │   ├── unpacking.py
│       │           │   │   │   ├── urls.py
│       │           │   │   │   ├── virtualenv.py
│       │           │   │   │   └── wheel.py
│       │           │   │   ├── vcs
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── bazaar.py
│       │           │   │   │   ├── git.py
│       │           │   │   │   ├── mercurial.py
│       │           │   │   │   ├── subversion.py
│       │           │   │   │   └── versioncontrol.py
│       │           │   │   └── wheel_builder.py
│       │           │   ├── _vendor
│       │           │   │   ├── __init__.py
│       │           │   │   ├── cachecontrol
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _cmd.py
│       │           │   │   │   ├── adapter.py
│       │           │   │   │   ├── cache.py
│       │           │   │   │   ├── caches
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── file_cache.py
│       │           │   │   │   │   └── redis_cache.py
│       │           │   │   │   ├── controller.py
│       │           │   │   │   ├── filewrapper.py
│       │           │   │   │   ├── heuristics.py
│       │           │   │   │   ├── serialize.py
│       │           │   │   │   └── wrapper.py
│       │           │   │   ├── certifi
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── __main__.py
│       │           │   │   │   ├── cacert.pem
│       │           │   │   │   └── core.py
│       │           │   │   ├── chardet
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── big5freq.py
│       │           │   │   │   ├── big5prober.py
│       │           │   │   │   ├── chardistribution.py
│       │           │   │   │   ├── charsetgroupprober.py
│       │           │   │   │   ├── charsetprober.py
│       │           │   │   │   ├── cli
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   └── chardetect.py
│       │           │   │   │   ├── codingstatemachine.py
│       │           │   │   │   ├── codingstatemachinedict.py
│       │           │   │   │   ├── cp949prober.py
│       │           │   │   │   ├── enums.py
│       │           │   │   │   ├── escprober.py
│       │           │   │   │   ├── escsm.py
│       │           │   │   │   ├── eucjpprober.py
│       │           │   │   │   ├── euckrfreq.py
│       │           │   │   │   ├── euckrprober.py
│       │           │   │   │   ├── euctwfreq.py
│       │           │   │   │   ├── euctwprober.py
│       │           │   │   │   ├── gb2312freq.py
│       │           │   │   │   ├── gb2312prober.py
│       │           │   │   │   ├── hebrewprober.py
│       │           │   │   │   ├── jisfreq.py
│       │           │   │   │   ├── johabfreq.py
│       │           │   │   │   ├── johabprober.py
│       │           │   │   │   ├── jpcntx.py
│       │           │   │   │   ├── langbulgarianmodel.py
│       │           │   │   │   ├── langgreekmodel.py
│       │           │   │   │   ├── langhebrewmodel.py
│       │           │   │   │   ├── langhungarianmodel.py
│       │           │   │   │   ├── langrussianmodel.py
│       │           │   │   │   ├── langthaimodel.py
│       │           │   │   │   ├── langturkishmodel.py
│       │           │   │   │   ├── latin1prober.py
│       │           │   │   │   ├── macromanprober.py
│       │           │   │   │   ├── mbcharsetprober.py
│       │           │   │   │   ├── mbcsgroupprober.py
│       │           │   │   │   ├── mbcssm.py
│       │           │   │   │   ├── metadata
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   └── languages.py
│       │           │   │   │   ├── resultdict.py
│       │           │   │   │   ├── sbcharsetprober.py
│       │           │   │   │   ├── sbcsgroupprober.py
│       │           │   │   │   ├── sjisprober.py
│       │           │   │   │   ├── universaldetector.py
│       │           │   │   │   ├── utf1632prober.py
│       │           │   │   │   ├── utf8prober.py
│       │           │   │   │   └── version.py
│       │           │   │   ├── colorama
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── ansi.py
│       │           │   │   │   ├── ansitowin32.py
│       │           │   │   │   ├── initialise.py
│       │           │   │   │   ├── tests
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── ansi_test.py
│       │           │   │   │   │   ├── ansitowin32_test.py
│       │           │   │   │   │   ├── initialise_test.py
│       │           │   │   │   │   ├── isatty_test.py
│       │           │   │   │   │   ├── utils.py
│       │           │   │   │   │   └── winterm_test.py
│       │           │   │   │   ├── win32.py
│       │           │   │   │   └── winterm.py
│       │           │   │   ├── distlib
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── compat.py
│       │           │   │   │   ├── database.py
│       │           │   │   │   ├── index.py
│       │           │   │   │   ├── locators.py
│       │           │   │   │   ├── manifest.py
│       │           │   │   │   ├── markers.py
│       │           │   │   │   ├── metadata.py
│       │           │   │   │   ├── resources.py
│       │           │   │   │   ├── scripts.py
│       │           │   │   │   ├── util.py
│       │           │   │   │   ├── version.py
│       │           │   │   │   └── wheel.py
│       │           │   │   ├── distro
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── __main__.py
│       │           │   │   │   └── distro.py
│       │           │   │   ├── idna
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── codec.py
│       │           │   │   │   ├── compat.py
│       │           │   │   │   ├── core.py
│       │           │   │   │   ├── idnadata.py
│       │           │   │   │   ├── intranges.py
│       │           │   │   │   ├── package_data.py
│       │           │   │   │   └── uts46data.py
│       │           │   │   ├── msgpack
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── exceptions.py
│       │           │   │   │   ├── ext.py
│       │           │   │   │   └── fallback.py
│       │           │   │   ├── packaging
│       │           │   │   │   ├── __about__.py
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _manylinux.py
│       │           │   │   │   ├── _musllinux.py
│       │           │   │   │   ├── _structures.py
│       │           │   │   │   ├── markers.py
│       │           │   │   │   ├── requirements.py
│       │           │   │   │   ├── specifiers.py
│       │           │   │   │   ├── tags.py
│       │           │   │   │   ├── utils.py
│       │           │   │   │   └── version.py
│       │           │   │   ├── pkg_resources
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── platformdirs
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── __main__.py
│       │           │   │   │   ├── android.py
│       │           │   │   │   ├── api.py
│       │           │   │   │   ├── macos.py
│       │           │   │   │   ├── unix.py
│       │           │   │   │   ├── version.py
│       │           │   │   │   └── windows.py
│       │           │   │   ├── pygments
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── __main__.py
│       │           │   │   │   ├── cmdline.py
│       │           │   │   │   ├── console.py
│       │           │   │   │   ├── filter.py
│       │           │   │   │   ├── filters
│       │           │   │   │   │   └── __init__.py
│       │           │   │   │   ├── formatter.py
│       │           │   │   │   ├── formatters
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _mapping.py
│       │           │   │   │   │   ├── bbcode.py
│       │           │   │   │   │   ├── groff.py
│       │           │   │   │   │   ├── html.py
│       │           │   │   │   │   ├── img.py
│       │           │   │   │   │   ├── irc.py
│       │           │   │   │   │   ├── latex.py
│       │           │   │   │   │   ├── other.py
│       │           │   │   │   │   ├── pangomarkup.py
│       │           │   │   │   │   ├── rtf.py
│       │           │   │   │   │   ├── svg.py
│       │           │   │   │   │   ├── terminal.py
│       │           │   │   │   │   └── terminal256.py
│       │           │   │   │   ├── lexer.py
│       │           │   │   │   ├── lexers
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _mapping.py
│       │           │   │   │   │   └── python.py
│       │           │   │   │   ├── modeline.py
│       │           │   │   │   ├── plugin.py
│       │           │   │   │   ├── regexopt.py
│       │           │   │   │   ├── scanner.py
│       │           │   │   │   ├── sphinxext.py
│       │           │   │   │   ├── style.py
│       │           │   │   │   ├── styles
│       │           │   │   │   │   └── __init__.py
│       │           │   │   │   ├── token.py
│       │           │   │   │   ├── unistring.py
│       │           │   │   │   └── util.py
│       │           │   │   ├── pyparsing
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── actions.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── core.py
│       │           │   │   │   ├── diagram
│       │           │   │   │   │   └── __init__.py
│       │           │   │   │   ├── exceptions.py
│       │           │   │   │   ├── helpers.py
│       │           │   │   │   ├── results.py
│       │           │   │   │   ├── testing.py
│       │           │   │   │   ├── unicode.py
│       │           │   │   │   └── util.py
│       │           │   │   ├── pyproject_hooks
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _compat.py
│       │           │   │   │   ├── _impl.py
│       │           │   │   │   └── _in_process
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       └── _in_process.py
│       │           │   │   ├── requests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── __version__.py
│       │           │   │   │   ├── _internal_utils.py
│       │           │   │   │   ├── adapters.py
│       │           │   │   │   ├── api.py
│       │           │   │   │   ├── auth.py
│       │           │   │   │   ├── certs.py
│       │           │   │   │   ├── compat.py
│       │           │   │   │   ├── cookies.py
│       │           │   │   │   ├── exceptions.py
│       │           │   │   │   ├── help.py
│       │           │   │   │   ├── hooks.py
│       │           │   │   │   ├── models.py
│       │           │   │   │   ├── packages.py
│       │           │   │   │   ├── sessions.py
│       │           │   │   │   ├── status_codes.py
│       │           │   │   │   ├── structures.py
│       │           │   │   │   └── utils.py
│       │           │   │   ├── resolvelib
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── compat
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   └── collections_abc.py
│       │           │   │   │   ├── providers.py
│       │           │   │   │   ├── reporters.py
│       │           │   │   │   ├── resolvers.py
│       │           │   │   │   └── structs.py
│       │           │   │   ├── rich
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── __main__.py
│       │           │   │   │   ├── _cell_widths.py
│       │           │   │   │   ├── _emoji_codes.py
│       │           │   │   │   ├── _emoji_replace.py
│       │           │   │   │   ├── _export_format.py
│       │           │   │   │   ├── _extension.py
│       │           │   │   │   ├── _fileno.py
│       │           │   │   │   ├── _inspect.py
│       │           │   │   │   ├── _log_render.py
│       │           │   │   │   ├── _loop.py
│       │           │   │   │   ├── _null_file.py
│       │           │   │   │   ├── _palettes.py
│       │           │   │   │   ├── _pick.py
│       │           │   │   │   ├── _ratio.py
│       │           │   │   │   ├── _spinners.py
│       │           │   │   │   ├── _stack.py
│       │           │   │   │   ├── _timer.py
│       │           │   │   │   ├── _win32_console.py
│       │           │   │   │   ├── _windows.py
│       │           │   │   │   ├── _windows_renderer.py
│       │           │   │   │   ├── _wrap.py
│       │           │   │   │   ├── abc.py
│       │           │   │   │   ├── align.py
│       │           │   │   │   ├── ansi.py
│       │           │   │   │   ├── bar.py
│       │           │   │   │   ├── box.py
│       │           │   │   │   ├── cells.py
│       │           │   │   │   ├── color.py
│       │           │   │   │   ├── color_triplet.py
│       │           │   │   │   ├── columns.py
│       │           │   │   │   ├── console.py
│       │           │   │   │   ├── constrain.py
│       │           │   │   │   ├── containers.py
│       │           │   │   │   ├── control.py
│       │           │   │   │   ├── default_styles.py
│       │           │   │   │   ├── diagnose.py
│       │           │   │   │   ├── emoji.py
│       │           │   │   │   ├── errors.py
│       │           │   │   │   ├── file_proxy.py
│       │           │   │   │   ├── filesize.py
│       │           │   │   │   ├── highlighter.py
│       │           │   │   │   ├── json.py
│       │           │   │   │   ├── jupyter.py
│       │           │   │   │   ├── layout.py
│       │           │   │   │   ├── live.py
│       │           │   │   │   ├── live_render.py
│       │           │   │   │   ├── logging.py
│       │           │   │   │   ├── markup.py
│       │           │   │   │   ├── measure.py
│       │           │   │   │   ├── padding.py
│       │           │   │   │   ├── pager.py
│       │           │   │   │   ├── palette.py
│       │           │   │   │   ├── panel.py
│       │           │   │   │   ├── pretty.py
│       │           │   │   │   ├── progress.py
│       │           │   │   │   ├── progress_bar.py
│       │           │   │   │   ├── prompt.py
│       │           │   │   │   ├── protocol.py
│       │           │   │   │   ├── region.py
│       │           │   │   │   ├── repr.py
│       │           │   │   │   ├── rule.py
│       │           │   │   │   ├── scope.py
│       │           │   │   │   ├── screen.py
│       │           │   │   │   ├── segment.py
│       │           │   │   │   ├── spinner.py
│       │           │   │   │   ├── status.py
│       │           │   │   │   ├── style.py
│       │           │   │   │   ├── styled.py
│       │           │   │   │   ├── syntax.py
│       │           │   │   │   ├── table.py
│       │           │   │   │   ├── terminal_theme.py
│       │           │   │   │   ├── text.py
│       │           │   │   │   ├── theme.py
│       │           │   │   │   ├── themes.py
│       │           │   │   │   ├── traceback.py
│       │           │   │   │   └── tree.py
│       │           │   │   ├── six.py
│       │           │   │   ├── tenacity
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _asyncio.py
│       │           │   │   │   ├── _utils.py
│       │           │   │   │   ├── after.py
│       │           │   │   │   ├── before.py
│       │           │   │   │   ├── before_sleep.py
│       │           │   │   │   ├── nap.py
│       │           │   │   │   ├── retry.py
│       │           │   │   │   ├── stop.py
│       │           │   │   │   ├── tornadoweb.py
│       │           │   │   │   └── wait.py
│       │           │   │   ├── tomli
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _parser.py
│       │           │   │   │   ├── _re.py
│       │           │   │   │   └── _types.py
│       │           │   │   ├── truststore
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _api.py
│       │           │   │   │   ├── _macos.py
│       │           │   │   │   ├── _openssl.py
│       │           │   │   │   ├── _ssl_constants.py
│       │           │   │   │   └── _windows.py
│       │           │   │   ├── typing_extensions.py
│       │           │   │   ├── urllib3
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _collections.py
│       │           │   │   │   ├── _version.py
│       │           │   │   │   ├── connection.py
│       │           │   │   │   ├── connectionpool.py
│       │           │   │   │   ├── contrib
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _appengine_environ.py
│       │           │   │   │   │   ├── _securetransport
│       │           │   │   │   │   │   ├── __init__.py
│       │           │   │   │   │   │   ├── bindings.py
│       │           │   │   │   │   │   └── low_level.py
│       │           │   │   │   │   ├── appengine.py
│       │           │   │   │   │   ├── ntlmpool.py
│       │           │   │   │   │   ├── pyopenssl.py
│       │           │   │   │   │   ├── securetransport.py
│       │           │   │   │   │   └── socks.py
│       │           │   │   │   ├── exceptions.py
│       │           │   │   │   ├── fields.py
│       │           │   │   │   ├── filepost.py
│       │           │   │   │   ├── packages
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── backports
│       │           │   │   │   │   │   ├── __init__.py
│       │           │   │   │   │   │   ├── makefile.py
│       │           │   │   │   │   │   └── weakref_finalize.py
│       │           │   │   │   │   └── six.py
│       │           │   │   │   ├── poolmanager.py
│       │           │   │   │   ├── request.py
│       │           │   │   │   ├── response.py
│       │           │   │   │   └── util
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── connection.py
│       │           │   │   │       ├── proxy.py
│       │           │   │   │       ├── queue.py
│       │           │   │   │       ├── request.py
│       │           │   │   │       ├── response.py
│       │           │   │   │       ├── retry.py
│       │           │   │   │       ├── ssl_.py
│       │           │   │   │       ├── ssl_match_hostname.py
│       │           │   │   │       ├── ssltransport.py
│       │           │   │   │       ├── timeout.py
│       │           │   │   │       ├── url.py
│       │           │   │   │       └── wait.py
│       │           │   │   ├── vendor.txt
│       │           │   │   └── webencodings
│       │           │   │       ├── __init__.py
│       │           │   │       ├── labels.py
│       │           │   │       ├── mklabels.py
│       │           │   │       ├── tests.py
│       │           │   │       └── x_user_defined.py
│       │           │   └── py.typed
│       │           ├── pip-24.0.dist-info
│       │           │   ├── AUTHORS.txt
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE.txt
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── REQUESTED
│       │           │   ├── WHEEL
│       │           │   ├── entry_points.txt
│       │           │   └── top_level.txt
│       │           ├── python_dateutil-2.9.0.post0.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── WHEEL
│       │           │   ├── top_level.txt
│       │           │   └── zip-safe
│       │           ├── pytz
│       │           │   ├── __init__.py
│       │           │   ├── exceptions.py
│       │           │   ├── lazy.py
│       │           │   ├── reference.py
│       │           │   ├── tzfile.py
│       │           │   ├── tzinfo.py
│       │           │   └── zoneinfo
│       │           │       ├── Africa
│       │           │       │   ├── Abidjan
│       │           │       │   ├── Accra
│       │           │       │   ├── Addis_Ababa
│       │           │       │   ├── Algiers
│       │           │       │   ├── Asmara
│       │           │       │   ├── Asmera
│       │           │       │   ├── Bamako
│       │           │       │   ├── Bangui
│       │           │       │   ├── Banjul
│       │           │       │   ├── Bissau
│       │           │       │   ├── Blantyre
│       │           │       │   ├── Brazzaville
│       │           │       │   ├── Bujumbura
│       │           │       │   ├── Cairo
│       │           │       │   ├── Casablanca
│       │           │       │   ├── Ceuta
│       │           │       │   ├── Conakry
│       │           │       │   ├── Dakar
│       │           │       │   ├── Dar_es_Salaam
│       │           │       │   ├── Djibouti
│       │           │       │   ├── Douala
│       │           │       │   ├── El_Aaiun
│       │           │       │   ├── Freetown
│       │           │       │   ├── Gaborone
│       │           │       │   ├── Harare
│       │           │       │   ├── Johannesburg
│       │           │       │   ├── Juba
│       │           │       │   ├── Kampala
│       │           │       │   ├── Khartoum
│       │           │       │   ├── Kigali
│       │           │       │   ├── Kinshasa
│       │           │       │   ├── Lagos
│       │           │       │   ├── Libreville
│       │           │       │   ├── Lome
│       │           │       │   ├── Luanda
│       │           │       │   ├── Lubumbashi
│       │           │       │   ├── Lusaka
│       │           │       │   ├── Malabo
│       │           │       │   ├── Maputo
│       │           │       │   ├── Maseru
│       │           │       │   ├── Mbabane
│       │           │       │   ├── Mogadishu
│       │           │       │   ├── Monrovia
│       │           │       │   ├── Nairobi
│       │           │       │   ├── Ndjamena
│       │           │       │   ├── Niamey
│       │           │       │   ├── Nouakchott
│       │           │       │   ├── Ouagadougou
│       │           │       │   ├── Porto-Novo
│       │           │       │   ├── Sao_Tome
│       │           │       │   ├── Timbuktu
│       │           │       │   ├── Tripoli
│       │           │       │   ├── Tunis
│       │           │       │   └── Windhoek
│       │           │       ├── America
│       │           │       │   ├── Adak
│       │           │       │   ├── Anchorage
│       │           │       │   ├── Anguilla
│       │           │       │   ├── Antigua
│       │           │       │   ├── Araguaina
│       │           │       │   ├── Argentina
│       │           │       │   │   ├── Buenos_Aires
│       │           │       │   │   ├── Catamarca
│       │           │       │   │   ├── ComodRivadavia
│       │           │       │   │   ├── Cordoba
│       │           │       │   │   ├── Jujuy
│       │           │       │   │   ├── La_Rioja
│       │           │       │   │   ├── Mendoza
│       │           │       │   │   ├── Rio_Gallegos
│       │           │       │   │   ├── Salta
│       │           │       │   │   ├── San_Juan
│       │           │       │   │   ├── San_Luis
│       │           │       │   │   ├── Tucuman
│       │           │       │   │   └── Ushuaia
│       │           │       │   ├── Aruba
│       │           │       │   ├── Asuncion
│       │           │       │   ├── Atikokan
│       │           │       │   ├── Atka
│       │           │       │   ├── Bahia
│       │           │       │   ├── Bahia_Banderas
│       │           │       │   ├── Barbados
│       │           │       │   ├── Belem
│       │           │       │   ├── Belize
│       │           │       │   ├── Blanc-Sablon
│       │           │       │   ├── Boa_Vista
│       │           │       │   ├── Bogota
│       │           │       │   ├── Boise
│       │           │       │   ├── Buenos_Aires
│       │           │       │   ├── Cambridge_Bay
│       │           │       │   ├── Campo_Grande
│       │           │       │   ├── Cancun
│       │           │       │   ├── Caracas
│       │           │       │   ├── Catamarca
│       │           │       │   ├── Cayenne
│       │           │       │   ├── Cayman
│       │           │       │   ├── Chicago
│       │           │       │   ├── Chihuahua
│       │           │       │   ├── Ciudad_Juarez
│       │           │       │   ├── Coral_Harbour
│       │           │       │   ├── Cordoba
│       │           │       │   ├── Costa_Rica
│       │           │       │   ├── Coyhaique
│       │           │       │   ├── Creston
│       │           │       │   ├── Cuiaba
│       │           │       │   ├── Curacao
│       │           │       │   ├── Danmarkshavn
│       │           │       │   ├── Dawson
│       │           │       │   ├── Dawson_Creek
│       │           │       │   ├── Denver
│       │           │       │   ├── Detroit
│       │           │       │   ├── Dominica
│       │           │       │   ├── Edmonton
│       │           │       │   ├── Eirunepe
│       │           │       │   ├── El_Salvador
│       │           │       │   ├── Ensenada
│       │           │       │   ├── Fort_Nelson
│       │           │       │   ├── Fort_Wayne
│       │           │       │   ├── Fortaleza
│       │           │       │   ├── Glace_Bay
│       │           │       │   ├── Godthab
│       │           │       │   ├── Goose_Bay
│       │           │       │   ├── Grand_Turk
│       │           │       │   ├── Grenada
│       │           │       │   ├── Guadeloupe
│       │           │       │   ├── Guatemala
│       │           │       │   ├── Guayaquil
│       │           │       │   ├── Guyana
│       │           │       │   ├── Halifax
│       │           │       │   ├── Havana
│       │           │       │   ├── Hermosillo
│       │           │       │   ├── Indiana
│       │           │       │   │   ├── Indianapolis
│       │           │       │   │   ├── Knox
│       │           │       │   │   ├── Marengo
│       │           │       │   │   ├── Petersburg
│       │           │       │   │   ├── Tell_City
│       │           │       │   │   ├── Vevay
│       │           │       │   │   ├── Vincennes
│       │           │       │   │   └── Winamac
│       │           │       │   ├── Indianapolis
│       │           │       │   ├── Inuvik
│       │           │       │   ├── Iqaluit
│       │           │       │   ├── Jamaica
│       │           │       │   ├── Jujuy
│       │           │       │   ├── Juneau
│       │           │       │   ├── Kentucky
│       │           │       │   │   ├── Louisville
│       │           │       │   │   └── Monticello
│       │           │       │   ├── Knox_IN
│       │           │       │   ├── Kralendijk
│       │           │       │   ├── La_Paz
│       │           │       │   ├── Lima
│       │           │       │   ├── Los_Angeles
│       │           │       │   ├── Louisville
│       │           │       │   ├── Lower_Princes
│       │           │       │   ├── Maceio
│       │           │       │   ├── Managua
│       │           │       │   ├── Manaus
│       │           │       │   ├── Marigot
│       │           │       │   ├── Martinique
│       │           │       │   ├── Matamoros
│       │           │       │   ├── Mazatlan
│       │           │       │   ├── Mendoza
│       │           │       │   ├── Menominee
│       │           │       │   ├── Merida
│       │           │       │   ├── Metlakatla
│       │           │       │   ├── Mexico_City
│       │           │       │   ├── Miquelon
│       │           │       │   ├── Moncton
│       │           │       │   ├── Monterrey
│       │           │       │   ├── Montevideo
│       │           │       │   ├── Montreal
│       │           │       │   ├── Montserrat
│       │           │       │   ├── Nassau
│       │           │       │   ├── New_York
│       │           │       │   ├── Nipigon
│       │           │       │   ├── Nome
│       │           │       │   ├── Noronha
│       │           │       │   ├── North_Dakota
│       │           │       │   │   ├── Beulah
│       │           │       │   │   ├── Center
│       │           │       │   │   └── New_Salem
│       │           │       │   ├── Nuuk
│       │           │       │   ├── Ojinaga
│       │           │       │   ├── Panama
│       │           │       │   ├── Pangnirtung
│       │           │       │   ├── Paramaribo
│       │           │       │   ├── Phoenix
│       │           │       │   ├── Port-au-Prince
│       │           │       │   ├── Port_of_Spain
│       │           │       │   ├── Porto_Acre
│       │           │       │   ├── Porto_Velho
│       │           │       │   ├── Puerto_Rico
│       │           │       │   ├── Punta_Arenas
│       │           │       │   ├── Rainy_River
│       │           │       │   ├── Rankin_Inlet
│       │           │       │   ├── Recife
│       │           │       │   ├── Regina
│       │           │       │   ├── Resolute
│       │           │       │   ├── Rio_Branco
│       │           │       │   ├── Rosario
│       │           │       │   ├── Santa_Isabel
│       │           │       │   ├── Santarem
│       │           │       │   ├── Santiago
│       │           │       │   ├── Santo_Domingo
│       │           │       │   ├── Sao_Paulo
│       │           │       │   ├── Scoresbysund
│       │           │       │   ├── Shiprock
│       │           │       │   ├── Sitka
│       │           │       │   ├── St_Barthelemy
│       │           │       │   ├── St_Johns
│       │           │       │   ├── St_Kitts
│       │           │       │   ├── St_Lucia
│       │           │       │   ├── St_Thomas
│       │           │       │   ├── St_Vincent
│       │           │       │   ├── Swift_Current
│       │           │       │   ├── Tegucigalpa
│       │           │       │   ├── Thule
│       │           │       │   ├── Thunder_Bay
│       │           │       │   ├── Tijuana
│       │           │       │   ├── Toronto
│       │           │       │   ├── Tortola
│       │           │       │   ├── Vancouver
│       │           │       │   ├── Virgin
│       │           │       │   ├── Whitehorse
│       │           │       │   ├── Winnipeg
│       │           │       │   ├── Yakutat
│       │           │       │   └── Yellowknife
│       │           │       ├── Antarctica
│       │           │       │   ├── Casey
│       │           │       │   ├── Davis
│       │           │       │   ├── DumontDUrville
│       │           │       │   ├── Macquarie
│       │           │       │   ├── Mawson
│       │           │       │   ├── McMurdo
│       │           │       │   ├── Palmer
│       │           │       │   ├── Rothera
│       │           │       │   ├── South_Pole
│       │           │       │   ├── Syowa
│       │           │       │   ├── Troll
│       │           │       │   └── Vostok
│       │           │       ├── Arctic
│       │           │       │   └── Longyearbyen
│       │           │       ├── Asia
│       │           │       │   ├── Aden
│       │           │       │   ├── Almaty
│       │           │       │   ├── Amman
│       │           │       │   ├── Anadyr
│       │           │       │   ├── Aqtau
│       │           │       │   ├── Aqtobe
│       │           │       │   ├── Ashgabat
│       │           │       │   ├── Ashkhabad
│       │           │       │   ├── Atyrau
│       │           │       │   ├── Baghdad
│       │           │       │   ├── Bahrain
│       │           │       │   ├── Baku
│       │           │       │   ├── Bangkok
│       │           │       │   ├── Barnaul
│       │           │       │   ├── Beirut
│       │           │       │   ├── Bishkek
│       │           │       │   ├── Brunei
│       │           │       │   ├── Calcutta
│       │           │       │   ├── Chita
│       │           │       │   ├── Choibalsan
│       │           │       │   ├── Chongqing
│       │           │       │   ├── Chungking
│       │           │       │   ├── Colombo
│       │           │       │   ├── Dacca
│       │           │       │   ├── Damascus
│       │           │       │   ├── Dhaka
│       │           │       │   ├── Dili
│       │           │       │   ├── Dubai
│       │           │       │   ├── Dushanbe
│       │           │       │   ├── Famagusta
│       │           │       │   ├── Gaza
│       │           │       │   ├── Harbin
│       │           │       │   ├── Hebron
│       │           │       │   ├── Ho_Chi_Minh
│       │           │       │   ├── Hong_Kong
│       │           │       │   ├── Hovd
│       │           │       │   ├── Irkutsk
│       │           │       │   ├── Istanbul
│       │           │       │   ├── Jakarta
│       │           │       │   ├── Jayapura
│       │           │       │   ├── Jerusalem
│       │           │       │   ├── Kabul
│       │           │       │   ├── Kamchatka
│       │           │       │   ├── Karachi
│       │           │       │   ├── Kashgar
│       │           │       │   ├── Kathmandu
│       │           │       │   ├── Katmandu
│       │           │       │   ├── Khandyga
│       │           │       │   ├── Kolkata
│       │           │       │   ├── Krasnoyarsk
│       │           │       │   ├── Kuala_Lumpur
│       │           │       │   ├── Kuching
│       │           │       │   ├── Kuwait
│       │           │       │   ├── Macao
│       │           │       │   ├── Macau
│       │           │       │   ├── Magadan
│       │           │       │   ├── Makassar
│       │           │       │   ├── Manila
│       │           │       │   ├── Muscat
│       │           │       │   ├── Nicosia
│       │           │       │   ├── Novokuznetsk
│       │           │       │   ├── Novosibirsk
│       │           │       │   ├── Omsk
│       │           │       │   ├── Oral
│       │           │       │   ├── Phnom_Penh
│       │           │       │   ├── Pontianak
│       │           │       │   ├── Pyongyang
│       │           │       │   ├── Qatar
│       │           │       │   ├── Qostanay
│       │           │       │   ├── Qyzylorda
│       │           │       │   ├── Rangoon
│       │           │       │   ├── Riyadh
│       │           │       │   ├── Saigon
│       │           │       │   ├── Sakhalin
│       │           │       │   ├── Samarkand
│       │           │       │   ├── Seoul
│       │           │       │   ├── Shanghai
│       │           │       │   ├── Singapore
│       │           │       │   ├── Srednekolymsk
│       │           │       │   ├── Taipei
│       │           │       │   ├── Tashkent
│       │           │       │   ├── Tbilisi
│       │           │       │   ├── Tehran
│       │           │       │   ├── Tel_Aviv
│       │           │       │   ├── Thimbu
│       │           │       │   ├── Thimphu
│       │           │       │   ├── Tokyo
│       │           │       │   ├── Tomsk
│       │           │       │   ├── Ujung_Pandang
│       │           │       │   ├── Ulaanbaatar
│       │           │       │   ├── Ulan_Bator
│       │           │       │   ├── Urumqi
│       │           │       │   ├── Ust-Nera
│       │           │       │   ├── Vientiane
│       │           │       │   ├── Vladivostok
│       │           │       │   ├── Yakutsk
│       │           │       │   ├── Yangon
│       │           │       │   ├── Yekaterinburg
│       │           │       │   └── Yerevan
│       │           │       ├── Atlantic
│       │           │       │   ├── Azores
│       │           │       │   ├── Bermuda
│       │           │       │   ├── Canary
│       │           │       │   ├── Cape_Verde
│       │           │       │   ├── Faeroe
│       │           │       │   ├── Faroe
│       │           │       │   ├── Jan_Mayen
│       │           │       │   ├── Madeira
│       │           │       │   ├── Reykjavik
│       │           │       │   ├── South_Georgia
│       │           │       │   ├── St_Helena
│       │           │       │   └── Stanley
│       │           │       ├── Australia
│       │           │       │   ├── ACT
│       │           │       │   ├── Adelaide
│       │           │       │   ├── Brisbane
│       │           │       │   ├── Broken_Hill
│       │           │       │   ├── Canberra
│       │           │       │   ├── Currie
│       │           │       │   ├── Darwin
│       │           │       │   ├── Eucla
│       │           │       │   ├── Hobart
│       │           │       │   ├── LHI
│       │           │       │   ├── Lindeman
│       │           │       │   ├── Lord_Howe
│       │           │       │   ├── Melbourne
│       │           │       │   ├── NSW
│       │           │       │   ├── North
│       │           │       │   ├── Perth
│       │           │       │   ├── Queensland
│       │           │       │   ├── South
│       │           │       │   ├── Sydney
│       │           │       │   ├── Tasmania
│       │           │       │   ├── Victoria
│       │           │       │   ├── West
│       │           │       │   └── Yancowinna
│       │           │       ├── Brazil
│       │           │       │   ├── Acre
│       │           │       │   ├── DeNoronha
│       │           │       │   ├── East
│       │           │       │   └── West
│       │           │       ├── CET
│       │           │       ├── CST6CDT
│       │           │       ├── Canada
│       │           │       │   ├── Atlantic
│       │           │       │   ├── Central
│       │           │       │   ├── Eastern
│       │           │       │   ├── Mountain
│       │           │       │   ├── Newfoundland
│       │           │       │   ├── Pacific
│       │           │       │   ├── Saskatchewan
│       │           │       │   └── Yukon
│       │           │       ├── Chile
│       │           │       │   ├── Continental
│       │           │       │   └── EasterIsland
│       │           │       ├── Cuba
│       │           │       ├── EET
│       │           │       ├── EST
│       │           │       ├── EST5EDT
│       │           │       ├── Egypt
│       │           │       ├── Eire
│       │           │       ├── Etc
│       │           │       │   ├── GMT
│       │           │       │   ├── GMT+0
│       │           │       │   ├── GMT+1
│       │           │       │   ├── GMT+10
│       │           │       │   ├── GMT+11
│       │           │       │   ├── GMT+12
│       │           │       │   ├── GMT+2
│       │           │       │   ├── GMT+3
│       │           │       │   ├── GMT+4
│       │           │       │   ├── GMT+5
│       │           │       │   ├── GMT+6
│       │           │       │   ├── GMT+7
│       │           │       │   ├── GMT+8
│       │           │       │   ├── GMT+9
│       │           │       │   ├── GMT-0
│       │           │       │   ├── GMT-1
│       │           │       │   ├── GMT-10
│       │           │       │   ├── GMT-11
│       │           │       │   ├── GMT-12
│       │           │       │   ├── GMT-13
│       │           │       │   ├── GMT-14
│       │           │       │   ├── GMT-2
│       │           │       │   ├── GMT-3
│       │           │       │   ├── GMT-4
│       │           │       │   ├── GMT-5
│       │           │       │   ├── GMT-6
│       │           │       │   ├── GMT-7
│       │           │       │   ├── GMT-8
│       │           │       │   ├── GMT-9
│       │           │       │   ├── GMT0
│       │           │       │   ├── Greenwich
│       │           │       │   ├── UCT
│       │           │       │   ├── UTC
│       │           │       │   ├── Universal
│       │           │       │   └── Zulu
│       │           │       ├── Europe
│       │           │       │   ├── Amsterdam
│       │           │       │   ├── Andorra
│       │           │       │   ├── Astrakhan
│       │           │       │   ├── Athens
│       │           │       │   ├── Belfast
│       │           │       │   ├── Belgrade
│       │           │       │   ├── Berlin
│       │           │       │   ├── Bratislava
│       │           │       │   ├── Brussels
│       │           │       │   ├── Bucharest
│       │           │       │   ├── Budapest
│       │           │       │   ├── Busingen
│       │           │       │   ├── Chisinau
│       │           │       │   ├── Copenhagen
│       │           │       │   ├── Dublin
│       │           │       │   ├── Gibraltar
│       │           │       │   ├── Guernsey
│       │           │       │   ├── Helsinki
│       │           │       │   ├── Isle_of_Man
│       │           │       │   ├── Istanbul
│       │           │       │   ├── Jersey
│       │           │       │   ├── Kaliningrad
│       │           │       │   ├── Kiev
│       │           │       │   ├── Kirov
│       │           │       │   ├── Kyiv
│       │           │       │   ├── Lisbon
│       │           │       │   ├── Ljubljana
│       │           │       │   ├── London
│       │           │       │   ├── Luxembourg
│       │           │       │   ├── Madrid
│       │           │       │   ├── Malta
│       │           │       │   ├── Mariehamn
│       │           │       │   ├── Minsk
│       │           │       │   ├── Monaco
│       │           │       │   ├── Moscow
│       │           │       │   ├── Nicosia
│       │           │       │   ├── Oslo
│       │           │       │   ├── Paris
│       │           │       │   ├── Podgorica
│       │           │       │   ├── Prague
│       │           │       │   ├── Riga
│       │           │       │   ├── Rome
│       │           │       │   ├── Samara
│       │           │       │   ├── San_Marino
│       │           │       │   ├── Sarajevo
│       │           │       │   ├── Saratov
│       │           │       │   ├── Simferopol
│       │           │       │   ├── Skopje
│       │           │       │   ├── Sofia
│       │           │       │   ├── Stockholm
│       │           │       │   ├── Tallinn
│       │           │       │   ├── Tirane
│       │           │       │   ├── Tiraspol
│       │           │       │   ├── Ulyanovsk
│       │           │       │   ├── Uzhgorod
│       │           │       │   ├── Vaduz
│       │           │       │   ├── Vatican
│       │           │       │   ├── Vienna
│       │           │       │   ├── Vilnius
│       │           │       │   ├── Volgograd
│       │           │       │   ├── Warsaw
│       │           │       │   ├── Zagreb
│       │           │       │   ├── Zaporozhye
│       │           │       │   └── Zurich
│       │           │       ├── Factory
│       │           │       ├── GB
│       │           │       ├── GB-Eire
│       │           │       ├── GMT
│       │           │       ├── GMT+0
│       │           │       ├── GMT-0
│       │           │       ├── GMT0
│       │           │       ├── Greenwich
│       │           │       ├── HST
│       │           │       ├── Hongkong
│       │           │       ├── Iceland
│       │           │       ├── Indian
│       │           │       │   ├── Antananarivo
│       │           │       │   ├── Chagos
│       │           │       │   ├── Christmas
│       │           │       │   ├── Cocos
│       │           │       │   ├── Comoro
│       │           │       │   ├── Kerguelen
│       │           │       │   ├── Mahe
│       │           │       │   ├── Maldives
│       │           │       │   ├── Mauritius
│       │           │       │   ├── Mayotte
│       │           │       │   └── Reunion
│       │           │       ├── Iran
│       │           │       ├── Israel
│       │           │       ├── Jamaica
│       │           │       ├── Japan
│       │           │       ├── Kwajalein
│       │           │       ├── Libya
│       │           │       ├── MET
│       │           │       ├── MST
│       │           │       ├── MST7MDT
│       │           │       ├── Mexico
│       │           │       │   ├── BajaNorte
│       │           │       │   ├── BajaSur
│       │           │       │   └── General
│       │           │       ├── NZ
│       │           │       ├── NZ-CHAT
│       │           │       ├── Navajo
│       │           │       ├── PRC
│       │           │       ├── PST8PDT
│       │           │       ├── Pacific
│       │           │       │   ├── Apia
│       │           │       │   ├── Auckland
│       │           │       │   ├── Bougainville
│       │           │       │   ├── Chatham
│       │           │       │   ├── Chuuk
│       │           │       │   ├── Easter
│       │           │       │   ├── Efate
│       │           │       │   ├── Enderbury
│       │           │       │   ├── Fakaofo
│       │           │       │   ├── Fiji
│       │           │       │   ├── Funafuti
│       │           │       │   ├── Galapagos
│       │           │       │   ├── Gambier
│       │           │       │   ├── Guadalcanal
│       │           │       │   ├── Guam
│       │           │       │   ├── Honolulu
│       │           │       │   ├── Johnston
│       │           │       │   ├── Kanton
│       │           │       │   ├── Kiritimati
│       │           │       │   ├── Kosrae
│       │           │       │   ├── Kwajalein
│       │           │       │   ├── Majuro
│       │           │       │   ├── Marquesas
│       │           │       │   ├── Midway
│       │           │       │   ├── Nauru
│       │           │       │   ├── Niue
│       │           │       │   ├── Norfolk
│       │           │       │   ├── Noumea
│       │           │       │   ├── Pago_Pago
│       │           │       │   ├── Palau
│       │           │       │   ├── Pitcairn
│       │           │       │   ├── Pohnpei
│       │           │       │   ├── Ponape
│       │           │       │   ├── Port_Moresby
│       │           │       │   ├── Rarotonga
│       │           │       │   ├── Saipan
│       │           │       │   ├── Samoa
│       │           │       │   ├── Tahiti
│       │           │       │   ├── Tarawa
│       │           │       │   ├── Tongatapu
│       │           │       │   ├── Truk
│       │           │       │   ├── Wake
│       │           │       │   ├── Wallis
│       │           │       │   └── Yap
│       │           │       ├── Poland
│       │           │       ├── Portugal
│       │           │       ├── ROC
│       │           │       ├── ROK
│       │           │       ├── Singapore
│       │           │       ├── Turkey
│       │           │       ├── UCT
│       │           │       ├── US
│       │           │       │   ├── Alaska
│       │           │       │   ├── Aleutian
│       │           │       │   ├── Arizona
│       │           │       │   ├── Central
│       │           │       │   ├── East-Indiana
│       │           │       │   ├── Eastern
│       │           │       │   ├── Hawaii
│       │           │       │   ├── Indiana-Starke
│       │           │       │   ├── Michigan
│       │           │       │   ├── Mountain
│       │           │       │   ├── Pacific
│       │           │       │   └── Samoa
│       │           │       ├── UTC
│       │           │       ├── Universal
│       │           │       ├── W-SU
│       │           │       ├── WET
│       │           │       ├── Zulu
│       │           │       ├── iso3166.tab
│       │           │       ├── leapseconds
│       │           │       ├── tzdata.zi
│       │           │       ├── zone.tab
│       │           │       ├── zone1970.tab
│       │           │       └── zonenow.tab
│       │           ├── pytz-2026.1.post1.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE.txt
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── WHEEL
│       │           │   ├── top_level.txt
│       │           │   └── zip-safe
│       │           ├── scikit_learn-1.6.1.dist-info
│       │           │   ├── COPYING
│       │           │   ├── INSTALLER
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── REQUESTED
│       │           │   └── WHEEL
│       │           ├── scikit_learn.libs
│       │           │   └── libgomp-a34b3233.so.1.0.0
│       │           ├── scipy
│       │           │   ├── __config__.py
│       │           │   ├── __init__.py
│       │           │   ├── _cyutility.cpython-312-x86_64-linux-gnu.so
│       │           │   ├── _distributor_init.py
│       │           │   ├── _lib
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _array_api.py
│       │           │   │   ├── _array_api_compat_vendor.py
│       │           │   │   ├── _array_api_docs_tables.py
│       │           │   │   ├── _array_api_no_0d.py
│       │           │   │   ├── _array_api_override.py
│       │           │   │   ├── _bunch.py
│       │           │   │   ├── _ccallback.py
│       │           │   │   ├── _ccallback_c.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _disjoint_set.py
│       │           │   │   ├── _docscrape.py
│       │           │   │   ├── _elementwise_iterative_method.py
│       │           │   │   ├── _fpumode.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _gcutils.py
│       │           │   │   ├── _pep440.py
│       │           │   │   ├── _public_api.py
│       │           │   │   ├── _sparse.py
│       │           │   │   ├── _test_ccallback.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _test_deprecation_call.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _test_deprecation_def.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _testutils.py
│       │           │   │   ├── _tmpdirs.py
│       │           │   │   ├── _uarray
│       │           │   │   │   ├── LICENSE
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _backend.py
│       │           │   │   │   └── _uarray.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _util.py
│       │           │   │   ├── array_api_compat
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _internal.py
│       │           │   │   │   ├── common
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _aliases.py
│       │           │   │   │   │   ├── _fft.py
│       │           │   │   │   │   ├── _helpers.py
│       │           │   │   │   │   ├── _linalg.py
│       │           │   │   │   │   └── _typing.py
│       │           │   │   │   ├── cupy
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _aliases.py
│       │           │   │   │   │   ├── _info.py
│       │           │   │   │   │   ├── _typing.py
│       │           │   │   │   │   ├── fft.py
│       │           │   │   │   │   └── linalg.py
│       │           │   │   │   ├── dask
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   └── array
│       │           │   │   │   │       ├── __init__.py
│       │           │   │   │   │       ├── _aliases.py
│       │           │   │   │   │       ├── _info.py
│       │           │   │   │   │       ├── fft.py
│       │           │   │   │   │       └── linalg.py
│       │           │   │   │   ├── numpy
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _aliases.py
│       │           │   │   │   │   ├── _info.py
│       │           │   │   │   │   ├── _typing.py
│       │           │   │   │   │   ├── fft.py
│       │           │   │   │   │   └── linalg.py
│       │           │   │   │   └── torch
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── _aliases.py
│       │           │   │   │       ├── _info.py
│       │           │   │   │       ├── _typing.py
│       │           │   │   │       ├── fft.py
│       │           │   │   │       └── linalg.py
│       │           │   │   ├── array_api_extra
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _delegation.py
│       │           │   │   │   ├── _lib
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _at.py
│       │           │   │   │   │   ├── _backends.py
│       │           │   │   │   │   ├── _funcs.py
│       │           │   │   │   │   ├── _lazy.py
│       │           │   │   │   │   ├── _testing.py
│       │           │   │   │   │   └── _utils
│       │           │   │   │   │       ├── __init__.py
│       │           │   │   │   │       ├── _compat.py
│       │           │   │   │   │       ├── _compat.pyi
│       │           │   │   │   │       ├── _helpers.py
│       │           │   │   │   │       ├── _typing.py
│       │           │   │   │   │       └── _typing.pyi
│       │           │   │   │   └── testing.py
│       │           │   │   ├── cobyqa
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── framework.py
│       │           │   │   │   ├── main.py
│       │           │   │   │   ├── models.py
│       │           │   │   │   ├── problem.py
│       │           │   │   │   ├── settings.py
│       │           │   │   │   ├── subsolvers
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── geometry.py
│       │           │   │   │   │   └── optim.py
│       │           │   │   │   └── utils
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── exceptions.py
│       │           │   │   │       ├── math.py
│       │           │   │   │       └── versions.py
│       │           │   │   ├── deprecation.py
│       │           │   │   ├── doccer.py
│       │           │   │   ├── messagestream.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── pyprima
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── cobyla
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── cobyla.py
│       │           │   │   │   │   ├── cobylb.py
│       │           │   │   │   │   ├── geometry.py
│       │           │   │   │   │   ├── initialize.py
│       │           │   │   │   │   ├── trustregion.py
│       │           │   │   │   │   └── update.py
│       │           │   │   │   └── common
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── _bounds.py
│       │           │   │   │       ├── _linear_constraints.py
│       │           │   │   │       ├── _nonlinear_constraints.py
│       │           │   │   │       ├── _project.py
│       │           │   │   │       ├── checkbreak.py
│       │           │   │   │       ├── consts.py
│       │           │   │   │       ├── evaluate.py
│       │           │   │   │       ├── history.py
│       │           │   │   │       ├── infos.py
│       │           │   │   │       ├── linalg.py
│       │           │   │   │       ├── message.py
│       │           │   │   │       ├── powalg.py
│       │           │   │   │       ├── preproc.py
│       │           │   │   │       ├── present.py
│       │           │   │   │       ├── ratio.py
│       │           │   │   │       ├── redrho.py
│       │           │   │   │       └── selectx.py
│       │           │   │   ├── tests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test__gcutils.py
│       │           │   │   │   ├── test__pep440.py
│       │           │   │   │   ├── test__testutils.py
│       │           │   │   │   ├── test__util.py
│       │           │   │   │   ├── test_array_api.py
│       │           │   │   │   ├── test_bunch.py
│       │           │   │   │   ├── test_ccallback.py
│       │           │   │   │   ├── test_config.py
│       │           │   │   │   ├── test_deprecation.py
│       │           │   │   │   ├── test_doccer.py
│       │           │   │   │   ├── test_import_cycles.py
│       │           │   │   │   ├── test_public_api.py
│       │           │   │   │   ├── test_scipy_version.py
│       │           │   │   │   ├── test_tmpdirs.py
│       │           │   │   │   └── test_warnings.py
│       │           │   │   └── uarray.py
│       │           │   ├── cluster
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _hierarchy.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _optimal_leaf_ordering.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _vq.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── hierarchy.py
│       │           │   │   ├── tests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── hierarchy_test_data.py
│       │           │   │   │   ├── test_disjoint_set.py
│       │           │   │   │   ├── test_hierarchy.py
│       │           │   │   │   └── test_vq.py
│       │           │   │   └── vq.py
│       │           │   ├── conftest.py
│       │           │   ├── constants
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _codata.py
│       │           │   │   ├── _constants.py
│       │           │   │   ├── codata.py
│       │           │   │   ├── constants.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_codata.py
│       │           │   │       └── test_constants.py
│       │           │   ├── datasets
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _download_all.py
│       │           │   │   ├── _fetchers.py
│       │           │   │   ├── _registry.py
│       │           │   │   ├── _utils.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       └── test_data.py
│       │           │   ├── differentiate
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _differentiate.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       └── test_differentiate.py
│       │           │   ├── fft
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _backend.py
│       │           │   │   ├── _basic.py
│       │           │   │   ├── _basic_backend.py
│       │           │   │   ├── _debug_backends.py
│       │           │   │   ├── _fftlog.py
│       │           │   │   ├── _fftlog_backend.py
│       │           │   │   ├── _helper.py
│       │           │   │   ├── _pocketfft
│       │           │   │   │   ├── LICENSE.md
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── basic.py
│       │           │   │   │   ├── helper.py
│       │           │   │   │   ├── pypocketfft.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── realtransforms.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── test_basic.py
│       │           │   │   │       └── test_real_transforms.py
│       │           │   │   ├── _realtransforms.py
│       │           │   │   ├── _realtransforms_backend.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── mock_backend.py
│       │           │   │       ├── test_backend.py
│       │           │   │       ├── test_basic.py
│       │           │   │       ├── test_fftlog.py
│       │           │   │       ├── test_helper.py
│       │           │   │       ├── test_multithreading.py
│       │           │   │       └── test_real_transforms.py
│       │           │   ├── fftpack
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _basic.py
│       │           │   │   ├── _helper.py
│       │           │   │   ├── _pseudo_diffs.py
│       │           │   │   ├── _realtransforms.py
│       │           │   │   ├── basic.py
│       │           │   │   ├── convolve.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── helper.py
│       │           │   │   ├── pseudo_diffs.py
│       │           │   │   ├── realtransforms.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── fftw_double_ref.npz
│       │           │   │       ├── fftw_longdouble_ref.npz
│       │           │   │       ├── fftw_single_ref.npz
│       │           │   │       ├── test.npz
│       │           │   │       ├── test_basic.py
│       │           │   │       ├── test_helper.py
│       │           │   │       ├── test_import.py
│       │           │   │       ├── test_pseudo_diffs.py
│       │           │   │       └── test_real_transforms.py
│       │           │   ├── integrate
│       │           │   │   ├── LICENSE_DOP
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _bvp.py
│       │           │   │   ├── _cubature.py
│       │           │   │   ├── _dop.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _ivp
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── base.py
│       │           │   │   │   ├── bdf.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── dop853_coefficients.py
│       │           │   │   │   ├── ivp.py
│       │           │   │   │   ├── lsoda.py
│       │           │   │   │   ├── radau.py
│       │           │   │   │   ├── rk.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── test_ivp.py
│       │           │   │   │       └── test_rk.py
│       │           │   │   ├── _lebedev.py
│       │           │   │   ├── _ode.py
│       │           │   │   ├── _odepack.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _odepack_py.py
│       │           │   │   ├── _quad_vec.py
│       │           │   │   ├── _quadpack.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _quadpack_py.py
│       │           │   │   ├── _quadrature.py
│       │           │   │   ├── _rules
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _base.py
│       │           │   │   │   ├── _gauss_kronrod.py
│       │           │   │   │   ├── _gauss_legendre.py
│       │           │   │   │   └── _genz_malik.py
│       │           │   │   ├── _tanhsinh.py
│       │           │   │   ├── _test_multivariate.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _vode.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── dop.py
│       │           │   │   ├── lsoda.py
│       │           │   │   ├── odepack.py
│       │           │   │   ├── quadpack.py
│       │           │   │   ├── tests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test__quad_vec.py
│       │           │   │   │   ├── test_banded_ode_solvers.py
│       │           │   │   │   ├── test_bvp.py
│       │           │   │   │   ├── test_cubature.py
│       │           │   │   │   ├── test_integrate.py
│       │           │   │   │   ├── test_quadpack.py
│       │           │   │   │   ├── test_quadrature.py
│       │           │   │   │   └── test_tanhsinh.py
│       │           │   │   └── vode.py
│       │           │   ├── interpolate
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _bary_rational.py
│       │           │   │   ├── _bsplines.py
│       │           │   │   ├── _cubic.py
│       │           │   │   ├── _dfitpack.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _dierckx.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _fitpack.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _fitpack2.py
│       │           │   │   ├── _fitpack_impl.py
│       │           │   │   ├── _fitpack_py.py
│       │           │   │   ├── _fitpack_repro.py
│       │           │   │   ├── _interpnd.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _interpolate.py
│       │           │   │   ├── _ndbspline.py
│       │           │   │   ├── _ndgriddata.py
│       │           │   │   ├── _pade.py
│       │           │   │   ├── _polyint.py
│       │           │   │   ├── _ppoly.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _rbf.py
│       │           │   │   ├── _rbfinterp.py
│       │           │   │   ├── _rbfinterp_common.py
│       │           │   │   ├── _rbfinterp_np.py
│       │           │   │   ├── _rbfinterp_pythran.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _rbfinterp_xp.py
│       │           │   │   ├── _rgi.py
│       │           │   │   ├── _rgi_cython.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── dfitpack.py
│       │           │   │   ├── fitpack.py
│       │           │   │   ├── fitpack2.py
│       │           │   │   ├── interpnd.py
│       │           │   │   ├── interpolate.py
│       │           │   │   ├── ndgriddata.py
│       │           │   │   ├── polyint.py
│       │           │   │   ├── rbf.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── data
│       │           │   │       │   ├── bug-1310.npz
│       │           │   │       │   ├── estimate_gradients_hang.npy
│       │           │   │       │   └── gcvspl.npz
│       │           │   │       ├── test_bary_rational.py
│       │           │   │       ├── test_bsplines.py
│       │           │   │       ├── test_fitpack.py
│       │           │   │       ├── test_fitpack2.py
│       │           │   │       ├── test_gil.py
│       │           │   │       ├── test_interpnd.py
│       │           │   │       ├── test_interpolate.py
│       │           │   │       ├── test_ndgriddata.py
│       │           │   │       ├── test_pade.py
│       │           │   │       ├── test_polyint.py
│       │           │   │       ├── test_rbf.py
│       │           │   │       ├── test_rbfinterp.py
│       │           │   │       └── test_rgi.py
│       │           │   ├── io
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _fast_matrix_market
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   └── _fmm_core.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _fortran.py
│       │           │   │   ├── _harwell_boeing
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _fortran_format_parser.py
│       │           │   │   │   ├── hb.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── test_fortran_format.py
│       │           │   │   │       └── test_hb.py
│       │           │   │   ├── _idl.py
│       │           │   │   ├── _mmio.py
│       │           │   │   ├── _netcdf.py
│       │           │   │   ├── arff
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _arffread.py
│       │           │   │   │   ├── arffread.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── data
│       │           │   │   │       │   ├── iris.arff
│       │           │   │   │       │   ├── missing.arff
│       │           │   │   │       │   ├── nodata.arff
│       │           │   │   │       │   ├── quoted_nominal.arff
│       │           │   │   │       │   ├── quoted_nominal_spaces.arff
│       │           │   │   │       │   ├── test1.arff
│       │           │   │   │       │   ├── test10.arff
│       │           │   │   │       │   ├── test11.arff
│       │           │   │   │       │   ├── test2.arff
│       │           │   │   │       │   ├── test3.arff
│       │           │   │   │       │   ├── test4.arff
│       │           │   │   │       │   ├── test5.arff
│       │           │   │   │       │   ├── test6.arff
│       │           │   │   │       │   ├── test7.arff
│       │           │   │   │       │   ├── test8.arff
│       │           │   │   │       │   └── test9.arff
│       │           │   │   │       └── test_arffread.py
│       │           │   │   ├── harwell_boeing.py
│       │           │   │   ├── idl.py
│       │           │   │   ├── matlab
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _byteordercodes.py
│       │           │   │   │   ├── _mio.py
│       │           │   │   │   ├── _mio4.py
│       │           │   │   │   ├── _mio5.py
│       │           │   │   │   ├── _mio5_params.py
│       │           │   │   │   ├── _mio5_utils.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _mio_utils.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _miobase.py
│       │           │   │   │   ├── _streams.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── byteordercodes.py
│       │           │   │   │   ├── mio.py
│       │           │   │   │   ├── mio4.py
│       │           │   │   │   ├── mio5.py
│       │           │   │   │   ├── mio5_params.py
│       │           │   │   │   ├── mio5_utils.py
│       │           │   │   │   ├── mio_utils.py
│       │           │   │   │   ├── miobase.py
│       │           │   │   │   ├── streams.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── data
│       │           │   │   │       │   ├── bad_miuint32.mat
│       │           │   │   │       │   ├── bad_miutf8_array_name.mat
│       │           │   │   │       │   ├── big_endian.mat
│       │           │   │   │       │   ├── broken_utf8.mat
│       │           │   │   │       │   ├── corrupted_zlib_checksum.mat
│       │           │   │   │       │   ├── corrupted_zlib_data.mat
│       │           │   │   │       │   ├── debigged_m4.mat
│       │           │   │   │       │   ├── japanese_utf8.txt
│       │           │   │   │       │   ├── little_endian.mat
│       │           │   │   │       │   ├── logical_sparse.mat
│       │           │   │   │       │   ├── malformed1.mat
│       │           │   │   │       │   ├── miuint32_for_miint32.mat
│       │           │   │   │       │   ├── miutf8_array_name.mat
│       │           │   │   │       │   ├── nasty_duplicate_fieldnames.mat
│       │           │   │   │       │   ├── one_by_zero_char.mat
│       │           │   │   │       │   ├── parabola.mat
│       │           │   │   │       │   ├── single_empty_string.mat
│       │           │   │   │       │   ├── some_functions.mat
│       │           │   │   │       │   ├── sqr.mat
│       │           │   │   │       │   ├── test3dmatrix_6.1_SOL2.mat
│       │           │   │   │       │   ├── test3dmatrix_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── test3dmatrix_7.1_GLNX86.mat
│       │           │   │   │       │   ├── test3dmatrix_7.4_GLNX86.mat
│       │           │   │   │       │   ├── test_empty_struct.mat
│       │           │   │   │       │   ├── test_mat4_le_floats.mat
│       │           │   │   │       │   ├── test_skip_variable.mat
│       │           │   │   │       │   ├── testbool_8_WIN64.mat
│       │           │   │   │       │   ├── testcell_6.1_SOL2.mat
│       │           │   │   │       │   ├── testcell_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── testcell_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testcell_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testcellnest_6.1_SOL2.mat
│       │           │   │   │       │   ├── testcellnest_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── testcellnest_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testcellnest_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testcomplex_4.2c_SOL2.mat
│       │           │   │   │       │   ├── testcomplex_6.1_SOL2.mat
│       │           │   │   │       │   ├── testcomplex_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── testcomplex_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testcomplex_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testdouble_4.2c_SOL2.mat
│       │           │   │   │       │   ├── testdouble_6.1_SOL2.mat
│       │           │   │   │       │   ├── testdouble_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── testdouble_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testdouble_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testemptycell_5.3_SOL2.mat
│       │           │   │   │       │   ├── testemptycell_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── testemptycell_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testemptycell_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testfunc_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testhdf5_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testmatrix_4.2c_SOL2.mat
│       │           │   │   │       │   ├── testmatrix_6.1_SOL2.mat
│       │           │   │   │       │   ├── testmatrix_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── testmatrix_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testmatrix_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testminus_4.2c_SOL2.mat
│       │           │   │   │       │   ├── testminus_6.1_SOL2.mat
│       │           │   │   │       │   ├── testminus_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── testminus_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testminus_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testmulti_4.2c_SOL2.mat
│       │           │   │   │       │   ├── testmulti_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testmulti_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testobject_6.1_SOL2.mat
│       │           │   │   │       │   ├── testobject_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── testobject_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testobject_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testonechar_4.2c_SOL2.mat
│       │           │   │   │       │   ├── testonechar_6.1_SOL2.mat
│       │           │   │   │       │   ├── testonechar_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── testonechar_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testonechar_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testscalarcell_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testsimplecell.mat
│       │           │   │   │       │   ├── testsparse_4.2c_SOL2.mat
│       │           │   │   │       │   ├── testsparse_6.1_SOL2.mat
│       │           │   │   │       │   ├── testsparse_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── testsparse_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testsparse_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testsparsecomplex_4.2c_SOL2.mat
│       │           │   │   │       │   ├── testsparsecomplex_6.1_SOL2.mat
│       │           │   │   │       │   ├── testsparsecomplex_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── testsparsecomplex_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testsparsecomplex_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testsparsefloat_7.4_GLNX86.mat
│       │           │   │   │       │   ├── teststring_4.2c_SOL2.mat
│       │           │   │   │       │   ├── teststring_6.1_SOL2.mat
│       │           │   │   │       │   ├── teststring_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── teststring_7.1_GLNX86.mat
│       │           │   │   │       │   ├── teststring_7.4_GLNX86.mat
│       │           │   │   │       │   ├── teststringarray_4.2c_SOL2.mat
│       │           │   │   │       │   ├── teststringarray_6.1_SOL2.mat
│       │           │   │   │       │   ├── teststringarray_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── teststringarray_7.1_GLNX86.mat
│       │           │   │   │       │   ├── teststringarray_7.4_GLNX86.mat
│       │           │   │   │       │   ├── teststruct_6.1_SOL2.mat
│       │           │   │   │       │   ├── teststruct_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── teststruct_7.1_GLNX86.mat
│       │           │   │   │       │   ├── teststruct_7.4_GLNX86.mat
│       │           │   │   │       │   ├── teststructarr_6.1_SOL2.mat
│       │           │   │   │       │   ├── teststructarr_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── teststructarr_7.1_GLNX86.mat
│       │           │   │   │       │   ├── teststructarr_7.4_GLNX86.mat
│       │           │   │   │       │   ├── teststructnest_6.1_SOL2.mat
│       │           │   │   │       │   ├── teststructnest_6.5.1_GLNX86.mat
│       │           │   │   │       │   ├── teststructnest_7.1_GLNX86.mat
│       │           │   │   │       │   ├── teststructnest_7.4_GLNX86.mat
│       │           │   │   │       │   ├── testunicode_7.1_GLNX86.mat
│       │           │   │   │       │   ├── testunicode_7.4_GLNX86.mat
│       │           │   │   │       │   └── testvec_4_GLNX86.mat
│       │           │   │   │       ├── test_byteordercodes.py
│       │           │   │   │       ├── test_mio.py
│       │           │   │   │       ├── test_mio5_utils.py
│       │           │   │   │       ├── test_mio_funcs.py
│       │           │   │   │       ├── test_mio_utils.py
│       │           │   │   │       ├── test_miobase.py
│       │           │   │   │       ├── test_pathological.py
│       │           │   │   │       └── test_streams.py
│       │           │   │   ├── mmio.py
│       │           │   │   ├── netcdf.py
│       │           │   │   ├── tests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── data
│       │           │   │   │   │   ├── Transparent Busy.ani
│       │           │   │   │   │   ├── array_float32_1d.sav
│       │           │   │   │   │   ├── array_float32_2d.sav
│       │           │   │   │   │   ├── array_float32_3d.sav
│       │           │   │   │   │   ├── array_float32_4d.sav
│       │           │   │   │   │   ├── array_float32_5d.sav
│       │           │   │   │   │   ├── array_float32_6d.sav
│       │           │   │   │   │   ├── array_float32_7d.sav
│       │           │   │   │   │   ├── array_float32_8d.sav
│       │           │   │   │   │   ├── array_float32_pointer_1d.sav
│       │           │   │   │   │   ├── array_float32_pointer_2d.sav
│       │           │   │   │   │   ├── array_float32_pointer_3d.sav
│       │           │   │   │   │   ├── array_float32_pointer_4d.sav
│       │           │   │   │   │   ├── array_float32_pointer_5d.sav
│       │           │   │   │   │   ├── array_float32_pointer_6d.sav
│       │           │   │   │   │   ├── array_float32_pointer_7d.sav
│       │           │   │   │   │   ├── array_float32_pointer_8d.sav
│       │           │   │   │   │   ├── example_1.nc
│       │           │   │   │   │   ├── example_2.nc
│       │           │   │   │   │   ├── example_3_maskedvals.nc
│       │           │   │   │   │   ├── fortran-3x3d-2i.dat
│       │           │   │   │   │   ├── fortran-mixed.dat
│       │           │   │   │   │   ├── fortran-sf8-11x1x10.dat
│       │           │   │   │   │   ├── fortran-sf8-15x10x22.dat
│       │           │   │   │   │   ├── fortran-sf8-1x1x1.dat
│       │           │   │   │   │   ├── fortran-sf8-1x1x5.dat
│       │           │   │   │   │   ├── fortran-sf8-1x1x7.dat
│       │           │   │   │   │   ├── fortran-sf8-1x3x5.dat
│       │           │   │   │   │   ├── fortran-si4-11x1x10.dat
│       │           │   │   │   │   ├── fortran-si4-15x10x22.dat
│       │           │   │   │   │   ├── fortran-si4-1x1x1.dat
│       │           │   │   │   │   ├── fortran-si4-1x1x5.dat
│       │           │   │   │   │   ├── fortran-si4-1x1x7.dat
│       │           │   │   │   │   ├── fortran-si4-1x3x5.dat
│       │           │   │   │   │   ├── invalid_pointer.sav
│       │           │   │   │   │   ├── null_pointer.sav
│       │           │   │   │   │   ├── scalar_byte.sav
│       │           │   │   │   │   ├── scalar_byte_descr.sav
│       │           │   │   │   │   ├── scalar_complex32.sav
│       │           │   │   │   │   ├── scalar_complex64.sav
│       │           │   │   │   │   ├── scalar_float32.sav
│       │           │   │   │   │   ├── scalar_float64.sav
│       │           │   │   │   │   ├── scalar_heap_pointer.sav
│       │           │   │   │   │   ├── scalar_int16.sav
│       │           │   │   │   │   ├── scalar_int32.sav
│       │           │   │   │   │   ├── scalar_int64.sav
│       │           │   │   │   │   ├── scalar_string.sav
│       │           │   │   │   │   ├── scalar_uint16.sav
│       │           │   │   │   │   ├── scalar_uint32.sav
│       │           │   │   │   │   ├── scalar_uint64.sav
│       │           │   │   │   │   ├── struct_arrays.sav
│       │           │   │   │   │   ├── struct_arrays_byte_idl80.sav
│       │           │   │   │   │   ├── struct_arrays_replicated.sav
│       │           │   │   │   │   ├── struct_arrays_replicated_3d.sav
│       │           │   │   │   │   ├── struct_inherit.sav
│       │           │   │   │   │   ├── struct_pointer_arrays.sav
│       │           │   │   │   │   ├── struct_pointer_arrays_replicated.sav
│       │           │   │   │   │   ├── struct_pointer_arrays_replicated_3d.sav
│       │           │   │   │   │   ├── struct_pointers.sav
│       │           │   │   │   │   ├── struct_pointers_replicated.sav
│       │           │   │   │   │   ├── struct_pointers_replicated_3d.sav
│       │           │   │   │   │   ├── struct_scalars.sav
│       │           │   │   │   │   ├── struct_scalars_replicated.sav
│       │           │   │   │   │   ├── struct_scalars_replicated_3d.sav
│       │           │   │   │   │   ├── test-1234Hz-le-1ch-10S-20bit-extra.wav
│       │           │   │   │   │   ├── test-44100Hz-2ch-32bit-float-be.wav
│       │           │   │   │   │   ├── test-44100Hz-2ch-32bit-float-le.wav
│       │           │   │   │   │   ├── test-44100Hz-be-1ch-4bytes.wav
│       │           │   │   │   │   ├── test-44100Hz-le-1ch-4bytes-early-eof-no-data.wav
│       │           │   │   │   │   ├── test-44100Hz-le-1ch-4bytes-early-eof.wav
│       │           │   │   │   │   ├── test-44100Hz-le-1ch-4bytes-incomplete-chunk.wav
│       │           │   │   │   │   ├── test-44100Hz-le-1ch-4bytes-rf64.wav
│       │           │   │   │   │   ├── test-44100Hz-le-1ch-4bytes.wav
│       │           │   │   │   │   ├── test-48000Hz-2ch-64bit-float-le-wavex.wav
│       │           │   │   │   │   ├── test-8000Hz-be-3ch-5S-24bit.wav
│       │           │   │   │   │   ├── test-8000Hz-le-1ch-1byte-ulaw.wav
│       │           │   │   │   │   ├── test-8000Hz-le-2ch-1byteu.wav
│       │           │   │   │   │   ├── test-8000Hz-le-3ch-5S-24bit-inconsistent.wav
│       │           │   │   │   │   ├── test-8000Hz-le-3ch-5S-24bit-rf64.wav
│       │           │   │   │   │   ├── test-8000Hz-le-3ch-5S-24bit.wav
│       │           │   │   │   │   ├── test-8000Hz-le-3ch-5S-36bit.wav
│       │           │   │   │   │   ├── test-8000Hz-le-3ch-5S-45bit.wav
│       │           │   │   │   │   ├── test-8000Hz-le-3ch-5S-53bit.wav
│       │           │   │   │   │   ├── test-8000Hz-le-3ch-5S-64bit.wav
│       │           │   │   │   │   ├── test-8000Hz-le-4ch-9S-12bit.wav
│       │           │   │   │   │   ├── test-8000Hz-le-5ch-9S-5bit.wav
│       │           │   │   │   │   └── various_compressed.sav
│       │           │   │   │   ├── test_fortran.py
│       │           │   │   │   ├── test_idl.py
│       │           │   │   │   ├── test_mmio.py
│       │           │   │   │   ├── test_netcdf.py
│       │           │   │   │   ├── test_paths.py
│       │           │   │   │   └── test_wavfile.py
│       │           │   │   └── wavfile.py
│       │           │   ├── linalg
│       │           │   │   ├── __init__.pxd
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _basic.py
│       │           │   │   ├── _batched_linalg.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _blas_subroutines.h
│       │           │   │   ├── _cythonized_array_utils.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _cythonized_array_utils.pxd
│       │           │   │   ├── _cythonized_array_utils.pyi
│       │           │   │   ├── _decomp.py
│       │           │   │   ├── _decomp_cholesky.py
│       │           │   │   ├── _decomp_cossin.py
│       │           │   │   ├── _decomp_interpolative.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _decomp_ldl.py
│       │           │   │   ├── _decomp_lu.py
│       │           │   │   ├── _decomp_lu_cython.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _decomp_lu_cython.pyi
│       │           │   │   ├── _decomp_polar.py
│       │           │   │   ├── _decomp_qr.py
│       │           │   │   ├── _decomp_qz.py
│       │           │   │   ├── _decomp_schur.py
│       │           │   │   ├── _decomp_svd.py
│       │           │   │   ├── _decomp_update.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _expm_frechet.py
│       │           │   │   ├── _fblas.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _flapack.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _lapack_subroutines.h
│       │           │   │   ├── _linalg_pythran.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _matfuncs.py
│       │           │   │   ├── _matfuncs_expm.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _matfuncs_expm.pyi
│       │           │   │   ├── _matfuncs_inv_ssq.py
│       │           │   │   ├── _matfuncs_schur_sqrtm.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _matfuncs_sqrtm.py
│       │           │   │   ├── _matfuncs_sqrtm_triu.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _misc.py
│       │           │   │   ├── _procrustes.py
│       │           │   │   ├── _sketches.py
│       │           │   │   ├── _solve_toeplitz.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _solvers.py
│       │           │   │   ├── _special_matrices.py
│       │           │   │   ├── _testutils.py
│       │           │   │   ├── basic.py
│       │           │   │   ├── blas.py
│       │           │   │   ├── cython_blas.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── cython_blas.pxd
│       │           │   │   ├── cython_blas.pyx
│       │           │   │   ├── cython_lapack.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── cython_lapack.pxd
│       │           │   │   ├── cython_lapack.pyx
│       │           │   │   ├── decomp.py
│       │           │   │   ├── decomp_cholesky.py
│       │           │   │   ├── decomp_lu.py
│       │           │   │   ├── decomp_qr.py
│       │           │   │   ├── decomp_schur.py
│       │           │   │   ├── decomp_svd.py
│       │           │   │   ├── interpolative.py
│       │           │   │   ├── lapack.py
│       │           │   │   ├── matfuncs.py
│       │           │   │   ├── misc.py
│       │           │   │   ├── special_matrices.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── _cython_examples
│       │           │   │       │   ├── extending.pyx
│       │           │   │       │   └── meson.build
│       │           │   │       ├── data
│       │           │   │       │   ├── carex_15_data.npz
│       │           │   │       │   ├── carex_18_data.npz
│       │           │   │       │   ├── carex_19_data.npz
│       │           │   │       │   ├── carex_20_data.npz
│       │           │   │       │   ├── carex_6_data.npz
│       │           │   │       │   └── gendare_20170120_data.npz
│       │           │   │       ├── test_basic.py
│       │           │   │       ├── test_batch.py
│       │           │   │       ├── test_blas.py
│       │           │   │       ├── test_cython_blas.py
│       │           │   │       ├── test_cython_lapack.py
│       │           │   │       ├── test_cythonized_array_utils.py
│       │           │   │       ├── test_decomp.py
│       │           │   │       ├── test_decomp_cholesky.py
│       │           │   │       ├── test_decomp_cossin.py
│       │           │   │       ├── test_decomp_ldl.py
│       │           │   │       ├── test_decomp_lu.py
│       │           │   │       ├── test_decomp_polar.py
│       │           │   │       ├── test_decomp_update.py
│       │           │   │       ├── test_extending.py
│       │           │   │       ├── test_fblas.py
│       │           │   │       ├── test_interpolative.py
│       │           │   │       ├── test_lapack.py
│       │           │   │       ├── test_matfuncs.py
│       │           │   │       ├── test_matmul_toeplitz.py
│       │           │   │       ├── test_procrustes.py
│       │           │   │       ├── test_sketches.py
│       │           │   │       ├── test_solve_toeplitz.py
│       │           │   │       ├── test_solvers.py
│       │           │   │       └── test_special_matrices.py
│       │           │   ├── misc
│       │           │   │   ├── __init__.py
│       │           │   │   ├── common.py
│       │           │   │   └── doccer.py
│       │           │   ├── ndimage
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _ctest.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _cytest.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _delegators.py
│       │           │   │   ├── _filters.py
│       │           │   │   ├── _fourier.py
│       │           │   │   ├── _interpolation.py
│       │           │   │   ├── _measurements.py
│       │           │   │   ├── _morphology.py
│       │           │   │   ├── _nd_image.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _ndimage_api.py
│       │           │   │   ├── _ni_docstrings.py
│       │           │   │   ├── _ni_label.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _ni_support.py
│       │           │   │   ├── _rank_filter_1d.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _support_alternative_backends.py
│       │           │   │   ├── filters.py
│       │           │   │   ├── fourier.py
│       │           │   │   ├── interpolation.py
│       │           │   │   ├── measurements.py
│       │           │   │   ├── morphology.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── data
│       │           │   │       │   ├── label_inputs.txt
│       │           │   │       │   ├── label_results.txt
│       │           │   │       │   └── label_strels.txt
│       │           │   │       ├── dots.png
│       │           │   │       ├── test_c_api.py
│       │           │   │       ├── test_datatypes.py
│       │           │   │       ├── test_filters.py
│       │           │   │       ├── test_fourier.py
│       │           │   │       ├── test_interpolation.py
│       │           │   │       ├── test_measurements.py
│       │           │   │       ├── test_morphology.py
│       │           │   │       ├── test_ni_support.py
│       │           │   │       └── test_splines.py
│       │           │   ├── odr
│       │           │   │   ├── __init__.py
│       │           │   │   ├── __odrpack.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _add_newdocs.py
│       │           │   │   ├── _models.py
│       │           │   │   ├── _odrpack.py
│       │           │   │   ├── models.py
│       │           │   │   ├── odrpack.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       └── test_odr.py
│       │           │   ├── optimize
│       │           │   │   ├── __init__.pxd
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _basinhopping.py
│       │           │   │   ├── _bglu_dense.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _bracket.py
│       │           │   │   ├── _chandrupatla.py
│       │           │   │   ├── _cobyla_py.py
│       │           │   │   ├── _cobyqa_py.py
│       │           │   │   ├── _constraints.py
│       │           │   │   ├── _dcsrch.py
│       │           │   │   ├── _differentiable_functions.py
│       │           │   │   ├── _differentialevolution.py
│       │           │   │   ├── _direct.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _direct_py.py
│       │           │   │   ├── _dual_annealing.py
│       │           │   │   ├── _elementwise.py
│       │           │   │   ├── _group_columns.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _hessian_update_strategy.py
│       │           │   │   ├── _highspy
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _core.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _highs_options.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   └── _highs_wrapper.py
│       │           │   │   ├── _isotonic.py
│       │           │   │   ├── _lbfgsb.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _lbfgsb_py.py
│       │           │   │   ├── _linesearch.py
│       │           │   │   ├── _linprog.py
│       │           │   │   ├── _linprog_doc.py
│       │           │   │   ├── _linprog_highs.py
│       │           │   │   ├── _linprog_ip.py
│       │           │   │   ├── _linprog_rs.py
│       │           │   │   ├── _linprog_simplex.py
│       │           │   │   ├── _linprog_util.py
│       │           │   │   ├── _lsap.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _lsq
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── bvls.py
│       │           │   │   │   ├── common.py
│       │           │   │   │   ├── dogbox.py
│       │           │   │   │   ├── givens_elimination.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── least_squares.py
│       │           │   │   │   ├── lsq_linear.py
│       │           │   │   │   ├── trf.py
│       │           │   │   │   └── trf_linear.py
│       │           │   │   ├── _milp.py
│       │           │   │   ├── _minimize.py
│       │           │   │   ├── _minpack.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _minpack_py.py
│       │           │   │   ├── _moduleTNC.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _nnls.py
│       │           │   │   ├── _nonlin.py
│       │           │   │   ├── _numdiff.py
│       │           │   │   ├── _optimize.py
│       │           │   │   ├── _pava_pybind.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _qap.py
│       │           │   │   ├── _remove_redundancy.py
│       │           │   │   ├── _root.py
│       │           │   │   ├── _root_scalar.py
│       │           │   │   ├── _shgo.py
│       │           │   │   ├── _shgo_lib
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _complex.py
│       │           │   │   │   └── _vertex.py
│       │           │   │   ├── _slsqp_py.py
│       │           │   │   ├── _slsqplib.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _spectral.py
│       │           │   │   ├── _tnc.py
│       │           │   │   ├── _trlib
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   └── _trlib.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _trustregion.py
│       │           │   │   ├── _trustregion_constr
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── canonical_constraint.py
│       │           │   │   │   ├── equality_constrained_sqp.py
│       │           │   │   │   ├── minimize_trustregion_constr.py
│       │           │   │   │   ├── projections.py
│       │           │   │   │   ├── qp_subproblem.py
│       │           │   │   │   ├── report.py
│       │           │   │   │   ├── tests
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_canonical_constraint.py
│       │           │   │   │   │   ├── test_nested_minimize.py
│       │           │   │   │   │   ├── test_projections.py
│       │           │   │   │   │   ├── test_qp_subproblem.py
│       │           │   │   │   │   └── test_report.py
│       │           │   │   │   └── tr_interior_point.py
│       │           │   │   ├── _trustregion_dogleg.py
│       │           │   │   ├── _trustregion_exact.py
│       │           │   │   ├── _trustregion_krylov.py
│       │           │   │   ├── _trustregion_ncg.py
│       │           │   │   ├── _tstutils.py
│       │           │   │   ├── _zeros.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _zeros_py.py
│       │           │   │   ├── cobyla.py
│       │           │   │   ├── cython_optimize
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _zeros.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _zeros.pxd
│       │           │   │   │   └── c_zeros.pxd
│       │           │   │   ├── cython_optimize.pxd
│       │           │   │   ├── elementwise.py
│       │           │   │   ├── lbfgsb.py
│       │           │   │   ├── linesearch.py
│       │           │   │   ├── minpack.py
│       │           │   │   ├── minpack2.py
│       │           │   │   ├── moduleTNC.py
│       │           │   │   ├── nonlin.py
│       │           │   │   ├── optimize.py
│       │           │   │   ├── slsqp.py
│       │           │   │   ├── tests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _cython_examples
│       │           │   │   │   │   ├── extending.pyx
│       │           │   │   │   │   └── meson.build
│       │           │   │   │   ├── test__basinhopping.py
│       │           │   │   │   ├── test__differential_evolution.py
│       │           │   │   │   ├── test__dual_annealing.py
│       │           │   │   │   ├── test__linprog_clean_inputs.py
│       │           │   │   │   ├── test__numdiff.py
│       │           │   │   │   ├── test__remove_redundancy.py
│       │           │   │   │   ├── test__root.py
│       │           │   │   │   ├── test__shgo.py
│       │           │   │   │   ├── test__spectral.py
│       │           │   │   │   ├── test_bracket.py
│       │           │   │   │   ├── test_chandrupatla.py
│       │           │   │   │   ├── test_cobyla.py
│       │           │   │   │   ├── test_cobyqa.py
│       │           │   │   │   ├── test_constraint_conversion.py
│       │           │   │   │   ├── test_constraints.py
│       │           │   │   │   ├── test_cython_optimize.py
│       │           │   │   │   ├── test_differentiable_functions.py
│       │           │   │   │   ├── test_direct.py
│       │           │   │   │   ├── test_extending.py
│       │           │   │   │   ├── test_hessian_update_strategy.py
│       │           │   │   │   ├── test_isotonic_regression.py
│       │           │   │   │   ├── test_lbfgsb_hessinv.py
│       │           │   │   │   ├── test_lbfgsb_setulb.py
│       │           │   │   │   ├── test_least_squares.py
│       │           │   │   │   ├── test_linear_assignment.py
│       │           │   │   │   ├── test_linesearch.py
│       │           │   │   │   ├── test_linprog.py
│       │           │   │   │   ├── test_lsq_common.py
│       │           │   │   │   ├── test_lsq_linear.py
│       │           │   │   │   ├── test_milp.py
│       │           │   │   │   ├── test_minimize_constrained.py
│       │           │   │   │   ├── test_minpack.py
│       │           │   │   │   ├── test_nnls.py
│       │           │   │   │   ├── test_nonlin.py
│       │           │   │   │   ├── test_optimize.py
│       │           │   │   │   ├── test_quadratic_assignment.py
│       │           │   │   │   ├── test_regression.py
│       │           │   │   │   ├── test_slsqp.py
│       │           │   │   │   ├── test_tnc.py
│       │           │   │   │   ├── test_trustregion.py
│       │           │   │   │   ├── test_trustregion_exact.py
│       │           │   │   │   ├── test_trustregion_krylov.py
│       │           │   │   │   └── test_zeros.py
│       │           │   │   ├── tnc.py
│       │           │   │   └── zeros.py
│       │           │   ├── signal
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _arraytools.py
│       │           │   │   ├── _czt.py
│       │           │   │   ├── _delegators.py
│       │           │   │   ├── _filter_design.py
│       │           │   │   ├── _fir_filter_design.py
│       │           │   │   ├── _lti_conversion.py
│       │           │   │   ├── _ltisys.py
│       │           │   │   ├── _max_len_seq.py
│       │           │   │   ├── _max_len_seq_inner.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _peak_finding.py
│       │           │   │   ├── _peak_finding_utils.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _polyutils.py
│       │           │   │   ├── _savitzky_golay.py
│       │           │   │   ├── _short_time_fft.py
│       │           │   │   ├── _signal_api.py
│       │           │   │   ├── _signaltools.py
│       │           │   │   ├── _sigtools.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _sosfilt.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _spectral_py.py
│       │           │   │   ├── _spline.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _spline.pyi
│       │           │   │   ├── _spline_filters.py
│       │           │   │   ├── _support_alternative_backends.py
│       │           │   │   ├── _upfirdn.py
│       │           │   │   ├── _upfirdn_apply.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _waveforms.py
│       │           │   │   ├── _wavelets.py
│       │           │   │   ├── bsplines.py
│       │           │   │   ├── filter_design.py
│       │           │   │   ├── fir_filter_design.py
│       │           │   │   ├── lti_conversion.py
│       │           │   │   ├── ltisys.py
│       │           │   │   ├── signaltools.py
│       │           │   │   ├── spectral.py
│       │           │   │   ├── spline.py
│       │           │   │   ├── tests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _scipy_spectral_test_shim.py
│       │           │   │   │   ├── mpsig.py
│       │           │   │   │   ├── test_array_tools.py
│       │           │   │   │   ├── test_bsplines.py
│       │           │   │   │   ├── test_cont2discrete.py
│       │           │   │   │   ├── test_czt.py
│       │           │   │   │   ├── test_dltisys.py
│       │           │   │   │   ├── test_filter_design.py
│       │           │   │   │   ├── test_fir_filter_design.py
│       │           │   │   │   ├── test_ltisys.py
│       │           │   │   │   ├── test_max_len_seq.py
│       │           │   │   │   ├── test_peak_finding.py
│       │           │   │   │   ├── test_result_type.py
│       │           │   │   │   ├── test_savitzky_golay.py
│       │           │   │   │   ├── test_short_time_fft.py
│       │           │   │   │   ├── test_signaltools.py
│       │           │   │   │   ├── test_spectral.py
│       │           │   │   │   ├── test_splines.py
│       │           │   │   │   ├── test_upfirdn.py
│       │           │   │   │   ├── test_waveforms.py
│       │           │   │   │   ├── test_wavelets.py
│       │           │   │   │   └── test_windows.py
│       │           │   │   ├── waveforms.py
│       │           │   │   ├── wavelets.py
│       │           │   │   └── windows
│       │           │   │       ├── __init__.py
│       │           │   │       ├── _windows.py
│       │           │   │       └── windows.py
│       │           │   ├── sparse
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _base.py
│       │           │   │   ├── _bsr.py
│       │           │   │   ├── _compressed.py
│       │           │   │   ├── _construct.py
│       │           │   │   ├── _coo.py
│       │           │   │   ├── _csc.py
│       │           │   │   ├── _csparsetools.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _csr.py
│       │           │   │   ├── _data.py
│       │           │   │   ├── _dia.py
│       │           │   │   ├── _dok.py
│       │           │   │   ├── _extract.py
│       │           │   │   ├── _index.py
│       │           │   │   ├── _lil.py
│       │           │   │   ├── _matrix.py
│       │           │   │   ├── _matrix_io.py
│       │           │   │   ├── _sparsetools.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _spfuncs.py
│       │           │   │   ├── _sputils.py
│       │           │   │   ├── base.py
│       │           │   │   ├── bsr.py
│       │           │   │   ├── compressed.py
│       │           │   │   ├── construct.py
│       │           │   │   ├── coo.py
│       │           │   │   ├── csc.py
│       │           │   │   ├── csgraph
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _flow.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _laplacian.py
│       │           │   │   │   ├── _matching.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _min_spanning_tree.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _reordering.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _shortest_path.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _tools.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _traversal.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _validation.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── test_connected_components.py
│       │           │   │   │       ├── test_conversions.py
│       │           │   │   │       ├── test_flow.py
│       │           │   │   │       ├── test_graph_laplacian.py
│       │           │   │   │       ├── test_matching.py
│       │           │   │   │       ├── test_pydata_sparse.py
│       │           │   │   │       ├── test_reordering.py
│       │           │   │   │       ├── test_shortest_path.py
│       │           │   │   │       ├── test_spanning_tree.py
│       │           │   │   │       └── test_traversal.py
│       │           │   │   ├── csr.py
│       │           │   │   ├── data.py
│       │           │   │   ├── dia.py
│       │           │   │   ├── dok.py
│       │           │   │   ├── extract.py
│       │           │   │   ├── lil.py
│       │           │   │   ├── linalg
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _dsolve
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _add_newdocs.py
│       │           │   │   │   │   ├── _superlu.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   │   ├── linsolve.py
│       │           │   │   │   │   └── tests
│       │           │   │   │   │       ├── __init__.py
│       │           │   │   │   │       └── test_linsolve.py
│       │           │   │   │   ├── _eigen
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _svds.py
│       │           │   │   │   │   ├── _svds_doc.py
│       │           │   │   │   │   ├── arpack
│       │           │   │   │   │   │   ├── __init__.py
│       │           │   │   │   │   │   ├── _arpacklib.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   │   │   ├── arpack.py
│       │           │   │   │   │   │   └── tests
│       │           │   │   │   │   │       ├── __init__.py
│       │           │   │   │   │   │       └── test_arpack.py
│       │           │   │   │   │   ├── lobpcg
│       │           │   │   │   │   │   ├── __init__.py
│       │           │   │   │   │   │   ├── lobpcg.py
│       │           │   │   │   │   │   └── tests
│       │           │   │   │   │   │       ├── __init__.py
│       │           │   │   │   │   │       └── test_lobpcg.py
│       │           │   │   │   │   └── tests
│       │           │   │   │   │       ├── __init__.py
│       │           │   │   │   │       └── test_svds.py
│       │           │   │   │   ├── _expm_multiply.py
│       │           │   │   │   ├── _funm_multiply_krylov.py
│       │           │   │   │   ├── _interface.py
│       │           │   │   │   ├── _isolve
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── _gcrotmk.py
│       │           │   │   │   │   ├── iterative.py
│       │           │   │   │   │   ├── lgmres.py
│       │           │   │   │   │   ├── lsmr.py
│       │           │   │   │   │   ├── lsqr.py
│       │           │   │   │   │   ├── minres.py
│       │           │   │   │   │   ├── tests
│       │           │   │   │   │   │   ├── __init__.py
│       │           │   │   │   │   │   ├── test_gcrotmk.py
│       │           │   │   │   │   │   ├── test_iterative.py
│       │           │   │   │   │   │   ├── test_lgmres.py
│       │           │   │   │   │   │   ├── test_lsmr.py
│       │           │   │   │   │   │   ├── test_lsqr.py
│       │           │   │   │   │   │   ├── test_minres.py
│       │           │   │   │   │   │   └── test_utils.py
│       │           │   │   │   │   ├── tfqmr.py
│       │           │   │   │   │   └── utils.py
│       │           │   │   │   ├── _matfuncs.py
│       │           │   │   │   ├── _norm.py
│       │           │   │   │   ├── _onenormest.py
│       │           │   │   │   ├── _propack.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _special_sparse_arrays.py
│       │           │   │   │   ├── _svdp.py
│       │           │   │   │   ├── dsolve.py
│       │           │   │   │   ├── eigen.py
│       │           │   │   │   ├── interface.py
│       │           │   │   │   ├── isolve.py
│       │           │   │   │   ├── matfuncs.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── propack_test_data.npz
│       │           │   │   │       ├── test_expm_multiply.py
│       │           │   │   │       ├── test_funm_multiply_krylov.py
│       │           │   │   │       ├── test_interface.py
│       │           │   │   │       ├── test_matfuncs.py
│       │           │   │   │       ├── test_norm.py
│       │           │   │   │       ├── test_onenormest.py
│       │           │   │   │       ├── test_propack.py
│       │           │   │   │       ├── test_pydata_sparse.py
│       │           │   │   │       └── test_special_sparse_arrays.py
│       │           │   │   ├── sparsetools.py
│       │           │   │   ├── spfuncs.py
│       │           │   │   ├── sputils.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── data
│       │           │   │       │   ├── csc_py2.npz
│       │           │   │       │   └── csc_py3.npz
│       │           │   │       ├── test_64bit.py
│       │           │   │       ├── test_arithmetic1d.py
│       │           │   │       ├── test_array_api.py
│       │           │   │       ├── test_base.py
│       │           │   │       ├── test_common1d.py
│       │           │   │       ├── test_construct.py
│       │           │   │       ├── test_coo.py
│       │           │   │       ├── test_csc.py
│       │           │   │       ├── test_csr.py
│       │           │   │       ├── test_dok.py
│       │           │   │       ├── test_extract.py
│       │           │   │       ├── test_indexing1d.py
│       │           │   │       ├── test_matrix_io.py
│       │           │   │       ├── test_minmax1d.py
│       │           │   │       ├── test_sparsetools.py
│       │           │   │       ├── test_spfuncs.py
│       │           │   │       └── test_sputils.py
│       │           │   ├── spatial
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _ckdtree.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _distance_pybind.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _distance_wrap.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _geometric_slerp.py
│       │           │   │   ├── _hausdorff.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _kdtree.py
│       │           │   │   ├── _plotutils.py
│       │           │   │   ├── _procrustes.py
│       │           │   │   ├── _qhull.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _qhull.pyi
│       │           │   │   ├── _spherical_voronoi.py
│       │           │   │   ├── _voronoi.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _voronoi.pyi
│       │           │   │   ├── ckdtree.py
│       │           │   │   ├── distance.py
│       │           │   │   ├── distance.pyi
│       │           │   │   ├── kdtree.py
│       │           │   │   ├── qhull.py
│       │           │   │   ├── qhull_src
│       │           │   │   │   └── COPYING_QHULL.txt
│       │           │   │   ├── tests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── data
│       │           │   │   │   │   ├── cdist-X1.txt
│       │           │   │   │   │   ├── cdist-X2.txt
│       │           │   │   │   │   ├── degenerate_pointset.npz
│       │           │   │   │   │   ├── iris.txt
│       │           │   │   │   │   ├── pdist-boolean-inp.txt
│       │           │   │   │   │   ├── pdist-chebyshev-ml-iris.txt
│       │           │   │   │   │   ├── pdist-chebyshev-ml.txt
│       │           │   │   │   │   ├── pdist-cityblock-ml-iris.txt
│       │           │   │   │   │   ├── pdist-cityblock-ml.txt
│       │           │   │   │   │   ├── pdist-correlation-ml-iris.txt
│       │           │   │   │   │   ├── pdist-correlation-ml.txt
│       │           │   │   │   │   ├── pdist-cosine-ml-iris.txt
│       │           │   │   │   │   ├── pdist-cosine-ml.txt
│       │           │   │   │   │   ├── pdist-double-inp.txt
│       │           │   │   │   │   ├── pdist-euclidean-ml-iris.txt
│       │           │   │   │   │   ├── pdist-euclidean-ml.txt
│       │           │   │   │   │   ├── pdist-hamming-ml.txt
│       │           │   │   │   │   ├── pdist-jaccard-ml.txt
│       │           │   │   │   │   ├── pdist-jensenshannon-ml-iris.txt
│       │           │   │   │   │   ├── pdist-jensenshannon-ml.txt
│       │           │   │   │   │   ├── pdist-minkowski-3.2-ml-iris.txt
│       │           │   │   │   │   ├── pdist-minkowski-3.2-ml.txt
│       │           │   │   │   │   ├── pdist-minkowski-5.8-ml-iris.txt
│       │           │   │   │   │   ├── pdist-seuclidean-ml-iris.txt
│       │           │   │   │   │   ├── pdist-seuclidean-ml.txt
│       │           │   │   │   │   ├── pdist-spearman-ml.txt
│       │           │   │   │   │   ├── random-bool-data.txt
│       │           │   │   │   │   ├── random-double-data.txt
│       │           │   │   │   │   ├── random-int-data.txt
│       │           │   │   │   │   ├── random-uint-data.txt
│       │           │   │   │   │   └── selfdual-4d-polytope.txt
│       │           │   │   │   ├── test__plotutils.py
│       │           │   │   │   ├── test__procrustes.py
│       │           │   │   │   ├── test_distance.py
│       │           │   │   │   ├── test_hausdorff.py
│       │           │   │   │   ├── test_kdtree.py
│       │           │   │   │   ├── test_qhull.py
│       │           │   │   │   ├── test_slerp.py
│       │           │   │   │   └── test_spherical_voronoi.py
│       │           │   │   └── transform
│       │           │   │       ├── __init__.py
│       │           │   │       ├── _rigid_transform.py
│       │           │   │       ├── _rigid_transform_cy.cpython-312-x86_64-linux-gnu.so
│       │           │   │       ├── _rigid_transform_xp.py
│       │           │   │       ├── _rotation.py
│       │           │   │       ├── _rotation_cy.cpython-312-x86_64-linux-gnu.so
│       │           │   │       ├── _rotation_groups.py
│       │           │   │       ├── _rotation_spline.py
│       │           │   │       ├── _rotation_xp.py
│       │           │   │       ├── rotation.py
│       │           │   │       └── tests
│       │           │   │           ├── __init__.py
│       │           │   │           ├── test_rigid_transform.py
│       │           │   │           ├── test_rotation.py
│       │           │   │           ├── test_rotation_groups.py
│       │           │   │           └── test_rotation_spline.py
│       │           │   ├── special
│       │           │   │   ├── __init__.pxd
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _add_newdocs.py
│       │           │   │   ├── _basic.py
│       │           │   │   ├── _comb.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _ellip_harm.py
│       │           │   │   ├── _ellip_harm_2.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _gufuncs.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _input_validation.py
│       │           │   │   ├── _lambertw.py
│       │           │   │   ├── _logsumexp.py
│       │           │   │   ├── _mptestutils.py
│       │           │   │   ├── _multiufuncs.py
│       │           │   │   ├── _orthogonal.py
│       │           │   │   ├── _orthogonal.pyi
│       │           │   │   ├── _precompute
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── cosine_cdf.py
│       │           │   │   │   ├── expn_asy.py
│       │           │   │   │   ├── gammainc_asy.py
│       │           │   │   │   ├── gammainc_data.py
│       │           │   │   │   ├── hyp2f1_data.py
│       │           │   │   │   ├── lambertw.py
│       │           │   │   │   ├── loggamma.py
│       │           │   │   │   ├── struve_convergence.py
│       │           │   │   │   ├── utils.py
│       │           │   │   │   ├── wright_bessel.py
│       │           │   │   │   ├── wright_bessel_data.py
│       │           │   │   │   ├── wrightomega.py
│       │           │   │   │   └── zetac.py
│       │           │   │   ├── _sf_error.py
│       │           │   │   ├── _specfun.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _special_ufuncs.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _spfun_stats.py
│       │           │   │   ├── _spherical_bessel.py
│       │           │   │   ├── _support_alternative_backends.py
│       │           │   │   ├── _test_internal.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _test_internal.pyi
│       │           │   │   ├── _testutils.py
│       │           │   │   ├── _ufuncs.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _ufuncs.pyi
│       │           │   │   ├── _ufuncs.pyx
│       │           │   │   ├── _ufuncs_cxx.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _ufuncs_cxx.pxd
│       │           │   │   ├── _ufuncs_cxx.pyx
│       │           │   │   ├── _ufuncs_cxx_defs.h
│       │           │   │   ├── _ufuncs_defs.h
│       │           │   │   ├── add_newdocs.py
│       │           │   │   ├── basic.py
│       │           │   │   ├── cython_special.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── cython_special.pxd
│       │           │   │   ├── cython_special.pyi
│       │           │   │   ├── orthogonal.py
│       │           │   │   ├── sf_error.py
│       │           │   │   ├── specfun.py
│       │           │   │   ├── spfun_stats.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── _cython_examples
│       │           │   │       │   ├── extending.pyx
│       │           │   │       │   └── meson.build
│       │           │   │       ├── data
│       │           │   │       │   ├── __init__.py
│       │           │   │       │   ├── boost.npz
│       │           │   │       │   ├── gsl.npz
│       │           │   │       │   └── local.npz
│       │           │   │       ├── test_basic.py
│       │           │   │       ├── test_bdtr.py
│       │           │   │       ├── test_boost_ufuncs.py
│       │           │   │       ├── test_boxcox.py
│       │           │   │       ├── test_cdflib.py
│       │           │   │       ├── test_cdft_asymptotic.py
│       │           │   │       ├── test_cephes_intp_cast.py
│       │           │   │       ├── test_cosine_distr.py
│       │           │   │       ├── test_cython_special.py
│       │           │   │       ├── test_data.py
│       │           │   │       ├── test_dd.py
│       │           │   │       ├── test_digamma.py
│       │           │   │       ├── test_ellip_harm.py
│       │           │   │       ├── test_erfinv.py
│       │           │   │       ├── test_exponential_integrals.py
│       │           │   │       ├── test_extending.py
│       │           │   │       ├── test_faddeeva.py
│       │           │   │       ├── test_gamma.py
│       │           │   │       ├── test_gammainc.py
│       │           │   │       ├── test_gen_harmonic.py
│       │           │   │       ├── test_hyp2f1.py
│       │           │   │       ├── test_hypergeometric.py
│       │           │   │       ├── test_iv_ratio.py
│       │           │   │       ├── test_kolmogorov.py
│       │           │   │       ├── test_lambertw.py
│       │           │   │       ├── test_legendre.py
│       │           │   │       ├── test_log1mexp.py
│       │           │   │       ├── test_loggamma.py
│       │           │   │       ├── test_logit.py
│       │           │   │       ├── test_logsumexp.py
│       │           │   │       ├── test_mpmath.py
│       │           │   │       ├── test_nan_inputs.py
│       │           │   │       ├── test_ndtr.py
│       │           │   │       ├── test_ndtri_exp.py
│       │           │   │       ├── test_orthogonal.py
│       │           │   │       ├── test_orthogonal_eval.py
│       │           │   │       ├── test_owens_t.py
│       │           │   │       ├── test_pcf.py
│       │           │   │       ├── test_pdtr.py
│       │           │   │       ├── test_powm1.py
│       │           │   │       ├── test_precompute_expn_asy.py
│       │           │   │       ├── test_precompute_gammainc.py
│       │           │   │       ├── test_precompute_utils.py
│       │           │   │       ├── test_round.py
│       │           │   │       ├── test_sf_error.py
│       │           │   │       ├── test_sici.py
│       │           │   │       ├── test_specfun.py
│       │           │   │       ├── test_spence.py
│       │           │   │       ├── test_spfun_stats.py
│       │           │   │       ├── test_sph_harm.py
│       │           │   │       ├── test_spherical_bessel.py
│       │           │   │       ├── test_support_alternative_backends.py
│       │           │   │       ├── test_trig.py
│       │           │   │       ├── test_ufunc_signatures.py
│       │           │   │       ├── test_wright_bessel.py
│       │           │   │       ├── test_wrightomega.py
│       │           │   │       └── test_zeta.py
│       │           │   ├── stats
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _ansari_swilk_statistics.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _axis_nan_policy.py
│       │           │   │   ├── _biasedurn.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _biasedurn.pxd
│       │           │   │   ├── _binned_statistic.py
│       │           │   │   ├── _binomtest.py
│       │           │   │   ├── _bws_test.py
│       │           │   │   ├── _censored_data.py
│       │           │   │   ├── _common.py
│       │           │   │   ├── _constants.py
│       │           │   │   ├── _continued_fraction.py
│       │           │   │   ├── _continuous_distns.py
│       │           │   │   ├── _correlation.py
│       │           │   │   ├── _covariance.py
│       │           │   │   ├── _crosstab.py
│       │           │   │   ├── _discrete_distns.py
│       │           │   │   ├── _distn_infrastructure.py
│       │           │   │   ├── _distr_params.py
│       │           │   │   ├── _distribution_infrastructure.py
│       │           │   │   ├── _entropy.py
│       │           │   │   ├── _finite_differences.py
│       │           │   │   ├── _fit.py
│       │           │   │   ├── _hypotests.py
│       │           │   │   ├── _kde.py
│       │           │   │   ├── _ksstats.py
│       │           │   │   ├── _levy_stable
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   └── levyst.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _mannwhitneyu.py
│       │           │   │   ├── _mgc.py
│       │           │   │   ├── _morestats.py
│       │           │   │   ├── _mstats_basic.py
│       │           │   │   ├── _mstats_extras.py
│       │           │   │   ├── _multicomp.py
│       │           │   │   ├── _multivariate.py
│       │           │   │   ├── _new_distributions.py
│       │           │   │   ├── _odds_ratio.py
│       │           │   │   ├── _page_trend_test.py
│       │           │   │   ├── _probability_distribution.py
│       │           │   │   ├── _qmc.py
│       │           │   │   ├── _qmc_cy.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _qmc_cy.pyi
│       │           │   │   ├── _qmvnt.py
│       │           │   │   ├── _qmvnt_cy.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _quantile.py
│       │           │   │   ├── _rcont
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   └── rcont.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _relative_risk.py
│       │           │   │   ├── _resampling.py
│       │           │   │   ├── _result_classes.py
│       │           │   │   ├── _sampling.py
│       │           │   │   ├── _sensitivity_analysis.py
│       │           │   │   ├── _sobol.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _sobol.pyi
│       │           │   │   ├── _sobol_direction_numbers.npz
│       │           │   │   ├── _stats.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _stats.pxd
│       │           │   │   ├── _stats_mstats_common.py
│       │           │   │   ├── _stats_py.py
│       │           │   │   ├── _stats_pythran.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _survival.py
│       │           │   │   ├── _tukeylambda_stats.py
│       │           │   │   ├── _unuran
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── unuran_wrapper.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   └── unuran_wrapper.pyi
│       │           │   │   ├── _variation.py
│       │           │   │   ├── _warnings_errors.py
│       │           │   │   ├── _wilcoxon.py
│       │           │   │   ├── biasedurn.py
│       │           │   │   ├── contingency.py
│       │           │   │   ├── distributions.py
│       │           │   │   ├── kde.py
│       │           │   │   ├── morestats.py
│       │           │   │   ├── mstats.py
│       │           │   │   ├── mstats_basic.py
│       │           │   │   ├── mstats_extras.py
│       │           │   │   ├── mvn.py
│       │           │   │   ├── qmc.py
│       │           │   │   ├── sampling.py
│       │           │   │   ├── stats.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── common_tests.py
│       │           │   │       ├── data
│       │           │   │       │   ├── _mvt.py
│       │           │   │       │   ├── fisher_exact_results_from_r.py
│       │           │   │       │   ├── jf_skew_t_gamlss_pdf_data.npy
│       │           │   │       │   ├── levy_stable
│       │           │   │       │   │   ├── stable-Z1-cdf-sample-data.npy
│       │           │   │       │   │   ├── stable-Z1-pdf-sample-data.npy
│       │           │   │       │   │   └── stable-loc-scale-sample-data.npy
│       │           │   │       │   ├── nist_anova
│       │           │   │       │   │   ├── AtmWtAg.dat
│       │           │   │       │   │   ├── SiRstv.dat
│       │           │   │       │   │   ├── SmLs01.dat
│       │           │   │       │   │   ├── SmLs02.dat
│       │           │   │       │   │   ├── SmLs03.dat
│       │           │   │       │   │   ├── SmLs04.dat
│       │           │   │       │   │   ├── SmLs05.dat
│       │           │   │       │   │   ├── SmLs06.dat
│       │           │   │       │   │   ├── SmLs07.dat
│       │           │   │       │   │   ├── SmLs08.dat
│       │           │   │       │   │   └── SmLs09.dat
│       │           │   │       │   ├── nist_linregress
│       │           │   │       │   │   └── Norris.dat
│       │           │   │       │   ├── rel_breitwigner_pdf_sample_data_ROOT.npy
│       │           │   │       │   └── studentized_range_mpmath_ref.json
│       │           │   │       ├── test_axis_nan_policy.py
│       │           │   │       ├── test_binned_statistic.py
│       │           │   │       ├── test_censored_data.py
│       │           │   │       ├── test_contingency.py
│       │           │   │       ├── test_continued_fraction.py
│       │           │   │       ├── test_continuous.py
│       │           │   │       ├── test_continuous_basic.py
│       │           │   │       ├── test_continuous_fit_censored.py
│       │           │   │       ├── test_correlation.py
│       │           │   │       ├── test_crosstab.py
│       │           │   │       ├── test_device_dtype.py
│       │           │   │       ├── test_discrete_basic.py
│       │           │   │       ├── test_discrete_distns.py
│       │           │   │       ├── test_distributions.py
│       │           │   │       ├── test_entropy.py
│       │           │   │       ├── test_fast_gen_inversion.py
│       │           │   │       ├── test_fit.py
│       │           │   │       ├── test_hypotests.py
│       │           │   │       ├── test_kdeoth.py
│       │           │   │       ├── test_marray.py
│       │           │   │       ├── test_mgc.py
│       │           │   │       ├── test_morestats.py
│       │           │   │       ├── test_mstats_basic.py
│       │           │   │       ├── test_mstats_extras.py
│       │           │   │       ├── test_multicomp.py
│       │           │   │       ├── test_multivariate.py
│       │           │   │       ├── test_new_distributions.py
│       │           │   │       ├── test_odds_ratio.py
│       │           │   │       ├── test_qmc.py
│       │           │   │       ├── test_quantile.py
│       │           │   │       ├── test_rank.py
│       │           │   │       ├── test_relative_risk.py
│       │           │   │       ├── test_resampling.py
│       │           │   │       ├── test_sampling.py
│       │           │   │       ├── test_sensitivity_analysis.py
│       │           │   │       ├── test_stats.py
│       │           │   │       ├── test_survival.py
│       │           │   │       ├── test_tukeylambda_stats.py
│       │           │   │       └── test_variation.py
│       │           │   └── version.py
│       │           ├── scipy-1.17.1.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE.txt
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   └── WHEEL
│       │           ├── scipy.libs
│       │           │   ├── libgfortran-040039e1-0352e75f.so.5.0.0
│       │           │   ├── libgfortran-8f1e9814.so.5.0.0
│       │           │   ├── libquadmath-828275a7.so.0.0.0
│       │           │   ├── libquadmath-96973f99-934c22de.so.0.0.0
│       │           │   └── libscipy_openblas-6cdc3b4a.so
│       │           ├── six-1.17.0.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── LICENSE
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── WHEEL
│       │           │   └── top_level.txt
│       │           ├── six.py
│       │           ├── sklearn
│       │           │   ├── __check_build
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _check_build.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _check_build.pyx
│       │           │   │   └── meson.build
│       │           │   ├── __init__.py
│       │           │   ├── _build_utils
│       │           │   │   ├── __init__.py
│       │           │   │   ├── tempita.py
│       │           │   │   └── version.py
│       │           │   ├── _built_with_meson.py
│       │           │   ├── _config.py
│       │           │   ├── _distributor_init.py
│       │           │   ├── _isotonic.cpython-312-x86_64-linux-gnu.so
│       │           │   ├── _isotonic.pyx
│       │           │   ├── _loss
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _loss.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _loss.pxd
│       │           │   │   ├── _loss.pyx.tp
│       │           │   │   ├── link.py
│       │           │   │   ├── loss.py
│       │           │   │   ├── meson.build
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_link.py
│       │           │   │       └── test_loss.py
│       │           │   ├── _min_dependencies.py
│       │           │   ├── base.py
│       │           │   ├── calibration.py
│       │           │   ├── cluster
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _affinity_propagation.py
│       │           │   │   ├── _agglomerative.py
│       │           │   │   ├── _bicluster.py
│       │           │   │   ├── _birch.py
│       │           │   │   ├── _bisect_k_means.py
│       │           │   │   ├── _dbscan.py
│       │           │   │   ├── _dbscan_inner.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _dbscan_inner.pyx
│       │           │   │   ├── _feature_agglomeration.py
│       │           │   │   ├── _hdbscan
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _linkage.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _linkage.pyx
│       │           │   │   │   ├── _reachability.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _reachability.pyx
│       │           │   │   │   ├── _tree.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _tree.pxd
│       │           │   │   │   ├── _tree.pyx
│       │           │   │   │   ├── hdbscan.py
│       │           │   │   │   ├── meson.build
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       └── test_reachibility.py
│       │           │   │   ├── _hierarchical_fast.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _hierarchical_fast.pxd
│       │           │   │   ├── _hierarchical_fast.pyx
│       │           │   │   ├── _k_means_common.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _k_means_common.pxd
│       │           │   │   ├── _k_means_common.pyx
│       │           │   │   ├── _k_means_elkan.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _k_means_elkan.pyx
│       │           │   │   ├── _k_means_lloyd.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _k_means_lloyd.pyx
│       │           │   │   ├── _k_means_minibatch.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _k_means_minibatch.pyx
│       │           │   │   ├── _kmeans.py
│       │           │   │   ├── _mean_shift.py
│       │           │   │   ├── _optics.py
│       │           │   │   ├── _spectral.py
│       │           │   │   ├── meson.build
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── common.py
│       │           │   │       ├── test_affinity_propagation.py
│       │           │   │       ├── test_bicluster.py
│       │           │   │       ├── test_birch.py
│       │           │   │       ├── test_bisect_k_means.py
│       │           │   │       ├── test_dbscan.py
│       │           │   │       ├── test_feature_agglomeration.py
│       │           │   │       ├── test_hdbscan.py
│       │           │   │       ├── test_hierarchical.py
│       │           │   │       ├── test_k_means.py
│       │           │   │       ├── test_mean_shift.py
│       │           │   │       ├── test_optics.py
│       │           │   │       └── test_spectral.py
│       │           │   ├── compose
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _column_transformer.py
│       │           │   │   ├── _target.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_column_transformer.py
│       │           │   │       └── test_target.py
│       │           │   ├── conftest.py
│       │           │   ├── covariance
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _elliptic_envelope.py
│       │           │   │   ├── _empirical_covariance.py
│       │           │   │   ├── _graph_lasso.py
│       │           │   │   ├── _robust_covariance.py
│       │           │   │   ├── _shrunk_covariance.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_covariance.py
│       │           │   │       ├── test_elliptic_envelope.py
│       │           │   │       ├── test_graphical_lasso.py
│       │           │   │       └── test_robust_covariance.py
│       │           │   ├── cross_decomposition
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _pls.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       └── test_pls.py
│       │           │   ├── datasets
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _arff_parser.py
│       │           │   │   ├── _base.py
│       │           │   │   ├── _california_housing.py
│       │           │   │   ├── _covtype.py
│       │           │   │   ├── _kddcup99.py
│       │           │   │   ├── _lfw.py
│       │           │   │   ├── _olivetti_faces.py
│       │           │   │   ├── _openml.py
│       │           │   │   ├── _rcv1.py
│       │           │   │   ├── _samples_generator.py
│       │           │   │   ├── _species_distributions.py
│       │           │   │   ├── _svmlight_format_fast.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _svmlight_format_fast.pyx
│       │           │   │   ├── _svmlight_format_io.py
│       │           │   │   ├── _twenty_newsgroups.py
│       │           │   │   ├── data
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── boston_house_prices.csv
│       │           │   │   │   ├── breast_cancer.csv
│       │           │   │   │   ├── diabetes_data_raw.csv.gz
│       │           │   │   │   ├── diabetes_target.csv.gz
│       │           │   │   │   ├── digits.csv.gz
│       │           │   │   │   ├── iris.csv
│       │           │   │   │   ├── linnerud_exercise.csv
│       │           │   │   │   ├── linnerud_physiological.csv
│       │           │   │   │   └── wine_data.csv
│       │           │   │   ├── descr
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── breast_cancer.rst
│       │           │   │   │   ├── california_housing.rst
│       │           │   │   │   ├── covtype.rst
│       │           │   │   │   ├── diabetes.rst
│       │           │   │   │   ├── digits.rst
│       │           │   │   │   ├── iris.rst
│       │           │   │   │   ├── kddcup99.rst
│       │           │   │   │   ├── lfw.rst
│       │           │   │   │   ├── linnerud.rst
│       │           │   │   │   ├── olivetti_faces.rst
│       │           │   │   │   ├── rcv1.rst
│       │           │   │   │   ├── species_distributions.rst
│       │           │   │   │   ├── twenty_newsgroups.rst
│       │           │   │   │   └── wine_data.rst
│       │           │   │   ├── images
│       │           │   │   │   ├── README.txt
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── china.jpg
│       │           │   │   │   └── flower.jpg
│       │           │   │   ├── meson.build
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── data
│       │           │   │       │   ├── __init__.py
│       │           │   │       │   ├── openml
│       │           │   │       │   │   ├── __init__.py
│       │           │   │       │   │   ├── id_1
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-1.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-1.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-1.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-1.arff.gz
│       │           │   │       │   │   ├── id_1119
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-1119.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-1119.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-adult-census-l-2-dv-1.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-adult-census-l-2-s-act-.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-1119.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-54002.arff.gz
│       │           │   │       │   │   ├── id_1590
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-1590.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-1590.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-1590.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-1595261.arff.gz
│       │           │   │       │   │   ├── id_2
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-2.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-2.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-anneal-l-2-dv-1.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-anneal-l-2-s-act-.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-2.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-1666876.arff.gz
│       │           │   │       │   │   ├── id_292
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-292.json.gz
│       │           │   │       │   │   │   ├── api-v1-jd-40981.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-292.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-40981.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-australian-l-2-dv-1-s-dact.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-australian-l-2-dv-1.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-australian-l-2-s-act-.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-49822.arff.gz
│       │           │   │       │   │   ├── id_3
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-3.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-3.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-3.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-3.arff.gz
│       │           │   │       │   │   ├── id_40589
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-40589.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-40589.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-emotions-l-2-dv-3.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-emotions-l-2-s-act-.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-40589.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-4644182.arff.gz
│       │           │   │       │   │   ├── id_40675
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-40675.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-40675.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-glass2-l-2-dv-1-s-dact.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-glass2-l-2-dv-1.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-glass2-l-2-s-act-.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-40675.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-4965250.arff.gz
│       │           │   │       │   │   ├── id_40945
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-40945.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-40945.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-40945.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-16826755.arff.gz
│       │           │   │       │   │   ├── id_40966
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-40966.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-40966.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-miceprotein-l-2-dv-4.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-miceprotein-l-2-s-act-.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-40966.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-17928620.arff.gz
│       │           │   │       │   │   ├── id_42074
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-42074.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-42074.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-42074.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-21552912.arff.gz
│       │           │   │       │   │   ├── id_42585
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-42585.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-42585.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-42585.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-21854866.arff.gz
│       │           │   │       │   │   ├── id_561
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-561.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-561.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-cpu-l-2-dv-1.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-cpu-l-2-s-act-.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-561.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-52739.arff.gz
│       │           │   │       │   │   ├── id_61
│       │           │   │       │   │   │   ├── __init__.py
│       │           │   │       │   │   │   ├── api-v1-jd-61.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdf-61.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-iris-l-2-dv-1.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdl-dn-iris-l-2-s-act-.json.gz
│       │           │   │       │   │   │   ├── api-v1-jdq-61.json.gz
│       │           │   │       │   │   │   └── data-v1-dl-61.arff.gz
│       │           │   │       │   │   └── id_62
│       │           │   │       │   │       ├── __init__.py
│       │           │   │       │   │       ├── api-v1-jd-62.json.gz
│       │           │   │       │   │       ├── api-v1-jdf-62.json.gz
│       │           │   │       │   │       ├── api-v1-jdq-62.json.gz
│       │           │   │       │   │       └── data-v1-dl-52352.arff.gz
│       │           │   │       │   ├── svmlight_classification.txt
│       │           │   │       │   ├── svmlight_invalid.txt
│       │           │   │       │   ├── svmlight_invalid_order.txt
│       │           │   │       │   └── svmlight_multilabel.txt
│       │           │   │       ├── test_20news.py
│       │           │   │       ├── test_arff_parser.py
│       │           │   │       ├── test_base.py
│       │           │   │       ├── test_california_housing.py
│       │           │   │       ├── test_common.py
│       │           │   │       ├── test_covtype.py
│       │           │   │       ├── test_kddcup99.py
│       │           │   │       ├── test_lfw.py
│       │           │   │       ├── test_olivetti_faces.py
│       │           │   │       ├── test_openml.py
│       │           │   │       ├── test_rcv1.py
│       │           │   │       ├── test_samples_generator.py
│       │           │   │       └── test_svmlight_format.py
│       │           │   ├── decomposition
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _base.py
│       │           │   │   ├── _cdnmf_fast.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _cdnmf_fast.pyx
│       │           │   │   ├── _dict_learning.py
│       │           │   │   ├── _factor_analysis.py
│       │           │   │   ├── _fastica.py
│       │           │   │   ├── _incremental_pca.py
│       │           │   │   ├── _kernel_pca.py
│       │           │   │   ├── _lda.py
│       │           │   │   ├── _nmf.py
│       │           │   │   ├── _online_lda_fast.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _online_lda_fast.pyx
│       │           │   │   ├── _pca.py
│       │           │   │   ├── _sparse_pca.py
│       │           │   │   ├── _truncated_svd.py
│       │           │   │   ├── meson.build
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_dict_learning.py
│       │           │   │       ├── test_factor_analysis.py
│       │           │   │       ├── test_fastica.py
│       │           │   │       ├── test_incremental_pca.py
│       │           │   │       ├── test_kernel_pca.py
│       │           │   │       ├── test_nmf.py
│       │           │   │       ├── test_online_lda.py
│       │           │   │       ├── test_pca.py
│       │           │   │       ├── test_sparse_pca.py
│       │           │   │       └── test_truncated_svd.py
│       │           │   ├── discriminant_analysis.py
│       │           │   ├── dummy.py
│       │           │   ├── ensemble
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _bagging.py
│       │           │   │   ├── _base.py
│       │           │   │   ├── _forest.py
│       │           │   │   ├── _gb.py
│       │           │   │   ├── _gradient_boosting.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _gradient_boosting.pyx
│       │           │   │   ├── _hist_gradient_boosting
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _binning.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _binning.pyx
│       │           │   │   │   ├── _bitset.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _bitset.pxd
│       │           │   │   │   ├── _bitset.pyx
│       │           │   │   │   ├── _gradient_boosting.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _gradient_boosting.pyx
│       │           │   │   │   ├── _predictor.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _predictor.pyx
│       │           │   │   │   ├── binning.py
│       │           │   │   │   ├── common.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── common.pxd
│       │           │   │   │   ├── common.pyx
│       │           │   │   │   ├── gradient_boosting.py
│       │           │   │   │   ├── grower.py
│       │           │   │   │   ├── histogram.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── histogram.pyx
│       │           │   │   │   ├── meson.build
│       │           │   │   │   ├── predictor.py
│       │           │   │   │   ├── splitting.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── splitting.pyx
│       │           │   │   │   ├── tests
│       │           │   │   │   │   ├── __init__.py
│       │           │   │   │   │   ├── test_binning.py
│       │           │   │   │   │   ├── test_bitset.py
│       │           │   │   │   │   ├── test_compare_lightgbm.py
│       │           │   │   │   │   ├── test_gradient_boosting.py
│       │           │   │   │   │   ├── test_grower.py
│       │           │   │   │   │   ├── test_histogram.py
│       │           │   │   │   │   ├── test_monotonic_constraints.py
│       │           │   │   │   │   ├── test_predictor.py
│       │           │   │   │   │   ├── test_splitting.py
│       │           │   │   │   │   └── test_warm_start.py
│       │           │   │   │   └── utils.py
│       │           │   │   ├── _iforest.py
│       │           │   │   ├── _stacking.py
│       │           │   │   ├── _voting.py
│       │           │   │   ├── _weight_boosting.py
│       │           │   │   ├── meson.build
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_bagging.py
│       │           │   │       ├── test_base.py
│       │           │   │       ├── test_common.py
│       │           │   │       ├── test_forest.py
│       │           │   │       ├── test_gradient_boosting.py
│       │           │   │       ├── test_iforest.py
│       │           │   │       ├── test_stacking.py
│       │           │   │       ├── test_voting.py
│       │           │   │       └── test_weight_boosting.py
│       │           │   ├── exceptions.py
│       │           │   ├── experimental
│       │           │   │   ├── __init__.py
│       │           │   │   ├── enable_halving_search_cv.py
│       │           │   │   ├── enable_hist_gradient_boosting.py
│       │           │   │   ├── enable_iterative_imputer.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_enable_hist_gradient_boosting.py
│       │           │   │       ├── test_enable_iterative_imputer.py
│       │           │   │       └── test_enable_successive_halving.py
│       │           │   ├── externals
│       │           │   │   ├── README
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _arff.py
│       │           │   │   ├── _packaging
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _structures.py
│       │           │   │   │   └── version.py
│       │           │   │   ├── _scipy
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   └── sparse
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       └── csgraph
│       │           │   │   │           ├── __init__.py
│       │           │   │   │           └── _laplacian.py
│       │           │   │   └── conftest.py
│       │           │   ├── feature_extraction
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _dict_vectorizer.py
│       │           │   │   ├── _hash.py
│       │           │   │   ├── _hashing_fast.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _hashing_fast.pyx
│       │           │   │   ├── _stop_words.py
│       │           │   │   ├── image.py
│       │           │   │   ├── meson.build
│       │           │   │   ├── tests
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── test_dict_vectorizer.py
│       │           │   │   │   ├── test_feature_hasher.py
│       │           │   │   │   ├── test_image.py
│       │           │   │   │   └── test_text.py
│       │           │   │   └── text.py
│       │           │   ├── feature_selection
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _base.py
│       │           │   │   ├── _from_model.py
│       │           │   │   ├── _mutual_info.py
│       │           │   │   ├── _rfe.py
│       │           │   │   ├── _sequential.py
│       │           │   │   ├── _univariate_selection.py
│       │           │   │   ├── _variance_threshold.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_base.py
│       │           │   │       ├── test_chi2.py
│       │           │   │       ├── test_feature_select.py
│       │           │   │       ├── test_from_model.py
│       │           │   │       ├── test_mutual_info.py
│       │           │   │       ├── test_rfe.py
│       │           │   │       ├── test_sequential.py
│       │           │   │       └── test_variance_threshold.py
│       │           │   ├── frozen
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _frozen.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       └── test_frozen.py
│       │           │   ├── gaussian_process
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _gpc.py
│       │           │   │   ├── _gpr.py
│       │           │   │   ├── kernels.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── _mini_sequence_kernel.py
│       │           │   │       ├── test_gpc.py
│       │           │   │       ├── test_gpr.py
│       │           │   │       └── test_kernels.py
│       │           │   ├── impute
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _base.py
│       │           │   │   ├── _iterative.py
│       │           │   │   ├── _knn.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_base.py
│       │           │   │       ├── test_common.py
│       │           │   │       ├── test_impute.py
│       │           │   │       └── test_knn.py
│       │           │   ├── inspection
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _partial_dependence.py
│       │           │   │   ├── _pd_utils.py
│       │           │   │   ├── _permutation_importance.py
│       │           │   │   ├── _plot
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── decision_boundary.py
│       │           │   │   │   ├── partial_dependence.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── test_boundary_decision_display.py
│       │           │   │   │       └── test_plot_partial_dependence.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_partial_dependence.py
│       │           │   │       ├── test_pd_utils.py
│       │           │   │       └── test_permutation_importance.py
│       │           │   ├── isotonic.py
│       │           │   ├── kernel_approximation.py
│       │           │   ├── kernel_ridge.py
│       │           │   ├── linear_model
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _base.py
│       │           │   │   ├── _bayes.py
│       │           │   │   ├── _cd_fast.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _cd_fast.pyx
│       │           │   │   ├── _coordinate_descent.py
│       │           │   │   ├── _glm
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _newton_solver.py
│       │           │   │   │   ├── glm.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       └── test_glm.py
│       │           │   │   ├── _huber.py
│       │           │   │   ├── _least_angle.py
│       │           │   │   ├── _linear_loss.py
│       │           │   │   ├── _logistic.py
│       │           │   │   ├── _omp.py
│       │           │   │   ├── _passive_aggressive.py
│       │           │   │   ├── _perceptron.py
│       │           │   │   ├── _quantile.py
│       │           │   │   ├── _ransac.py
│       │           │   │   ├── _ridge.py
│       │           │   │   ├── _sag.py
│       │           │   │   ├── _sag_fast.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _sag_fast.pyx.tp
│       │           │   │   ├── _sgd_fast.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _sgd_fast.pyx.tp
│       │           │   │   ├── _stochastic_gradient.py
│       │           │   │   ├── _theil_sen.py
│       │           │   │   ├── meson.build
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_base.py
│       │           │   │       ├── test_bayes.py
│       │           │   │       ├── test_common.py
│       │           │   │       ├── test_coordinate_descent.py
│       │           │   │       ├── test_huber.py
│       │           │   │       ├── test_least_angle.py
│       │           │   │       ├── test_linear_loss.py
│       │           │   │       ├── test_logistic.py
│       │           │   │       ├── test_omp.py
│       │           │   │       ├── test_passive_aggressive.py
│       │           │   │       ├── test_perceptron.py
│       │           │   │       ├── test_quantile.py
│       │           │   │       ├── test_ransac.py
│       │           │   │       ├── test_ridge.py
│       │           │   │       ├── test_sag.py
│       │           │   │       ├── test_sgd.py
│       │           │   │       ├── test_sparse_coordinate_descent.py
│       │           │   │       └── test_theil_sen.py
│       │           │   ├── manifold
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _barnes_hut_tsne.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _barnes_hut_tsne.pyx
│       │           │   │   ├── _isomap.py
│       │           │   │   ├── _locally_linear.py
│       │           │   │   ├── _mds.py
│       │           │   │   ├── _spectral_embedding.py
│       │           │   │   ├── _t_sne.py
│       │           │   │   ├── _utils.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _utils.pyx
│       │           │   │   ├── meson.build
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_isomap.py
│       │           │   │       ├── test_locally_linear.py
│       │           │   │       ├── test_mds.py
│       │           │   │       ├── test_spectral_embedding.py
│       │           │   │       └── test_t_sne.py
│       │           │   ├── meson.build
│       │           │   ├── metrics
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _base.py
│       │           │   │   ├── _classification.py
│       │           │   │   ├── _dist_metrics.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _dist_metrics.pxd
│       │           │   │   ├── _dist_metrics.pxd.tp
│       │           │   │   ├── _dist_metrics.pyx.tp
│       │           │   │   ├── _pairwise_distances_reduction
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _argkmin.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _argkmin.pxd.tp
│       │           │   │   │   ├── _argkmin.pyx.tp
│       │           │   │   │   ├── _argkmin_classmode.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _argkmin_classmode.pyx.tp
│       │           │   │   │   ├── _base.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _base.pxd.tp
│       │           │   │   │   ├── _base.pyx.tp
│       │           │   │   │   ├── _classmode.pxd
│       │           │   │   │   ├── _datasets_pair.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _datasets_pair.pxd.tp
│       │           │   │   │   ├── _datasets_pair.pyx.tp
│       │           │   │   │   ├── _dispatcher.py
│       │           │   │   │   ├── _middle_term_computer.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _middle_term_computer.pxd.tp
│       │           │   │   │   ├── _middle_term_computer.pyx.tp
│       │           │   │   │   ├── _radius_neighbors.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _radius_neighbors.pxd.tp
│       │           │   │   │   ├── _radius_neighbors.pyx.tp
│       │           │   │   │   ├── _radius_neighbors_classmode.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _radius_neighbors_classmode.pyx.tp
│       │           │   │   │   └── meson.build
│       │           │   │   ├── _pairwise_fast.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _pairwise_fast.pyx
│       │           │   │   ├── _plot
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── confusion_matrix.py
│       │           │   │   │   ├── det_curve.py
│       │           │   │   │   ├── precision_recall_curve.py
│       │           │   │   │   ├── regression.py
│       │           │   │   │   ├── roc_curve.py
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── test_common_curve_display.py
│       │           │   │   │       ├── test_confusion_matrix_display.py
│       │           │   │   │       ├── test_det_curve_display.py
│       │           │   │   │       ├── test_precision_recall_display.py
│       │           │   │   │       ├── test_predict_error_display.py
│       │           │   │   │       └── test_roc_curve_display.py
│       │           │   │   ├── _ranking.py
│       │           │   │   ├── _regression.py
│       │           │   │   ├── _scorer.py
│       │           │   │   ├── cluster
│       │           │   │   │   ├── __init__.py
│       │           │   │   │   ├── _bicluster.py
│       │           │   │   │   ├── _expected_mutual_info_fast.cpython-312-x86_64-linux-gnu.so
│       │           │   │   │   ├── _expected_mutual_info_fast.pyx
│       │           │   │   │   ├── _supervised.py
│       │           │   │   │   ├── _unsupervised.py
│       │           │   │   │   ├── meson.build
│       │           │   │   │   └── tests
│       │           │   │   │       ├── __init__.py
│       │           │   │   │       ├── test_bicluster.py
│       │           │   │   │       ├── test_common.py
│       │           │   │   │       ├── test_supervised.py
│       │           │   │   │       └── test_unsupervised.py
│       │           │   │   ├── meson.build
│       │           │   │   ├── pairwise.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_classification.py
│       │           │   │       ├── test_common.py
│       │           │   │       ├── test_dist_metrics.py
│       │           │   │       ├── test_pairwise.py
│       │           │   │       ├── test_pairwise_distances_reduction.py
│       │           │   │       ├── test_ranking.py
│       │           │   │       ├── test_regression.py
│       │           │   │       └── test_score_objects.py
│       │           │   ├── mixture
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _base.py
│       │           │   │   ├── _bayesian_mixture.py
│       │           │   │   ├── _gaussian_mixture.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_bayesian_mixture.py
│       │           │   │       ├── test_gaussian_mixture.py
│       │           │   │       └── test_mixture.py
│       │           │   ├── model_selection
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _classification_threshold.py
│       │           │   │   ├── _plot.py
│       │           │   │   ├── _search.py
│       │           │   │   ├── _search_successive_halving.py
│       │           │   │   ├── _split.py
│       │           │   │   ├── _validation.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── common.py
│       │           │   │       ├── test_classification_threshold.py
│       │           │   │       ├── test_plot.py
│       │           │   │       ├── test_search.py
│       │           │   │       ├── test_split.py
│       │           │   │       ├── test_successive_halving.py
│       │           │   │       └── test_validation.py
│       │           │   ├── multiclass.py
│       │           │   ├── multioutput.py
│       │           │   ├── naive_bayes.py
│       │           │   ├── neighbors
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _ball_tree.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _ball_tree.pyx.tp
│       │           │   │   ├── _base.py
│       │           │   │   ├── _binary_tree.pxi.tp
│       │           │   │   ├── _classification.py
│       │           │   │   ├── _graph.py
│       │           │   │   ├── _kd_tree.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _kd_tree.pyx.tp
│       │           │   │   ├── _kde.py
│       │           │   │   ├── _lof.py
│       │           │   │   ├── _nca.py
│       │           │   │   ├── _nearest_centroid.py
│       │           │   │   ├── _partition_nodes.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _partition_nodes.pxd
│       │           │   │   ├── _partition_nodes.pyx
│       │           │   │   ├── _quad_tree.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _quad_tree.pxd
│       │           │   │   ├── _quad_tree.pyx
│       │           │   │   ├── _regression.py
│       │           │   │   ├── _unsupervised.py
│       │           │   │   ├── meson.build
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_ball_tree.py
│       │           │   │       ├── test_graph.py
│       │           │   │       ├── test_kd_tree.py
│       │           │   │       ├── test_kde.py
│       │           │   │       ├── test_lof.py
│       │           │   │       ├── test_nca.py
│       │           │   │       ├── test_nearest_centroid.py
│       │           │   │       ├── test_neighbors.py
│       │           │   │       ├── test_neighbors_pipeline.py
│       │           │   │       ├── test_neighbors_tree.py
│       │           │   │       └── test_quad_tree.py
│       │           │   ├── neural_network
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _base.py
│       │           │   │   ├── _multilayer_perceptron.py
│       │           │   │   ├── _rbm.py
│       │           │   │   ├── _stochastic_optimizers.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_base.py
│       │           │   │       ├── test_mlp.py
│       │           │   │       ├── test_rbm.py
│       │           │   │       └── test_stochastic_optimizers.py
│       │           │   ├── pipeline.py
│       │           │   ├── preprocessing
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _csr_polynomial_expansion.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _csr_polynomial_expansion.pyx
│       │           │   │   ├── _data.py
│       │           │   │   ├── _discretization.py
│       │           │   │   ├── _encoders.py
│       │           │   │   ├── _function_transformer.py
│       │           │   │   ├── _label.py
│       │           │   │   ├── _polynomial.py
│       │           │   │   ├── _target_encoder.py
│       │           │   │   ├── _target_encoder_fast.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _target_encoder_fast.pyx
│       │           │   │   ├── meson.build
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_common.py
│       │           │   │       ├── test_data.py
│       │           │   │       ├── test_discretization.py
│       │           │   │       ├── test_encoders.py
│       │           │   │       ├── test_function_transformer.py
│       │           │   │       ├── test_label.py
│       │           │   │       ├── test_polynomial.py
│       │           │   │       └── test_target_encoder.py
│       │           │   ├── random_projection.py
│       │           │   ├── semi_supervised
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _label_propagation.py
│       │           │   │   ├── _self_training.py
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_label_propagation.py
│       │           │   │       └── test_self_training.py
│       │           │   ├── svm
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _base.py
│       │           │   │   ├── _bounds.py
│       │           │   │   ├── _classes.py
│       │           │   │   ├── _liblinear.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _liblinear.pxi
│       │           │   │   ├── _liblinear.pyx
│       │           │   │   ├── _libsvm.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _libsvm.pxi
│       │           │   │   ├── _libsvm.pyx
│       │           │   │   ├── _libsvm_sparse.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _libsvm_sparse.pyx
│       │           │   │   ├── _newrand.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _newrand.pyx
│       │           │   │   ├── meson.build
│       │           │   │   ├── src
│       │           │   │   │   ├── liblinear
│       │           │   │   │   │   ├── COPYRIGHT
│       │           │   │   │   │   ├── _cython_blas_helpers.h
│       │           │   │   │   │   ├── liblinear_helper.c
│       │           │   │   │   │   ├── linear.cpp
│       │           │   │   │   │   ├── linear.h
│       │           │   │   │   │   ├── tron.cpp
│       │           │   │   │   │   └── tron.h
│       │           │   │   │   ├── libsvm
│       │           │   │   │   │   ├── LIBSVM_CHANGES
│       │           │   │   │   │   ├── _svm_cython_blas_helpers.h
│       │           │   │   │   │   ├── libsvm_helper.c
│       │           │   │   │   │   ├── libsvm_sparse_helper.c
│       │           │   │   │   │   ├── libsvm_template.cpp
│       │           │   │   │   │   ├── svm.cpp
│       │           │   │   │   │   └── svm.h
│       │           │   │   │   └── newrand
│       │           │   │   │       └── newrand.h
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_bounds.py
│       │           │   │       ├── test_sparse.py
│       │           │   │       └── test_svm.py
│       │           │   ├── tests
│       │           │   │   ├── __init__.py
│       │           │   │   ├── metadata_routing_common.py
│       │           │   │   ├── test_base.py
│       │           │   │   ├── test_build.py
│       │           │   │   ├── test_calibration.py
│       │           │   │   ├── test_check_build.py
│       │           │   │   ├── test_common.py
│       │           │   │   ├── test_config.py
│       │           │   │   ├── test_discriminant_analysis.py
│       │           │   │   ├── test_docstring_parameters.py
│       │           │   │   ├── test_docstrings.py
│       │           │   │   ├── test_dummy.py
│       │           │   │   ├── test_init.py
│       │           │   │   ├── test_isotonic.py
│       │           │   │   ├── test_kernel_approximation.py
│       │           │   │   ├── test_kernel_ridge.py
│       │           │   │   ├── test_metadata_routing.py
│       │           │   │   ├── test_metaestimators.py
│       │           │   │   ├── test_metaestimators_metadata_routing.py
│       │           │   │   ├── test_min_dependencies_readme.py
│       │           │   │   ├── test_multiclass.py
│       │           │   │   ├── test_multioutput.py
│       │           │   │   ├── test_naive_bayes.py
│       │           │   │   ├── test_pipeline.py
│       │           │   │   ├── test_public_functions.py
│       │           │   │   └── test_random_projection.py
│       │           │   ├── tree
│       │           │   │   ├── __init__.py
│       │           │   │   ├── _classes.py
│       │           │   │   ├── _criterion.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _criterion.pxd
│       │           │   │   ├── _criterion.pyx
│       │           │   │   ├── _export.py
│       │           │   │   ├── _partitioner.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _partitioner.pxd
│       │           │   │   ├── _partitioner.pyx
│       │           │   │   ├── _reingold_tilford.py
│       │           │   │   ├── _splitter.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _splitter.pxd
│       │           │   │   ├── _splitter.pyx
│       │           │   │   ├── _tree.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _tree.pxd
│       │           │   │   ├── _tree.pyx
│       │           │   │   ├── _utils.cpython-312-x86_64-linux-gnu.so
│       │           │   │   ├── _utils.pxd
│       │           │   │   ├── _utils.pyx
│       │           │   │   ├── meson.build
│       │           │   │   └── tests
│       │           │   │       ├── __init__.py
│       │           │   │       ├── test_export.py
│       │           │   │       ├── test_monotonic_tree.py
│       │           │   │       ├── test_reingold_tilford.py
│       │           │   │       └── test_tree.py
│       │           │   └── utils
│       │           │       ├── __init__.py
│       │           │       ├── _arpack.py
│       │           │       ├── _array_api.py
│       │           │       ├── _available_if.py
│       │           │       ├── _bunch.py
│       │           │       ├── _chunking.py
│       │           │       ├── _cython_blas.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── _cython_blas.pxd
│       │           │       ├── _cython_blas.pyx
│       │           │       ├── _encode.py
│       │           │       ├── _estimator_html_repr.css
│       │           │       ├── _estimator_html_repr.py
│       │           │       ├── _fast_dict.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── _fast_dict.pxd
│       │           │       ├── _fast_dict.pyx
│       │           │       ├── _heap.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── _heap.pxd
│       │           │       ├── _heap.pyx
│       │           │       ├── _indexing.py
│       │           │       ├── _isfinite.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── _isfinite.pyx
│       │           │       ├── _joblib.py
│       │           │       ├── _mask.py
│       │           │       ├── _metadata_requests.py
│       │           │       ├── _missing.py
│       │           │       ├── _mocking.py
│       │           │       ├── _openmp_helpers.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── _openmp_helpers.pxd
│       │           │       ├── _openmp_helpers.pyx
│       │           │       ├── _optional_dependencies.py
│       │           │       ├── _param_validation.py
│       │           │       ├── _plotting.py
│       │           │       ├── _pprint.py
│       │           │       ├── _random.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── _random.pxd
│       │           │       ├── _random.pyx
│       │           │       ├── _response.py
│       │           │       ├── _seq_dataset.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── _seq_dataset.pxd.tp
│       │           │       ├── _seq_dataset.pyx.tp
│       │           │       ├── _set_output.py
│       │           │       ├── _show_versions.py
│       │           │       ├── _sorting.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── _sorting.pxd
│       │           │       ├── _sorting.pyx
│       │           │       ├── _tags.py
│       │           │       ├── _test_common
│       │           │       │   ├── __init__.py
│       │           │       │   └── instance_generator.py
│       │           │       ├── _testing.py
│       │           │       ├── _typedefs.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── _typedefs.pxd
│       │           │       ├── _typedefs.pyx
│       │           │       ├── _unique.py
│       │           │       ├── _user_interface.py
│       │           │       ├── _vector_sentinel.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── _vector_sentinel.pxd
│       │           │       ├── _vector_sentinel.pyx
│       │           │       ├── _weight_vector.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── _weight_vector.pxd.tp
│       │           │       ├── _weight_vector.pyx.tp
│       │           │       ├── arrayfuncs.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── arrayfuncs.pyx
│       │           │       ├── class_weight.py
│       │           │       ├── deprecation.py
│       │           │       ├── discovery.py
│       │           │       ├── estimator_checks.py
│       │           │       ├── extmath.py
│       │           │       ├── fixes.py
│       │           │       ├── graph.py
│       │           │       ├── meson.build
│       │           │       ├── metadata_routing.py
│       │           │       ├── metaestimators.py
│       │           │       ├── multiclass.py
│       │           │       ├── murmurhash.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── murmurhash.pxd
│       │           │       ├── murmurhash.pyx
│       │           │       ├── optimize.py
│       │           │       ├── parallel.py
│       │           │       ├── random.py
│       │           │       ├── sparsefuncs.py
│       │           │       ├── sparsefuncs_fast.cpython-312-x86_64-linux-gnu.so
│       │           │       ├── sparsefuncs_fast.pyx
│       │           │       ├── src
│       │           │       │   ├── MurmurHash3.cpp
│       │           │       │   └── MurmurHash3.h
│       │           │       ├── stats.py
│       │           │       ├── tests
│       │           │       │   ├── __init__.py
│       │           │       │   ├── test_arpack.py
│       │           │       │   ├── test_array_api.py
│       │           │       │   ├── test_arrayfuncs.py
│       │           │       │   ├── test_bunch.py
│       │           │       │   ├── test_chunking.py
│       │           │       │   ├── test_class_weight.py
│       │           │       │   ├── test_cython_blas.py
│       │           │       │   ├── test_deprecation.py
│       │           │       │   ├── test_encode.py
│       │           │       │   ├── test_estimator_checks.py
│       │           │       │   ├── test_estimator_html_repr.py
│       │           │       │   ├── test_extmath.py
│       │           │       │   ├── test_fast_dict.py
│       │           │       │   ├── test_fixes.py
│       │           │       │   ├── test_graph.py
│       │           │       │   ├── test_indexing.py
│       │           │       │   ├── test_mask.py
│       │           │       │   ├── test_metaestimators.py
│       │           │       │   ├── test_missing.py
│       │           │       │   ├── test_mocking.py
│       │           │       │   ├── test_multiclass.py
│       │           │       │   ├── test_murmurhash.py
│       │           │       │   ├── test_optimize.py
│       │           │       │   ├── test_parallel.py
│       │           │       │   ├── test_param_validation.py
│       │           │       │   ├── test_plotting.py
│       │           │       │   ├── test_pprint.py
│       │           │       │   ├── test_random.py
│       │           │       │   ├── test_response.py
│       │           │       │   ├── test_seq_dataset.py
│       │           │       │   ├── test_set_output.py
│       │           │       │   ├── test_shortest_path.py
│       │           │       │   ├── test_show_versions.py
│       │           │       │   ├── test_sparsefuncs.py
│       │           │       │   ├── test_stats.py
│       │           │       │   ├── test_tags.py
│       │           │       │   ├── test_testing.py
│       │           │       │   ├── test_typedefs.py
│       │           │       │   ├── test_unique.py
│       │           │       │   ├── test_user_interface.py
│       │           │       │   ├── test_utils.py
│       │           │       │   ├── test_validation.py
│       │           │       │   └── test_weight_vector.py
│       │           │       └── validation.py
│       │           ├── sklearn_compat
│       │           │   ├── __init__.py
│       │           │   ├── _sklearn_compat.py
│       │           │   ├── base.py
│       │           │   ├── metrics
│       │           │   │   ├── __init__.py
│       │           │   │   └── _classification.py
│       │           │   └── utils
│       │           │       ├── __init__.py
│       │           │       ├── _chunking.py
│       │           │       ├── _dataframe.py
│       │           │       ├── _indexing.py
│       │           │       ├── _mask.py
│       │           │       ├── _missing.py
│       │           │       ├── _optional_dependencies.py
│       │           │       ├── _param_validation.py
│       │           │       ├── _tags.py
│       │           │       ├── _test_common
│       │           │       │   └── instance_generator.py
│       │           │       ├── _user_interface.py
│       │           │       ├── estimator_checks.py
│       │           │       ├── extmath.py
│       │           │       ├── fixes.py
│       │           │       ├── metadata_routing.py
│       │           │       ├── multiclass.py
│       │           │       └── validation.py
│       │           ├── sklearn_compat-0.1.5.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── WHEEL
│       │           │   └── licenses
│       │           │       └── LICENSE
│       │           ├── threadpoolctl-3.6.0.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── WHEEL
│       │           │   └── licenses
│       │           │       └── LICENSE
│       │           ├── threadpoolctl.py
│       │           ├── tzdata
│       │           │   ├── __init__.py
│       │           │   ├── zoneinfo
│       │           │   │   ├── Africa
│       │           │   │   │   ├── Abidjan
│       │           │   │   │   ├── Accra
│       │           │   │   │   ├── Addis_Ababa
│       │           │   │   │   ├── Algiers
│       │           │   │   │   ├── Asmara
│       │           │   │   │   ├── Asmera
│       │           │   │   │   ├── Bamako
│       │           │   │   │   ├── Bangui
│       │           │   │   │   ├── Banjul
│       │           │   │   │   ├── Bissau
│       │           │   │   │   ├── Blantyre
│       │           │   │   │   ├── Brazzaville
│       │           │   │   │   ├── Bujumbura
│       │           │   │   │   ├── Cairo
│       │           │   │   │   ├── Casablanca
│       │           │   │   │   ├── Ceuta
│       │           │   │   │   ├── Conakry
│       │           │   │   │   ├── Dakar
│       │           │   │   │   ├── Dar_es_Salaam
│       │           │   │   │   ├── Djibouti
│       │           │   │   │   ├── Douala
│       │           │   │   │   ├── El_Aaiun
│       │           │   │   │   ├── Freetown
│       │           │   │   │   ├── Gaborone
│       │           │   │   │   ├── Harare
│       │           │   │   │   ├── Johannesburg
│       │           │   │   │   ├── Juba
│       │           │   │   │   ├── Kampala
│       │           │   │   │   ├── Khartoum
│       │           │   │   │   ├── Kigali
│       │           │   │   │   ├── Kinshasa
│       │           │   │   │   ├── Lagos
│       │           │   │   │   ├── Libreville
│       │           │   │   │   ├── Lome
│       │           │   │   │   ├── Luanda
│       │           │   │   │   ├── Lubumbashi
│       │           │   │   │   ├── Lusaka
│       │           │   │   │   ├── Malabo
│       │           │   │   │   ├── Maputo
│       │           │   │   │   ├── Maseru
│       │           │   │   │   ├── Mbabane
│       │           │   │   │   ├── Mogadishu
│       │           │   │   │   ├── Monrovia
│       │           │   │   │   ├── Nairobi
│       │           │   │   │   ├── Ndjamena
│       │           │   │   │   ├── Niamey
│       │           │   │   │   ├── Nouakchott
│       │           │   │   │   ├── Ouagadougou
│       │           │   │   │   ├── Porto-Novo
│       │           │   │   │   ├── Sao_Tome
│       │           │   │   │   ├── Timbuktu
│       │           │   │   │   ├── Tripoli
│       │           │   │   │   ├── Tunis
│       │           │   │   │   ├── Windhoek
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── America
│       │           │   │   │   ├── Adak
│       │           │   │   │   ├── Anchorage
│       │           │   │   │   ├── Anguilla
│       │           │   │   │   ├── Antigua
│       │           │   │   │   ├── Araguaina
│       │           │   │   │   ├── Argentina
│       │           │   │   │   │   ├── Buenos_Aires
│       │           │   │   │   │   ├── Catamarca
│       │           │   │   │   │   ├── ComodRivadavia
│       │           │   │   │   │   ├── Cordoba
│       │           │   │   │   │   ├── Jujuy
│       │           │   │   │   │   ├── La_Rioja
│       │           │   │   │   │   ├── Mendoza
│       │           │   │   │   │   ├── Rio_Gallegos
│       │           │   │   │   │   ├── Salta
│       │           │   │   │   │   ├── San_Juan
│       │           │   │   │   │   ├── San_Luis
│       │           │   │   │   │   ├── Tucuman
│       │           │   │   │   │   ├── Ushuaia
│       │           │   │   │   │   └── __init__.py
│       │           │   │   │   ├── Aruba
│       │           │   │   │   ├── Asuncion
│       │           │   │   │   ├── Atikokan
│       │           │   │   │   ├── Atka
│       │           │   │   │   ├── Bahia
│       │           │   │   │   ├── Bahia_Banderas
│       │           │   │   │   ├── Barbados
│       │           │   │   │   ├── Belem
│       │           │   │   │   ├── Belize
│       │           │   │   │   ├── Blanc-Sablon
│       │           │   │   │   ├── Boa_Vista
│       │           │   │   │   ├── Bogota
│       │           │   │   │   ├── Boise
│       │           │   │   │   ├── Buenos_Aires
│       │           │   │   │   ├── Cambridge_Bay
│       │           │   │   │   ├── Campo_Grande
│       │           │   │   │   ├── Cancun
│       │           │   │   │   ├── Caracas
│       │           │   │   │   ├── Catamarca
│       │           │   │   │   ├── Cayenne
│       │           │   │   │   ├── Cayman
│       │           │   │   │   ├── Chicago
│       │           │   │   │   ├── Chihuahua
│       │           │   │   │   ├── Ciudad_Juarez
│       │           │   │   │   ├── Coral_Harbour
│       │           │   │   │   ├── Cordoba
│       │           │   │   │   ├── Costa_Rica
│       │           │   │   │   ├── Coyhaique
│       │           │   │   │   ├── Creston
│       │           │   │   │   ├── Cuiaba
│       │           │   │   │   ├── Curacao
│       │           │   │   │   ├── Danmarkshavn
│       │           │   │   │   ├── Dawson
│       │           │   │   │   ├── Dawson_Creek
│       │           │   │   │   ├── Denver
│       │           │   │   │   ├── Detroit
│       │           │   │   │   ├── Dominica
│       │           │   │   │   ├── Edmonton
│       │           │   │   │   ├── Eirunepe
│       │           │   │   │   ├── El_Salvador
│       │           │   │   │   ├── Ensenada
│       │           │   │   │   ├── Fort_Nelson
│       │           │   │   │   ├── Fort_Wayne
│       │           │   │   │   ├── Fortaleza
│       │           │   │   │   ├── Glace_Bay
│       │           │   │   │   ├── Godthab
│       │           │   │   │   ├── Goose_Bay
│       │           │   │   │   ├── Grand_Turk
│       │           │   │   │   ├── Grenada
│       │           │   │   │   ├── Guadeloupe
│       │           │   │   │   ├── Guatemala
│       │           │   │   │   ├── Guayaquil
│       │           │   │   │   ├── Guyana
│       │           │   │   │   ├── Halifax
│       │           │   │   │   ├── Havana
│       │           │   │   │   ├── Hermosillo
│       │           │   │   │   ├── Indiana
│       │           │   │   │   │   ├── Indianapolis
│       │           │   │   │   │   ├── Knox
│       │           │   │   │   │   ├── Marengo
│       │           │   │   │   │   ├── Petersburg
│       │           │   │   │   │   ├── Tell_City
│       │           │   │   │   │   ├── Vevay
│       │           │   │   │   │   ├── Vincennes
│       │           │   │   │   │   ├── Winamac
│       │           │   │   │   │   └── __init__.py
│       │           │   │   │   ├── Indianapolis
│       │           │   │   │   ├── Inuvik
│       │           │   │   │   ├── Iqaluit
│       │           │   │   │   ├── Jamaica
│       │           │   │   │   ├── Jujuy
│       │           │   │   │   ├── Juneau
│       │           │   │   │   ├── Kentucky
│       │           │   │   │   │   ├── Louisville
│       │           │   │   │   │   ├── Monticello
│       │           │   │   │   │   └── __init__.py
│       │           │   │   │   ├── Knox_IN
│       │           │   │   │   ├── Kralendijk
│       │           │   │   │   ├── La_Paz
│       │           │   │   │   ├── Lima
│       │           │   │   │   ├── Los_Angeles
│       │           │   │   │   ├── Louisville
│       │           │   │   │   ├── Lower_Princes
│       │           │   │   │   ├── Maceio
│       │           │   │   │   ├── Managua
│       │           │   │   │   ├── Manaus
│       │           │   │   │   ├── Marigot
│       │           │   │   │   ├── Martinique
│       │           │   │   │   ├── Matamoros
│       │           │   │   │   ├── Mazatlan
│       │           │   │   │   ├── Mendoza
│       │           │   │   │   ├── Menominee
│       │           │   │   │   ├── Merida
│       │           │   │   │   ├── Metlakatla
│       │           │   │   │   ├── Mexico_City
│       │           │   │   │   ├── Miquelon
│       │           │   │   │   ├── Moncton
│       │           │   │   │   ├── Monterrey
│       │           │   │   │   ├── Montevideo
│       │           │   │   │   ├── Montreal
│       │           │   │   │   ├── Montserrat
│       │           │   │   │   ├── Nassau
│       │           │   │   │   ├── New_York
│       │           │   │   │   ├── Nipigon
│       │           │   │   │   ├── Nome
│       │           │   │   │   ├── Noronha
│       │           │   │   │   ├── North_Dakota
│       │           │   │   │   │   ├── Beulah
│       │           │   │   │   │   ├── Center
│       │           │   │   │   │   ├── New_Salem
│       │           │   │   │   │   └── __init__.py
│       │           │   │   │   ├── Nuuk
│       │           │   │   │   ├── Ojinaga
│       │           │   │   │   ├── Panama
│       │           │   │   │   ├── Pangnirtung
│       │           │   │   │   ├── Paramaribo
│       │           │   │   │   ├── Phoenix
│       │           │   │   │   ├── Port-au-Prince
│       │           │   │   │   ├── Port_of_Spain
│       │           │   │   │   ├── Porto_Acre
│       │           │   │   │   ├── Porto_Velho
│       │           │   │   │   ├── Puerto_Rico
│       │           │   │   │   ├── Punta_Arenas
│       │           │   │   │   ├── Rainy_River
│       │           │   │   │   ├── Rankin_Inlet
│       │           │   │   │   ├── Recife
│       │           │   │   │   ├── Regina
│       │           │   │   │   ├── Resolute
│       │           │   │   │   ├── Rio_Branco
│       │           │   │   │   ├── Rosario
│       │           │   │   │   ├── Santa_Isabel
│       │           │   │   │   ├── Santarem
│       │           │   │   │   ├── Santiago
│       │           │   │   │   ├── Santo_Domingo
│       │           │   │   │   ├── Sao_Paulo
│       │           │   │   │   ├── Scoresbysund
│       │           │   │   │   ├── Shiprock
│       │           │   │   │   ├── Sitka
│       │           │   │   │   ├── St_Barthelemy
│       │           │   │   │   ├── St_Johns
│       │           │   │   │   ├── St_Kitts
│       │           │   │   │   ├── St_Lucia
│       │           │   │   │   ├── St_Thomas
│       │           │   │   │   ├── St_Vincent
│       │           │   │   │   ├── Swift_Current
│       │           │   │   │   ├── Tegucigalpa
│       │           │   │   │   ├── Thule
│       │           │   │   │   ├── Thunder_Bay
│       │           │   │   │   ├── Tijuana
│       │           │   │   │   ├── Toronto
│       │           │   │   │   ├── Tortola
│       │           │   │   │   ├── Vancouver
│       │           │   │   │   ├── Virgin
│       │           │   │   │   ├── Whitehorse
│       │           │   │   │   ├── Winnipeg
│       │           │   │   │   ├── Yakutat
│       │           │   │   │   ├── Yellowknife
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Antarctica
│       │           │   │   │   ├── Casey
│       │           │   │   │   ├── Davis
│       │           │   │   │   ├── DumontDUrville
│       │           │   │   │   ├── Macquarie
│       │           │   │   │   ├── Mawson
│       │           │   │   │   ├── McMurdo
│       │           │   │   │   ├── Palmer
│       │           │   │   │   ├── Rothera
│       │           │   │   │   ├── South_Pole
│       │           │   │   │   ├── Syowa
│       │           │   │   │   ├── Troll
│       │           │   │   │   ├── Vostok
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Arctic
│       │           │   │   │   ├── Longyearbyen
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Asia
│       │           │   │   │   ├── Aden
│       │           │   │   │   ├── Almaty
│       │           │   │   │   ├── Amman
│       │           │   │   │   ├── Anadyr
│       │           │   │   │   ├── Aqtau
│       │           │   │   │   ├── Aqtobe
│       │           │   │   │   ├── Ashgabat
│       │           │   │   │   ├── Ashkhabad
│       │           │   │   │   ├── Atyrau
│       │           │   │   │   ├── Baghdad
│       │           │   │   │   ├── Bahrain
│       │           │   │   │   ├── Baku
│       │           │   │   │   ├── Bangkok
│       │           │   │   │   ├── Barnaul
│       │           │   │   │   ├── Beirut
│       │           │   │   │   ├── Bishkek
│       │           │   │   │   ├── Brunei
│       │           │   │   │   ├── Calcutta
│       │           │   │   │   ├── Chita
│       │           │   │   │   ├── Choibalsan
│       │           │   │   │   ├── Chongqing
│       │           │   │   │   ├── Chungking
│       │           │   │   │   ├── Colombo
│       │           │   │   │   ├── Dacca
│       │           │   │   │   ├── Damascus
│       │           │   │   │   ├── Dhaka
│       │           │   │   │   ├── Dili
│       │           │   │   │   ├── Dubai
│       │           │   │   │   ├── Dushanbe
│       │           │   │   │   ├── Famagusta
│       │           │   │   │   ├── Gaza
│       │           │   │   │   ├── Harbin
│       │           │   │   │   ├── Hebron
│       │           │   │   │   ├── Ho_Chi_Minh
│       │           │   │   │   ├── Hong_Kong
│       │           │   │   │   ├── Hovd
│       │           │   │   │   ├── Irkutsk
│       │           │   │   │   ├── Istanbul
│       │           │   │   │   ├── Jakarta
│       │           │   │   │   ├── Jayapura
│       │           │   │   │   ├── Jerusalem
│       │           │   │   │   ├── Kabul
│       │           │   │   │   ├── Kamchatka
│       │           │   │   │   ├── Karachi
│       │           │   │   │   ├── Kashgar
│       │           │   │   │   ├── Kathmandu
│       │           │   │   │   ├── Katmandu
│       │           │   │   │   ├── Khandyga
│       │           │   │   │   ├── Kolkata
│       │           │   │   │   ├── Krasnoyarsk
│       │           │   │   │   ├── Kuala_Lumpur
│       │           │   │   │   ├── Kuching
│       │           │   │   │   ├── Kuwait
│       │           │   │   │   ├── Macao
│       │           │   │   │   ├── Macau
│       │           │   │   │   ├── Magadan
│       │           │   │   │   ├── Makassar
│       │           │   │   │   ├── Manila
│       │           │   │   │   ├── Muscat
│       │           │   │   │   ├── Nicosia
│       │           │   │   │   ├── Novokuznetsk
│       │           │   │   │   ├── Novosibirsk
│       │           │   │   │   ├── Omsk
│       │           │   │   │   ├── Oral
│       │           │   │   │   ├── Phnom_Penh
│       │           │   │   │   ├── Pontianak
│       │           │   │   │   ├── Pyongyang
│       │           │   │   │   ├── Qatar
│       │           │   │   │   ├── Qostanay
│       │           │   │   │   ├── Qyzylorda
│       │           │   │   │   ├── Rangoon
│       │           │   │   │   ├── Riyadh
│       │           │   │   │   ├── Saigon
│       │           │   │   │   ├── Sakhalin
│       │           │   │   │   ├── Samarkand
│       │           │   │   │   ├── Seoul
│       │           │   │   │   ├── Shanghai
│       │           │   │   │   ├── Singapore
│       │           │   │   │   ├── Srednekolymsk
│       │           │   │   │   ├── Taipei
│       │           │   │   │   ├── Tashkent
│       │           │   │   │   ├── Tbilisi
│       │           │   │   │   ├── Tehran
│       │           │   │   │   ├── Tel_Aviv
│       │           │   │   │   ├── Thimbu
│       │           │   │   │   ├── Thimphu
│       │           │   │   │   ├── Tokyo
│       │           │   │   │   ├── Tomsk
│       │           │   │   │   ├── Ujung_Pandang
│       │           │   │   │   ├── Ulaanbaatar
│       │           │   │   │   ├── Ulan_Bator
│       │           │   │   │   ├── Urumqi
│       │           │   │   │   ├── Ust-Nera
│       │           │   │   │   ├── Vientiane
│       │           │   │   │   ├── Vladivostok
│       │           │   │   │   ├── Yakutsk
│       │           │   │   │   ├── Yangon
│       │           │   │   │   ├── Yekaterinburg
│       │           │   │   │   ├── Yerevan
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Atlantic
│       │           │   │   │   ├── Azores
│       │           │   │   │   ├── Bermuda
│       │           │   │   │   ├── Canary
│       │           │   │   │   ├── Cape_Verde
│       │           │   │   │   ├── Faeroe
│       │           │   │   │   ├── Faroe
│       │           │   │   │   ├── Jan_Mayen
│       │           │   │   │   ├── Madeira
│       │           │   │   │   ├── Reykjavik
│       │           │   │   │   ├── South_Georgia
│       │           │   │   │   ├── St_Helena
│       │           │   │   │   ├── Stanley
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Australia
│       │           │   │   │   ├── ACT
│       │           │   │   │   ├── Adelaide
│       │           │   │   │   ├── Brisbane
│       │           │   │   │   ├── Broken_Hill
│       │           │   │   │   ├── Canberra
│       │           │   │   │   ├── Currie
│       │           │   │   │   ├── Darwin
│       │           │   │   │   ├── Eucla
│       │           │   │   │   ├── Hobart
│       │           │   │   │   ├── LHI
│       │           │   │   │   ├── Lindeman
│       │           │   │   │   ├── Lord_Howe
│       │           │   │   │   ├── Melbourne
│       │           │   │   │   ├── NSW
│       │           │   │   │   ├── North
│       │           │   │   │   ├── Perth
│       │           │   │   │   ├── Queensland
│       │           │   │   │   ├── South
│       │           │   │   │   ├── Sydney
│       │           │   │   │   ├── Tasmania
│       │           │   │   │   ├── Victoria
│       │           │   │   │   ├── West
│       │           │   │   │   ├── Yancowinna
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Brazil
│       │           │   │   │   ├── Acre
│       │           │   │   │   ├── DeNoronha
│       │           │   │   │   ├── East
│       │           │   │   │   ├── West
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── CET
│       │           │   │   ├── CST6CDT
│       │           │   │   ├── Canada
│       │           │   │   │   ├── Atlantic
│       │           │   │   │   ├── Central
│       │           │   │   │   ├── Eastern
│       │           │   │   │   ├── Mountain
│       │           │   │   │   ├── Newfoundland
│       │           │   │   │   ├── Pacific
│       │           │   │   │   ├── Saskatchewan
│       │           │   │   │   ├── Yukon
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Chile
│       │           │   │   │   ├── Continental
│       │           │   │   │   ├── EasterIsland
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Cuba
│       │           │   │   ├── EET
│       │           │   │   ├── EST
│       │           │   │   ├── EST5EDT
│       │           │   │   ├── Egypt
│       │           │   │   ├── Eire
│       │           │   │   ├── Etc
│       │           │   │   │   ├── GMT
│       │           │   │   │   ├── GMT+0
│       │           │   │   │   ├── GMT+1
│       │           │   │   │   ├── GMT+10
│       │           │   │   │   ├── GMT+11
│       │           │   │   │   ├── GMT+12
│       │           │   │   │   ├── GMT+2
│       │           │   │   │   ├── GMT+3
│       │           │   │   │   ├── GMT+4
│       │           │   │   │   ├── GMT+5
│       │           │   │   │   ├── GMT+6
│       │           │   │   │   ├── GMT+7
│       │           │   │   │   ├── GMT+8
│       │           │   │   │   ├── GMT+9
│       │           │   │   │   ├── GMT-0
│       │           │   │   │   ├── GMT-1
│       │           │   │   │   ├── GMT-10
│       │           │   │   │   ├── GMT-11
│       │           │   │   │   ├── GMT-12
│       │           │   │   │   ├── GMT-13
│       │           │   │   │   ├── GMT-14
│       │           │   │   │   ├── GMT-2
│       │           │   │   │   ├── GMT-3
│       │           │   │   │   ├── GMT-4
│       │           │   │   │   ├── GMT-5
│       │           │   │   │   ├── GMT-6
│       │           │   │   │   ├── GMT-7
│       │           │   │   │   ├── GMT-8
│       │           │   │   │   ├── GMT-9
│       │           │   │   │   ├── GMT0
│       │           │   │   │   ├── Greenwich
│       │           │   │   │   ├── UCT
│       │           │   │   │   ├── UTC
│       │           │   │   │   ├── Universal
│       │           │   │   │   ├── Zulu
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Europe
│       │           │   │   │   ├── Amsterdam
│       │           │   │   │   ├── Andorra
│       │           │   │   │   ├── Astrakhan
│       │           │   │   │   ├── Athens
│       │           │   │   │   ├── Belfast
│       │           │   │   │   ├── Belgrade
│       │           │   │   │   ├── Berlin
│       │           │   │   │   ├── Bratislava
│       │           │   │   │   ├── Brussels
│       │           │   │   │   ├── Bucharest
│       │           │   │   │   ├── Budapest
│       │           │   │   │   ├── Busingen
│       │           │   │   │   ├── Chisinau
│       │           │   │   │   ├── Copenhagen
│       │           │   │   │   ├── Dublin
│       │           │   │   │   ├── Gibraltar
│       │           │   │   │   ├── Guernsey
│       │           │   │   │   ├── Helsinki
│       │           │   │   │   ├── Isle_of_Man
│       │           │   │   │   ├── Istanbul
│       │           │   │   │   ├── Jersey
│       │           │   │   │   ├── Kaliningrad
│       │           │   │   │   ├── Kiev
│       │           │   │   │   ├── Kirov
│       │           │   │   │   ├── Kyiv
│       │           │   │   │   ├── Lisbon
│       │           │   │   │   ├── Ljubljana
│       │           │   │   │   ├── London
│       │           │   │   │   ├── Luxembourg
│       │           │   │   │   ├── Madrid
│       │           │   │   │   ├── Malta
│       │           │   │   │   ├── Mariehamn
│       │           │   │   │   ├── Minsk
│       │           │   │   │   ├── Monaco
│       │           │   │   │   ├── Moscow
│       │           │   │   │   ├── Nicosia
│       │           │   │   │   ├── Oslo
│       │           │   │   │   ├── Paris
│       │           │   │   │   ├── Podgorica
│       │           │   │   │   ├── Prague
│       │           │   │   │   ├── Riga
│       │           │   │   │   ├── Rome
│       │           │   │   │   ├── Samara
│       │           │   │   │   ├── San_Marino
│       │           │   │   │   ├── Sarajevo
│       │           │   │   │   ├── Saratov
│       │           │   │   │   ├── Simferopol
│       │           │   │   │   ├── Skopje
│       │           │   │   │   ├── Sofia
│       │           │   │   │   ├── Stockholm
│       │           │   │   │   ├── Tallinn
│       │           │   │   │   ├── Tirane
│       │           │   │   │   ├── Tiraspol
│       │           │   │   │   ├── Ulyanovsk
│       │           │   │   │   ├── Uzhgorod
│       │           │   │   │   ├── Vaduz
│       │           │   │   │   ├── Vatican
│       │           │   │   │   ├── Vienna
│       │           │   │   │   ├── Vilnius
│       │           │   │   │   ├── Volgograd
│       │           │   │   │   ├── Warsaw
│       │           │   │   │   ├── Zagreb
│       │           │   │   │   ├── Zaporozhye
│       │           │   │   │   ├── Zurich
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Factory
│       │           │   │   ├── GB
│       │           │   │   ├── GB-Eire
│       │           │   │   ├── GMT
│       │           │   │   ├── GMT+0
│       │           │   │   ├── GMT-0
│       │           │   │   ├── GMT0
│       │           │   │   ├── Greenwich
│       │           │   │   ├── HST
│       │           │   │   ├── Hongkong
│       │           │   │   ├── Iceland
│       │           │   │   ├── Indian
│       │           │   │   │   ├── Antananarivo
│       │           │   │   │   ├── Chagos
│       │           │   │   │   ├── Christmas
│       │           │   │   │   ├── Cocos
│       │           │   │   │   ├── Comoro
│       │           │   │   │   ├── Kerguelen
│       │           │   │   │   ├── Mahe
│       │           │   │   │   ├── Maldives
│       │           │   │   │   ├── Mauritius
│       │           │   │   │   ├── Mayotte
│       │           │   │   │   ├── Reunion
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Iran
│       │           │   │   ├── Israel
│       │           │   │   ├── Jamaica
│       │           │   │   ├── Japan
│       │           │   │   ├── Kwajalein
│       │           │   │   ├── Libya
│       │           │   │   ├── MET
│       │           │   │   ├── MST
│       │           │   │   ├── MST7MDT
│       │           │   │   ├── Mexico
│       │           │   │   │   ├── BajaNorte
│       │           │   │   │   ├── BajaSur
│       │           │   │   │   ├── General
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── NZ
│       │           │   │   ├── NZ-CHAT
│       │           │   │   ├── Navajo
│       │           │   │   ├── PRC
│       │           │   │   ├── PST8PDT
│       │           │   │   ├── Pacific
│       │           │   │   │   ├── Apia
│       │           │   │   │   ├── Auckland
│       │           │   │   │   ├── Bougainville
│       │           │   │   │   ├── Chatham
│       │           │   │   │   ├── Chuuk
│       │           │   │   │   ├── Easter
│       │           │   │   │   ├── Efate
│       │           │   │   │   ├── Enderbury
│       │           │   │   │   ├── Fakaofo
│       │           │   │   │   ├── Fiji
│       │           │   │   │   ├── Funafuti
│       │           │   │   │   ├── Galapagos
│       │           │   │   │   ├── Gambier
│       │           │   │   │   ├── Guadalcanal
│       │           │   │   │   ├── Guam
│       │           │   │   │   ├── Honolulu
│       │           │   │   │   ├── Johnston
│       │           │   │   │   ├── Kanton
│       │           │   │   │   ├── Kiritimati
│       │           │   │   │   ├── Kosrae
│       │           │   │   │   ├── Kwajalein
│       │           │   │   │   ├── Majuro
│       │           │   │   │   ├── Marquesas
│       │           │   │   │   ├── Midway
│       │           │   │   │   ├── Nauru
│       │           │   │   │   ├── Niue
│       │           │   │   │   ├── Norfolk
│       │           │   │   │   ├── Noumea
│       │           │   │   │   ├── Pago_Pago
│       │           │   │   │   ├── Palau
│       │           │   │   │   ├── Pitcairn
│       │           │   │   │   ├── Pohnpei
│       │           │   │   │   ├── Ponape
│       │           │   │   │   ├── Port_Moresby
│       │           │   │   │   ├── Rarotonga
│       │           │   │   │   ├── Saipan
│       │           │   │   │   ├── Samoa
│       │           │   │   │   ├── Tahiti
│       │           │   │   │   ├── Tarawa
│       │           │   │   │   ├── Tongatapu
│       │           │   │   │   ├── Truk
│       │           │   │   │   ├── Wake
│       │           │   │   │   ├── Wallis
│       │           │   │   │   ├── Yap
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── Poland
│       │           │   │   ├── Portugal
│       │           │   │   ├── ROC
│       │           │   │   ├── ROK
│       │           │   │   ├── Singapore
│       │           │   │   ├── Turkey
│       │           │   │   ├── UCT
│       │           │   │   ├── US
│       │           │   │   │   ├── Alaska
│       │           │   │   │   ├── Aleutian
│       │           │   │   │   ├── Arizona
│       │           │   │   │   ├── Central
│       │           │   │   │   ├── East-Indiana
│       │           │   │   │   ├── Eastern
│       │           │   │   │   ├── Hawaii
│       │           │   │   │   ├── Indiana-Starke
│       │           │   │   │   ├── Michigan
│       │           │   │   │   ├── Mountain
│       │           │   │   │   ├── Pacific
│       │           │   │   │   ├── Samoa
│       │           │   │   │   └── __init__.py
│       │           │   │   ├── UTC
│       │           │   │   ├── Universal
│       │           │   │   ├── W-SU
│       │           │   │   ├── WET
│       │           │   │   ├── Zulu
│       │           │   │   ├── __init__.py
│       │           │   │   ├── iso3166.tab
│       │           │   │   ├── leapseconds
│       │           │   │   ├── tzdata.zi
│       │           │   │   ├── zone.tab
│       │           │   │   ├── zone1970.tab
│       │           │   │   └── zonenow.tab
│       │           │   └── zones
│       │           ├── tzdata-2025.3.dist-info
│       │           │   ├── INSTALLER
│       │           │   ├── METADATA
│       │           │   ├── RECORD
│       │           │   ├── WHEEL
│       │           │   ├── licenses
│       │           │   │   ├── LICENSE
│       │           │   │   └── licenses
│       │           │   │       └── LICENSE_APACHE
│       │           │   └── top_level.txt
│       │           ├── werkzeug
│       │           │   ├── __init__.py
│       │           │   ├── _internal.py
│       │           │   ├── _reloader.py
│       │           │   ├── datastructures
│       │           │   │   ├── __init__.py
│       │           │   │   ├── accept.py
│       │           │   │   ├── auth.py
│       │           │   │   ├── cache_control.py
│       │           │   │   ├── csp.py
│       │           │   │   ├── etag.py
│       │           │   │   ├── file_storage.py
│       │           │   │   ├── headers.py
│       │           │   │   ├── mixins.py
│       │           │   │   ├── range.py
│       │           │   │   └── structures.py
│       │           │   ├── debug
│       │           │   │   ├── __init__.py
│       │           │   │   ├── console.py
│       │           │   │   ├── repr.py
│       │           │   │   ├── shared
│       │           │   │   │   ├── ICON_LICENSE.md
│       │           │   │   │   ├── console.png
│       │           │   │   │   ├── debugger.js
│       │           │   │   │   ├── less.png
│       │           │   │   │   ├── more.png
│       │           │   │   │   └── style.css
│       │           │   │   └── tbtools.py
│       │           │   ├── exceptions.py
│       │           │   ├── formparser.py
│       │           │   ├── http.py
│       │           │   ├── local.py
│       │           │   ├── middleware
│       │           │   │   ├── __init__.py
│       │           │   │   ├── dispatcher.py
│       │           │   │   ├── http_proxy.py
│       │           │   │   ├── lint.py
│       │           │   │   ├── profiler.py
│       │           │   │   ├── proxy_fix.py
│       │           │   │   └── shared_data.py
│       │           │   ├── py.typed
│       │           │   ├── routing
│       │           │   │   ├── __init__.py
│       │           │   │   ├── converters.py
│       │           │   │   ├── exceptions.py
│       │           │   │   ├── map.py
│       │           │   │   ├── matcher.py
│       │           │   │   └── rules.py
│       │           │   ├── sansio
│       │           │   │   ├── __init__.py
│       │           │   │   ├── http.py
│       │           │   │   ├── multipart.py
│       │           │   │   ├── request.py
│       │           │   │   ├── response.py
│       │           │   │   └── utils.py
│       │           │   ├── security.py
│       │           │   ├── serving.py
│       │           │   ├── test.py
│       │           │   ├── testapp.py
│       │           │   ├── urls.py
│       │           │   ├── user_agent.py
│       │           │   ├── utils.py
│       │           │   ├── wrappers
│       │           │   │   ├── __init__.py
│       │           │   │   ├── request.py
│       │           │   │   └── response.py
│       │           │   └── wsgi.py
│       │           └── werkzeug-3.1.6.dist-info
│       │               ├── INSTALLER
│       │               ├── METADATA
│       │               ├── RECORD
│       │               ├── WHEEL
│       │               └── licenses
│       │                   └── LICENSE.txt
│       └── lib64
├── frontend
│   ├── bun.lock
│   ├── bun.lockb
│   ├── components.json
│   ├── eslint.config.js
│   ├── index.html
│   ├── package.json
│   ├── postcss.config.js
│   ├── public
│   │   ├── favicon.ico
│   │   ├── placeholder.svg
│   │   └── robots.txt
│   ├── src
│   │   ├── App.css
│   │   ├── App.tsx
│   │   ├── components
│   │   │   ├── NavLink.tsx
│   │   │   ├── PredictionForm.tsx
│   │   │   ├── PredictionReport.tsx
│   │   │   └── ui
│   │   │       ├── accordion.tsx
│   │   │       ├── alert-dialog.tsx
│   │   │       ├── alert.tsx
│   │   │       ├── aspect-ratio.tsx
│   │   │       ├── avatar.tsx
│   │   │       ├── badge.tsx
│   │   │       ├── breadcrumb.tsx
│   │   │       ├── button.tsx
│   │   │       ├── calendar.tsx
│   │   │       ├── card.tsx
│   │   │       ├── carousel.tsx
│   │   │       ├── chart.tsx
│   │   │       ├── checkbox.tsx
│   │   │       ├── collapsible.tsx
│   │   │       ├── command.tsx
│   │   │       ├── context-menu.tsx
│   │   │       ├── dialog.tsx
│   │   │       ├── drawer.tsx
│   │   │       ├── dropdown-menu.tsx
│   │   │       ├── form.tsx
│   │   │       ├── hover-card.tsx
│   │   │       ├── input-otp.tsx
│   │   │       ├── input.tsx
│   │   │       ├── label.tsx
│   │   │       ├── menubar.tsx
│   │   │       ├── navigation-menu.tsx
│   │   │       ├── pagination.tsx
│   │   │       ├── popover.tsx
│   │   │       ├── progress.tsx
│   │   │       ├── radio-group.tsx
│   │   │       ├── resizable.tsx
│   │   │       ├── scroll-area.tsx
│   │   │       ├── select.tsx
│   │   │       ├── separator.tsx
│   │   │       ├── sheet.tsx
│   │   │       ├── sidebar.tsx
│   │   │       ├── skeleton.tsx
│   │   │       ├── slider.tsx
│   │   │       ├── sonner.tsx
│   │   │       ├── switch.tsx
│   │   │       ├── table.tsx
│   │   │       ├── tabs.tsx
│   │   │       ├── textarea.tsx
│   │   │       ├── toast.tsx
│   │   │       ├── toaster.tsx
│   │   │       ├── toggle-group.tsx
│   │   │       ├── toggle.tsx
│   │   │       ├── tooltip.tsx
│   │   │       └── use-toast.ts
│   │   ├── hooks
│   │   │   ├── use-mobile.tsx
│   │   │   └── use-toast.ts
│   │   ├── index.css
│   │   ├── lib
│   │   │   ├── apiClient.ts
│   │   │   ├── predictionEngine.ts
│   │   │   └── utils.ts
│   │   ├── main.tsx
│   │   ├── pages
│   │   │   ├── Index.tsx
│   │   │   └── NotFound.tsx
│   │   ├── test
│   │   │   ├── example.test.ts
│   │   │   └── setup.ts
│   │   └── vite-env.d.ts
│   ├── tailwind.config.ts
│   ├── tsconfig.app.json
│   ├── tsconfig.json
│   ├── tsconfig.node.json
│   ├── vite.config.ts
│   └── vitest.config.ts
└── vitest.config.ts
```

## 👥 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Clone** your fork: `git clone https://github.com/your-username/repo.git`
3. **Create** a new branch: `git checkout -b feature/your-feature`
4. **Commit** your changes: `git commit -am 'Add some feature'`
5. **Push** to your branch: `git push origin feature/your-feature`
6. **Open** a pull request

Please ensure your code follows the project's style guidelines and includes tests where applicable.

---
*This README was generated with ❤️ by [ReadmeBuddy](https://readmebuddy.com)*
