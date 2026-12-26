# Distributed under the OSI-approved BSD 3-Clause License.  See accompanying
# file Copyright.txt or https://cmake.org/licensing for details.

cmake_minimum_required(VERSION 3.5)

# If CMAKE_DISABLE_SOURCE_CHANGES is set to true and the source directory is an
# existing directory in our source tree, calling file(MAKE_DIRECTORY) on it
# would cause a fatal error, even though it would be a no-op.
if(NOT EXISTS "/root/ai-workspace/knowledge-operations/PROJECTS/Project Dusklight/extracted/dusklight-2.0.3/build/android-arm64/_deps/dawn_prebuilt-src")
  file(MAKE_DIRECTORY "/root/ai-workspace/knowledge-operations/PROJECTS/Project Dusklight/extracted/dusklight-2.0.3/build/android-arm64/_deps/dawn_prebuilt-src")
endif()
file(MAKE_DIRECTORY
  "/root/ai-workspace/knowledge-operations/PROJECTS/Project Dusklight/extracted/dusklight-2.0.3/build/android-arm64/_deps/dawn_prebuilt-build"
  "/root/ai-workspace/knowledge-operations/PROJECTS/Project Dusklight/extracted/dusklight-2.0.3/build/android-arm64/_deps/dawn_prebuilt-subbuild/dawn_prebuilt-populate-prefix"
  "/root/ai-workspace/knowledge-operations/PROJECTS/Project Dusklight/extracted/dusklight-2.0.3/build/android-arm64/_deps/dawn_prebuilt-subbuild/dawn_prebuilt-populate-prefix/tmp"
  "/root/ai-workspace/knowledge-operations/PROJECTS/Project Dusklight/extracted/dusklight-2.0.3/build/android-arm64/_deps/dawn_prebuilt-subbuild/dawn_prebuilt-populate-prefix/src/dawn_prebuilt-populate-stamp"
  "/root/ai-workspace/knowledge-operations/PROJECTS/Project Dusklight/extracted/dusklight-2.0.3/build/android-arm64/_deps/dawn_prebuilt-subbuild/dawn_prebuilt-populate-prefix/src"
  "/root/ai-workspace/knowledge-operations/PROJECTS/Project Dusklight/extracted/dusklight-2.0.3/build/android-arm64/_deps/dawn_prebuilt-subbuild/dawn_prebuilt-populate-prefix/src/dawn_prebuilt-populate-stamp"
)

set(configSubDirs )
foreach(subDir IN LISTS configSubDirs)
    file(MAKE_DIRECTORY "/root/ai-workspace/knowledge-operations/PROJECTS/Project Dusklight/extracted/dusklight-2.0.3/build/android-arm64/_deps/dawn_prebuilt-subbuild/dawn_prebuilt-populate-prefix/src/dawn_prebuilt-populate-stamp/${subDir}")
endforeach()
if(cfgdir)
  file(MAKE_DIRECTORY "/root/ai-workspace/knowledge-operations/PROJECTS/Project Dusklight/extracted/dusklight-2.0.3/build/android-arm64/_deps/dawn_prebuilt-subbuild/dawn_prebuilt-populate-prefix/src/dawn_prebuilt-populate-stamp${cfgdir}") # cfgdir has leading slash
endif()
