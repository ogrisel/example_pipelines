#!/bin/bash
set -euo pipefail

package_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
workspace_dir=$(cd "${package_dir}/.." && pwd)
build_root=${CPYTHON_PR163289_BUILD_ROOT:-"${workspace_dir}/.pixi/cpython-pr163289"}
install_dir="${build_root}/install"
source_url="https://github.com/python/cpython/archive/refs/tags/v3.14.11.tar.gz"
source_sha256="eb3fd01000754d0468d880da444fab45d4352af0ccca00a7d65150600d46fff3"

fingerprint=$(
    {
        sha256sum \
            "${package_dir}/pr163289.patch" \
            "${package_dir}/build.sh" \
            "${package_dir}/pixi.toml" \
            "${package_dir}/pixi.lock"
        printf '%s\n' "${source_url}" "${source_sha256}"
    } | sha256sum | awk '{print $1}'
)

if [[ "${1:-}" != "--inner" ]]; then
    mkdir -p "${build_root}"
    exec 9>"${build_root}/build.lock"
    flock 9

    if [[ -x "${install_dir}/bin/python3.14t" && -f "${build_root}/fingerprint" ]] \
        && [[ "$(cat "${build_root}/fingerprint")" == "${fingerprint}" ]]; then
        exit 0
    fi

    export CPYTHON_PR163289_BUILD_ROOT="${build_root}"
    export CPYTHON_PR163289_FINGERPRINT="${fingerprint}"
    pixi run --locked --manifest-path "${package_dir}/pixi.toml" build
    exit $?
fi

: "${CPYTHON_PR163289_BUILD_ROOT:?missing build root}"
: "${CPYTHON_PR163289_FINGERPRINT:?missing build fingerprint}"

archive="${build_root}/cpython-3.14.11.tar.gz"
source_dir="${build_root}/src"
build_dir="${build_root}/build"
patch_sha256=$(sha256sum "${package_dir}/pr163289.patch" | awk '{print $1}')

mkdir -p "${build_root}"
if [[ ! -f "${archive}" ]] \
    || ! printf '%s  %s\n' "${source_sha256}" "${archive}" | sha256sum -c --status; then
    curl -fsSL --retry 3 "${source_url}" -o "${archive}.download"
    printf '%s  %s\n' "${source_sha256}" "${archive}.download" | sha256sum -c -
    mv "${archive}.download" "${archive}"
fi

if [[ ! -f "${source_dir}/.pr163289-patch" ]] \
    || [[ "$(cat "${source_dir}/.pr163289-patch")" != "${patch_sha256}" ]]; then
    rm -rf "${source_dir}"
    mkdir -p "${source_dir}"
    tar -xzf "${archive}" -C "${source_dir}" --strip-components=1
    patch -d "${source_dir}" -p1 -i "${package_dir}/pr163289.patch"
    printf '%s\n' "${patch_sha256}" > "${source_dir}/.pr163289-patch"
fi

rm -rf "${build_dir}" "${install_dir}"
mkdir -p "${build_dir}" "${install_dir}"
cd "${build_dir}"

"${source_dir}/configure" \
    --prefix="${install_dir}" \
    --enable-shared \
    --disable-gil \
    --with-ensurepip=no \
    --with-system-expat \
    --with-openssl="${CONDA_PREFIX}" \
    --srcdir="${source_dir}"

make -j"${CPU_COUNT:-2}"
make install

ln -sf python3.14t "${install_dir}/bin/python"
ln -sf python3.14t "${install_dir}/bin/python3"
ln -sf python3.14t "${install_dir}/bin/python3.14"

LD_LIBRARY_PATH="${install_dir}/lib:${CONDA_PREFIX}/lib${LD_LIBRARY_PATH:+:${LD_LIBRARY_PATH}}" \
    "${install_dir}/bin/python3.14t" -c \
    'import sys, sysconfig, ssl; assert sys.version_info[:3] == (3, 14, 11); assert not sys._is_gil_enabled(); assert sysconfig.get_config_var("ABIFLAGS") == "t"; assert sysconfig.get_config_var("EXT_SUFFIX") == ".cpython-314t-x86_64-linux-gnu.so"; import _ssl; print(sys.version); print(ssl.OPENSSL_VERSION)'

printf '%s\n' "${CPYTHON_PR163289_FINGERPRINT}" > "${build_root}/fingerprint"
