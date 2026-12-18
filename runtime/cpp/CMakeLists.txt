cmake_minimum_required(VERSION 3.15)
project(sensevoice_deploy VERSION 0.0.1)

# Common setup
include("${CMAKE_CURRENT_SOURCE_DIR}/tools/cmake/common_setup.cmake")

add_executable(sensevoice-infer ${sources})
# No stdc++fs: avoid libbsnnrt 0.13.0 GCC 8 std::filesystem symbol conflict.
target_link_libraries(sensevoice-infer ${BSNN_LIB} ${BSRPC_LIB} pthread dl)
target_link_options(sensevoice-infer PRIVATE $<$<CONFIG:Release>:-s>)

install(TARGETS sensevoice-infer DESTINATION ${CMAKE_CURRENT_SOURCE_DIR}/prebuild/app)
