from enum import IntFlag

import comtypes.gen._00020430_0000_0000_C000_000000000046_0_2_0 as __wrapper_module__
from comtypes.gen._00020430_0000_0000_C000_000000000046_0_2_0 import (
    OLE_COLOR, HRESULT, IPictureDisp, Gray, EXCEPINFO, BSTR,
    OLE_ENABLEDEFAULTBOOL, _check_version, StdFont,
    OLE_XPOS_CONTAINER, FONTSTRIKETHROUGH, VgaColor, IDispatch, Color,
    Font, OLE_YPOS_CONTAINER, IFont, StdPicture, OLE_YPOS_HIMETRIC,
    IPicture, OLE_XSIZE_HIMETRIC, OLE_XSIZE_PIXELS, OLE_YPOS_PIXELS,
    Library, DISPPARAMS, _lcid, OLE_XPOS_PIXELS, OLE_YSIZE_PIXELS,
    OLE_YSIZE_HIMETRIC, Default, FONTUNDERSCORE, VARIANT_BOOL,
    IEnumVARIANT, DISPMETHOD, IFontDisp, Picture, OLE_XSIZE_CONTAINER,
    FONTBOLD, OLE_CANCELBOOL, OLE_OPTEXCLUSIVE, Checked, Monochrome,
    FONTNAME, IFontEventsDisp, OLE_YSIZE_CONTAINER, GUID,
    OLE_XPOS_HIMETRIC, dispid, Unchecked, DISPPROPERTY, COMMETHOD,
    FontEvents, FONTITALIC, OLE_HANDLE, CoClass, FONTSIZE, IUnknown,
    typelib_path
)


class OLE_TRISTATE(IntFlag):
    Unchecked = 0
    Checked = 1
    Gray = 2


class LoadPictureConstants(IntFlag):
    Default = 0
    Monochrome = 1
    VgaColor = 2
    Color = 4


__all__ = [
    'OLE_XSIZE_HIMETRIC', 'OLE_XSIZE_PIXELS', 'OLE_COLOR',
    'OLE_YPOS_PIXELS', 'IPictureDisp', 'Library', 'Gray',
    'OLE_XPOS_PIXELS', 'OLE_YSIZE_PIXELS', 'OLE_YSIZE_HIMETRIC',
    'Default', 'FONTUNDERSCORE', 'IFontDisp', 'OLE_ENABLEDEFAULTBOOL',
    'Picture', 'OLE_XSIZE_CONTAINER', 'FONTBOLD', 'OLE_CANCELBOOL',
    'OLE_XPOS_CONTAINER', 'StdFont', 'Checked', 'Monochrome',
    'FONTSTRIKETHROUGH', 'FONTNAME', 'OLE_OPTEXCLUSIVE',
    'IFontEventsDisp', 'OLE_YSIZE_CONTAINER', 'VgaColor',
    'LoadPictureConstants', 'OLE_XPOS_HIMETRIC', 'Unchecked',
    'FontEvents', 'FONTITALIC', 'OLE_HANDLE', 'Color', 'Font',
    'FONTSIZE', 'OLE_YPOS_CONTAINER', 'IFont', 'OLE_TRISTATE',
    'StdPicture', 'OLE_YPOS_HIMETRIC', 'IPicture', 'typelib_path'
]

