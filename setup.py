from setuptools import setup, Extension
import pybind11

ext = Extension(
    "fastb64",
    sources=["base64_module.cpp"],
    include_dirs=[pybind11.get_include()],
    language="c++",
    extra_compile_args=["-std=c++14", "-O3"],
)

setup(
    name="fastb64",
    version="0.1.0",
    description="Fast C++ base64 file encoder, exposed to Python via pybind11",
    ext_modules=[ext],
)
