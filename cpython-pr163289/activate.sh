#!/bin/bash

_cpython_pr163289_workspace=${PIXI_WORKSPACE_ROOT:-${PIXI_PROJECT_ROOT:?PIXI_WORKSPACE_ROOT is not set}}
"${_cpython_pr163289_workspace}/cpython-pr163289/build.sh" || return 1

_cpython_pr163289_prefix="${_cpython_pr163289_workspace}/.pixi/cpython-pr163289/install"
_cpython_pr163289_build_prefix="${_cpython_pr163289_workspace}/cpython-pr163289/.pixi/envs/default"

export PYTHONHOME="${CONDA_PREFIX}"
export PATH="${_cpython_pr163289_prefix}/bin:${PATH}"
export LD_LIBRARY_PATH="${_cpython_pr163289_prefix}/lib:${_cpython_pr163289_build_prefix}/lib:${CONDA_PREFIX}/lib${LD_LIBRARY_PATH:+:${LD_LIBRARY_PATH}}"

unset _cpython_pr163289_workspace _cpython_pr163289_prefix _cpython_pr163289_build_prefix
