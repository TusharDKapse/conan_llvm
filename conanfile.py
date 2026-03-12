from conan import ConanFile
from conan.tools.files import copy, get
import os

class LLVMConan(ConanFile):
    name = "llvm"
    version = "22.1.1"
    package_type = "application"

    settings = "os", "arch"

    exports_sources = "toolchain/*"
    
    def build(self):
        if self.settings.os == "Windows":
            url = ("https://github.com/llvm/llvm-project/releases/download/llvmorg-22.1.1/clang+llvm-22.1.1-x86_64-pc-windows-msvc.tar.xz")
            #archive_path = os.path.join(self.export_sources_folder, "toolchain", "LLVM-22.1.1-Linux-X64.tar.xz")
            #url=f"file://{archive_path}"
            get(self, url, destination=self.build_folder, strip_root = True)
        elif self.settings.os == "Linux":
            url = ("https://github.com/llvm/llvm-project/releases/download/llvmorg-22.1.1/LLVM-22.1.1-Linux-X64.tar.xz")
            #archive_path = os.path.join(self.export_sources_folder, "toolchain", "LLVM-22.1.1-Linux-X64.tar.xz")
            #url=f"file://{archive_path}"
            get(self, url, destination=self.build_folder, strip_root = True)
        else:
            raise Exception("Unsupported OS")

    def package(self):
        copy(self, "*", src=self.build_folder, dst=self.package_folder)
        
    def package_info(self):
        bin_path = os.path.join(self.package_folder, "bin")
        self.buildenv_info.append_path("PATH", bin_path)
