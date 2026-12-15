from enum import IntFlag

import comtypes.gen._BDC713D0_9286_4488_AAC7_CCD925590D1C_0_1_0 as __wrapper_module__
from comtypes.gen._BDC713D0_9286_4488_AAC7_CCD925590D1C_0_1_0 import (
    exmFile, GUID, HRESULT, typelib_path, VARIANT, TDataDescriptor,
    Library, dispid, _lcid, _midlSAFEARRAY, exmMemMapFile, COMMETHOD,
    helpstring, CoClass, IMVTU_ServerEvents, BSTR, THandleArray,
    _check_version, MVTU_Server, IMVTU_Server
)


class TExchangeMethod(IntFlag):
    exmFile = 0
    exmMemMapFile = 1


__all__ = [
    'IMVTU_Server', 'exmFile', 'exmMemMapFile', 'IMVTU_ServerEvents',
    'TDataDescriptor', 'Library', 'THandleArray', 'TExchangeMethod',
    'MVTU_Server', 'typelib_path'
]

