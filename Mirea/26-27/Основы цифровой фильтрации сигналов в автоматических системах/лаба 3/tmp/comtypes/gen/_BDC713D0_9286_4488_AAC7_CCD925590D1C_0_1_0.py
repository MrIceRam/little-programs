# -*- coding: mbcs -*-

from ctypes import *
import comtypes.gen._00020430_0000_0000_C000_000000000046_0_2_0
from comtypes import (
    _check_version, BSTR, CoClass, COMMETHOD, dispid, GUID, helpstring
)
from comtypes.automation import _midlSAFEARRAY, VARIANT
from ctypes import HRESULT
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from comtypes import hints


_lcid = 0  # change this if required
typelib_path = 'C:\\SimInTech64\\bin\\mmain.exe'

# values for enumeration 'TExchangeMethod'
exmFile = 0
exmMemMapFile = 1
TExchangeMethod = c_int  # enum



class IMVTU_ServerEvents(comtypes.gen._00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """DispInterface IMVTU_ServerEvents"""
    _case_insensitive_ = True
    _iid_ = GUID('{A2C0F130-4AB8-49A8-AA05-B58E17BB05C8}')
    _idlflags_ = []
    _methods_ = []


IMVTU_ServerEvents._disp_methods_ = [
]

THandleArray = _midlSAFEARRAY(c_longlong)


class MVTU_Server(CoClass):
    """CoClass MVTU_Server"""
    _reg_clsid_ = GUID('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{BDC713D0-9286-4488-AAC7-CCD925590D1C}', 1, 0)


class IMVTU_Server(comtypes.gen._00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Interface IMVTU_Server"""
    _case_insensitive_ = True
    _iid_ = GUID('{145848B3-2BE8-4497-9A6B-8A42DA658844}')
    _idlflags_ = ['dual', 'oleautomation']

    if TYPE_CHECKING:  # commembers
        def GetProjectCount(self) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РѕР±С‰РµРµ РєРѕР»РёС‡РµСЃС‚РІРѕ Р·Р°РіСЂСѓР¶РµРЅРЅС‹С… РїСЂРѕРµРєС‚РѕРІ"""; ...
        def GetProjectIdByNumber(self, PrjNumber: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїСЂРѕРµРєС‚Р° РїРѕ РёРЅРґРµРєСЃСѓ"""; ...
        def GetProjectIdByFileName(self, PrjFileName: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїСЂРѕРµРєС‚Р° РїРѕ РёРјРµРЅРё С„Р°Р№Р»Р°"""; ...
        def OpenExchangeFile(self, ExchangeMethod: hints.Incomplete, FileName: hints.Incomplete) -> hints.Incomplete: """РЎРѕР·РґР°РЅРёРµ СЃС‚Р°РЅРґР°СЂС‚РЅС‹С… СѓСЃС‚СЂРѕР№СЃС‚РІ РѕР±РјРµРЅР° РґР°РЅРЅС‹РјРё"""; ...
        def CloseExchangeFile(self, EngineId: hints.Incomplete) -> hints.Hresult: """Р—Р°РєСЂС‹С‚РёРµ СѓСЃС‚СЂРѕР№СЃС‚РІР° РѕР±РјРµРЅР° РґР°РЅРЅС‹РјРё"""; ...
        def FindProjectData(self, DataName: hints.Incomplete, ProjectId: hints.Incomplete, AccesForWrite: hints.Incomplete) -> hints.Incomplete: """РџРѕРёСЃРє СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІ РїСЂРѕРµРєС‚Рµ РїРѕ РµРіРѕ РёРјРµРЅРё"""; ...
        def Read(self, Handles: hints.Incomplete, EngineId: hints.Incomplete) -> hints.Hresult: """Р—Р°РїРёСЃСЊ РјР°СЃСЃРёРІР° РґР°РЅРЅС‹С… РІ СѓСЃС‚СЂРѕР№СЃС‚РІРѕ РѕР±РјРµРЅР° СЃРѕРіР»Р°СЃРЅРѕ РїРѕР»СѓС‡РµРЅРЅС‹Рј РґРµСЃРєСЂРёРїС‚РѕСЂР°Рј"""; ...
        def Write(self, Handles: hints.Incomplete, EngineId: hints.Incomplete) -> hints.Hresult: """Р—Р°РїРёСЃСЊ РјР°СЃСЃРёРІР° РґР°РЅРЅС‹С… РёР· СѓСЃС‚СЂРѕР№СЃС‚РІР° РѕР±РјРµРЅР° СЃРѕРіР»Р°СЃРЅРѕ РїРѕР»СѓС‡РµРЅРЅС‹Рј РґРµСЃРєСЂРёРїС‚РѕСЂР°Рј"""; ...
        def ClearReadList(self) -> hints.Hresult: """РћС‡РёСЃС‚РєР° РІРЅСѓС‚СЂРµРЅРЅРµРіРѕ СЃРїРёСЃРєР° РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ РЅР° С‡С‚РµРЅРёРµ"""; ...
        def ClearWriteList(self) -> hints.Hresult: """РћС‡РёСЃС‚РєР° РІРЅСѓС‚СЂРµРЅРЅРµРіРѕ СЃРїРёСЃРєР° РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ РЅР° Р·Р°РїРёСЃСЊ"""; ...
        def AddToReadList(self, DataDesc: hints.Incomplete) -> hints.Hresult: """Р”РѕР±Р°РІР»РµРЅРёРµ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІРѕ РІРЅСѓС‚СЂРµРЅРЅРёР№ СЃРїРёСЃРѕРє РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ РЅР° С‡С‚РµРЅРёРµ"""; ...
        def AddToWriteList(self, DataDesc: hints.Incomplete) -> hints.Hresult: """Р”РѕР±Р°РІР»РµРЅРёРµ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІРѕ РІРЅСѓС‚СЂРµРЅРЅРёР№ СЃРїРёСЃРѕРє РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ РЅР° Р·Р°РїРёСЃСЊ"""; ...
        def ReadList(self, EngineId: hints.Incomplete) -> hints.Hresult: """Р—Р°РїРёСЃСЊ РјР°СЃСЃРёРІР° РґР°РЅРЅС‹С… РІ СѓСЃС‚СЂРѕР№СЃС‚РІРѕ РѕР±РјРµРЅР° СЃРѕРіР»Р°СЃРЅРѕ РІРЅСѓС‚СЂРµРЅРЅРµРјСѓ СЃРїРёСЃРєСѓ РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ"""; ...
        def WriteList(self, EngineId: hints.Incomplete) -> hints.Hresult: """Р—Р°РїРёСЃСЊ РјР°СЃСЃРёРІР° РґР°РЅРЅС‹С… РёР· СѓСЃС‚СЂРѕР№СЃС‚РІР° РѕР±РјРµРЅР° СЃРѕРіР»Р°СЃРЅРѕ РІРЅСѓС‚СЂРµРЅРЅРµРјСѓ СЃРїРёСЃРєСѓ РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ"""; ...
        def OpenProject(self, PrjFileName: hints.Incomplete) -> hints.Incomplete: """РћС‚РєСЂС‹С‚СЊ РїСЂРѕРµРєС‚"""; ...
        def CloseProject(self, ProjectId: hints.Incomplete) -> hints.Hresult: """Р—Р°РєСЂС‹С‚СЊ РїСЂРѕРµРєС‚"""; ...
        def GetActiveProject(self) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) С‚РµРєСѓС‰РµРіРѕ Р°РєС‚РёРІРЅРѕРіРѕ РїСЂРѕРµРєС‚Р°"""; ...
        def ProjectStart(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РРЅРёС†РёР°Р»РёР·РёСЂРѕРІР°С‚СЊ РїСЂРѕРµРєС‚"""; ...
        def ProjectRun(self, ProjectId: hints.Incomplete) -> hints.Hresult: """Р—Р°РїСѓСЃС‚РёС‚СЊ РїСЂРѕРµРєС‚"""; ...
        def ProjectStop(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РћСЃС‚Р°РЅРѕРІРёС‚СЊ РїСЂРѕРµРєС‚"""; ...
        def ProjectPause(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РџРѕСЃС‚Р°РІРёС‚СЊ РїСЂРѕРµРєС‚ РЅР° РїР°СѓР·Сѓ"""; ...
        def ReadAsFloat(self, DataDesc: hints.Incomplete) -> hints.Incomplete: """Р§С‚РµРЅРёРµ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІРµС‰РµСЃС‚РІРµРЅРЅРѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ """; ...
        def ReadAsInteger(self, DataDesc: hints.Incomplete) -> hints.Incomplete: """Р§С‚РµРЅРёРµ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… С†РµР»РѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def WriteAsFloat(self, DataDesc: hints.Incomplete, Source: hints.Incomplete) -> hints.Hresult: """Р—Р°РїРёСЃСЊ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІРµС‰РµСЃС‚РІРµРЅРЅРѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def WriteAsInteger(self, DataDesc: hints.Incomplete, Source: hints.Incomplete) -> hints.Hresult: """Р—Р°РїРёСЃСЊ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… С†РµР»РѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def GetProjectByCOMName(self, COMName: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїСЂРѕРµРєС‚Р° РїРѕ COM-РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂСѓ"""; ...
        def FindSignalData(self, SignalName: hints.Incomplete, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕРёСЃРє СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІ СЃРёРіРЅР°Р»Р°С… РїСЂРѕРµРєС‚Р° Рё Р±Р°Р·Рµ РґР°РЅРЅС‹С… РїРѕ РµРіРѕ РёРјРµРЅРё"""; ...
        def GetProjectTime(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ С‚РµРєСѓС‰РµРµ РјРѕРґРµР»СЊРЅРѕРµ РІСЂРµРјСЏ РїСЂРѕРµРєС‚Р°"""; ...
        def WaitForTime(self, ProjectId: hints.Incomplete, TargetTime: hints.Incomplete) -> hints.Incomplete: """РћР¶РёРґР°РЅРёРµ РґРѕСЃС‚РёР¶РµРЅРёСЏ Р·Р°РґР°РЅРЅРѕРіРѕ РјРѕРґРµР»СЊРЅРѕРіРѕ РІСЂРµРјРµРЅРё, РµСЃР»Рё РїСЂРѕРµРєС‚ Р·Р°РїСѓС‰РµРЅ"""; ...
        def GetPackId(self, PackNumber: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ РїРѕ РёРЅРґРµРєСЃСѓ"""; ...
        def GetPackCount(self) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РѕР±С‰РµРµ РєРѕР»РёС‡РµСЃС‚РІРѕ Р·Р°РіСЂСѓР¶РµРЅРЅС‹С… РїР°РєРµС‚РѕРІ РїСЂРѕРµРєС‚РѕРІ"""; ...
        def GetPackIdByFileName(self, PackFileName: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїСЂРѕРµРєС‚Р° РїРѕ РёРјРµРЅРё С„Р°Р№Р»Р°"""; ...
        def FindPackSignal(self, PackId: hints.Incomplete, SignalName: hints.Incomplete) -> hints.Incomplete: """РџРѕРёСЃРє СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІ СЃРёРіРЅР°Р»Р°С… РїР°РєРµС‚Р°С… РїСЂРѕРµРєС‚Р° Рё Р±Р°Р·Рµ РґР°РЅРЅС‹С… РїРѕ РµРіРѕ РёРјРµРЅРё"""; ...
        def PackStart(self, PackId: hints.Incomplete) -> hints.Hresult: """РРЅРёС†РёР°Р»РёР·РёСЂРѕРІР°С‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ"""; ...
        def PackRun(self, PackId: hints.Incomplete) -> hints.Hresult: """Р—Р°РїСѓСЃС‚РёС‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ"""; ...
        def PackPause(self, PackId: hints.Incomplete) -> hints.Hresult: """РџРѕСЃС‚Р°РІРёС‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ РЅР° РїР°СѓР·Сѓ"""; ...
        def PackStop(self, PackId: hints.Incomplete) -> hints.Hresult: """РћСЃС‚Р°РЅРѕРІРёС‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ"""; ...
        def OpenPack(self, FileName: hints.Incomplete) -> hints.Incomplete: """РћС‚РєСЂС‹С‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ"""; ...
        def ClosePack(self, PackId: hints.Incomplete) -> hints.Hresult: """Р—Р°РєСЂС‹С‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ"""; ...
        def NewProject(self) -> hints.Incomplete: """РЎРѕР·РґР°С‚СЊ РЅРѕРІС‹Р№ РїСѓСЃС‚РѕР№ РїСЂРѕРµРєС‚"""; ...
        def WaitForAllLoading(self) -> hints.Hresult: """РћР¶РёРґР°РЅРёРµ РїРѕР»РЅРѕР№ Р·Р°РіСЂСѓР·РєРё РїСЂРѕРіСЂР°РјРјС‹"""; ...
        def GetProjectSignalList(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СЃРїРёСЃРѕРє СЃРёРіРЅР°Р»РѕРІ РїСЂРѕРµРєС‚Р°"""; ...
        def GetPackSignalList(self, PackId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СЃРїРёСЃРѕРє СЃРёРіРЅР°Р»РѕРІ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def GetListCount(self, ListId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ СЌР»РµРјРµРЅС‚РѕРІ РІ СЃРїРёСЃРєРµ"""; ...
        def GetDataInfoFromList(self, ListId: hints.Incomplete, ElementNumber: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete, hints.Incomplete]: """РџРѕР»СѓС‡РёС‚СЊ СЌР»РµРјРµРЅС‚ РґР°РЅРЅС‹С… РёР· СЃРїРёСЃРєР° РїРѕ РёРЅРґРµРєСЃСѓ"""; ...
        def FindDataInListByName(self, ListId: hints.Incomplete, Name: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РёРЅРґРµРєСЃ СЌР»РµРјРµРЅС‚Р° РІ СЃРїРёСЃРєРµ РїРѕ РёРјРµРЅРё СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С…"""; ...
        def RunTo(self, ProjectId: hints.Incomplete, TargetTime: hints.Incomplete) -> hints.Incomplete: """Р—Р°РїСѓСЃС‚РёС‚СЊ СЂР°СЃС‡РµС‚ РїСЂРѕРµРєС‚Р° РґРѕ Р·Р°РґР°РЅРЅРѕРіРѕ РІСЂРµРјРµРЅРё"""; ...
        def OpenTemplate(self, TemplateName: hints.Incomplete) -> hints.Incomplete: """РћС‚РєСЂС‹С‚СЊ С€Р°Р±Р»РѕРЅ РїСЂРѕРµРєС‚Р°"""; ...
        def GetMainPage(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РіР»Р°РІРЅРѕР№ СЃС‚СЂР°РЅРёС†С‹ РїСЂРѕРµРєС‚Р°"""; ...
        def SetLayerProp(self, ProjectId: hints.Incomplete, LayerNo: hints.Incomplete, PropName: hints.Incomplete, StrValue: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ Р·РЅР°С‡РµРЅРёРµ СЃРІРѕР№СЃС‚РІР° СЂР°СЃС‡РµС‚РЅРѕРіРѕ СЃР»РѕСЏ РїСЂРѕРµРєС‚Р°"""; ...
        def SetSysProp(self, ProjectId: hints.Incomplete, WindowLeft: hints.Incomplete, WindowTop: hints.Incomplete, WindowWidth: hints.Incomplete, WindowHeight: hints.Incomplete, fLoadRestart: hints.Incomplete, LoadRestartFile: hints.Incomplete, fChangeRestartTime: hints.Incomplete, NewRestartTime: hints.Incomplete, fRestartSave: hints.Incomplete, SaveRestartFile: hints.Incomplete, fSaveTimedRestart: hints.Incomplete, RestartStep: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РЅР°СЃС‚СЂРѕР№РєРё С„РѕСЂРјС‹ Рё СЂРµСЃС‚Р°СЂС‚Р° РїСЂРѕРµРєС‚Р°"""; ...
        def SetPageWindow(self, PageId: hints.Incomplete, Left: hints.Incomplete, Top: hints.Incomplete, Width: hints.Incomplete, Height: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЂР°Р·РјРµСЂС‹ РѕРєРЅР° РёРЅРґРёРІРёРґСѓР°Р»СЊРЅРѕ РґР»СЏ СЃС‚СЂР°РЅРёС†С‹"""; ...
        def SetPageCoords(self, PageId: hints.Incomplete, X: hints.Incomplete, Y: hints.Incomplete, Scale: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕР»РѕР¶РµРЅРёРµ РѕС‚РѕР±СЂР°Р¶РµРЅРёСЏ РґР»СЏ СЃС‚СЂР°РЅРёС†С‹"""; ...
        def ShowAllBlocks(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РџРѕРєР°Р·Р°С‚СЊ РІСЃРµ Р±Р»РѕРєРё РЅР° С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†Рµ"""; ...
        def SetCurrentPage(self, ProjectId: hints.Incomplete, PageId: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С‚РµРєСѓС‰СѓСЋ СЃС‚СЂР°РЅРёС†Сѓ РїСЂРѕРµРєС‚Р°"""; ...
        def SetPageScript(self, ProjectId: hints.Incomplete, Script: hints.Incomplete, CompileNow: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЃРєСЂРёРїС‚ РґР»СЏ С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†С‹"""; ...
        def CreateBlock(self, ProjectId: hints.Incomplete, LayerNo: hints.Incomplete, ParentBlock: hints.Incomplete, LibRecordName: hints.Incomplete) -> hints.Incomplete: """РЎРѕР·РґР°С‚СЊ РЅРѕРІС‹Р№ Р±Р»РѕРє РЅР° С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†Рµ РїСЂРѕРµРєС‚Р°"""; ...
        def SetBlockPosition(self, BlockId: hints.Incomplete, Left: hints.Incomplete, Top: hints.Incomplete, Width: hints.Incomplete, Height: hints.Incomplete, Angle: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕР»РѕР¶РµРЅРёРµ Р±Р»РѕРєР°"""; ...
        def SetGraphBlockProp(self, BlockId: hints.Incomplete, PropName: hints.Incomplete, StrValue: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ Р·РЅР°С‡РµРЅРёРµ СЃРёСЃС‚РµРјРЅРѕРіРѕ СЃРІРѕР№СЃС‚РІР° Р±Р»РѕРєР°"""; ...
        def SetBlockProp(self, BlockId: hints.Incomplete, PropName: hints.Incomplete, StrValue: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ Р·РЅР°С‡РµРЅРёРµ РЅР°СЃС‚СЂР°РёРІР°РµРјРѕРіРѕ СЃРІРѕР№СЃС‚РІР° Р±Р»РѕРєР°"""; ...
        def ExecutePropScript(self, BlockId: hints.Incomplete, DataId: hints.Incomplete) -> hints.Incomplete: """Р’С‹РїРѕР»РЅРёС‚СЊ СЃРєСЂРёРїС‚ РґР»СЏ СЃРІРѕР№СЃС‚РІР° РїСЂРё РµРіРѕ РёР·РјРµРЅРµРЅРёРё (РЅР°РїСЂРёРјРµСЂ, РёР·РјРµРЅРёС‚СЊ С‡РёСЃР»Рѕ РїРѕСЂС‚РѕРІ РІ Р·Р°РІРёСЃРёРјРѕСЃС‚Рё РѕС‚ РїР°СЂР°РјРµС‚СЂР°)"""; ...
        def GetInPort(self, BlockId: hints.Incomplete, InNo: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ РІС…РѕРґР° Р±Р»РѕРєР° РїРѕ РµРіРѕ РЅРѕРјРµСЂСѓ"""; ...
        def GetOutPort(self, BlockId: hints.Incomplete, OutNo: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ РІС‹С…РѕРґР° Р±Р»РѕРєР° РїРѕ РµРіРѕ РЅРѕРјРµСЂСѓ"""; ...
        def SetPortSide(self, PortId: hints.Incomplete, Side: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕР»РѕР¶РµРЅРёРµ РїРѕСЂС‚Р° Р±Р»РѕРєР° (СЃР»РµРІР°, СЃРїСЂР°РІР°, СЃРЅРёР·Сѓ, СЃРІРµСЂС…Сѓ)"""; ...
        def CreateWire(self, ProjectId: hints.Incomplete, LayerNo: hints.Incomplete, WireType: hints.Incomplete, ParentWire: hints.Incomplete, ParentPointNo: hints.Incomplete, StartPort: hints.Incomplete, EndPort: hints.Incomplete, PointCount: hints.Incomplete) -> hints.Incomplete: """РЎРѕР·РґР°С‚СЊ Р»РёРЅРёСЋ СЃРІСЏР·Рё"""; ...
        def SetWirePoint(self, WireId: hints.Incomplete, PointNo: hints.Incomplete, X: hints.Incomplete, Y: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕР»РѕР¶РµРЅРёРµ РѕРїРѕСЂРЅРѕР№ С‚РѕС‡РєРё Р»РёРЅРёРё СЃРІСЏР·Рё"""; ...
        def NormalizeWire(self, WireId: hints.Incomplete) -> hints.Hresult: """Р’С‹СЂРѕРІРЅСЏС‚СЊ Р»РёРЅРёСЋ СЃРІСЏР·Рё"""; ...
        def GetSubmodelPage(self, BlockId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) СЃС‚СЂР°РЅРёС†С‹ РґР»СЏ Р±Р»РѕРєР°-СЃСѓР±РјРѕРґРµР»Рё"""; ...
        def PageUp(self, PageId: hints.Incomplete) -> hints.Incomplete: """РџРѕРґРЅСЏС‚СЊСЃСЏ РЅР° СѓСЂРѕРІРµРЅСЊ РІС‹С€Рµ РѕС‚ Р·Р°РґР°РЅРЅРѕР№ СЃС‚СЂР°РЅРёС†С‹"""; ...
        def RepaintEditor(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РџРѕР»РЅРѕСЃС‚СЊСЋ РїРµСЂРµСЂРёСЃРѕРІР°С‚СЊ РѕРєРЅР° РїСЂРѕРµРєС‚Р°"""; ...
        def ClearProjectActions(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РћС‡РёСЃС‚РёС‚СЊ СЃРїРёСЃРѕРє РґРµР№СЃС‚РІРёР№ РїСЂРѕРµРєС‚Р°"""; ...
        def SetPortCount(self, BlockId: hints.Incomplete, Count: hints.Incomplete, DefaultMode: hints.Incomplete, DefaultType: hints.Incomplete, DefaultSide: hints.Incomplete) -> hints.Incomplete: """РР·РјРµРЅРёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ РїРѕСЂС‚РѕРІ Сѓ Р±Р»РѕРєР°"""; ...
        def SetCondPortCount(self, BlockId: hints.Incomplete, Count: hints.Incomplete, Mode: hints.Incomplete, AType: hints.Incomplete, DefaultSide: hints.Incomplete, AName: hints.Incomplete, APortVariant: hints.Incomplete) -> hints.Incomplete: """РР·РјРµРЅРёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ РїРѕСЂС‚РѕРІ, СѓРґРѕРІР»РµС‚РІРѕСЂСЏСЋС‰РёС… Р·Р°РґР°РЅРЅС‹Рј СѓСЃР»РѕРІРёСЏРј"""; ...
        def GetCurentPage(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†С‹"""; ...
        def InitBlock(self, BlockId: hints.Incomplete) -> hints.Hresult: """РРЅРёС†РёР°Р»РёР·РёСЂРѕРІР°С‚СЊ Р±Р»РѕРє"""; ...
        def GetBlockEngine(self, BlockId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СЃСЃС‹Р»РєСѓ СѓСЃС‚СЂРѕР№СЃС‚РІР°, Р°СЃСЃРѕС†РёРёСЂРѕРІР°РЅРЅРѕРіРѕ СЃ Р±Р»РѕРєРѕРј"""; ...
        def SetGraphicView(self, EngineId: hints.Incomplete, Color: hints.Incomplete, Left: hints.Incomplete, Top: hints.Incomplete, Width: hints.Incomplete, Height: hints.Incomplete, FormMode: hints.Incomplete, PlotCaption: hints.Incomplete, MainLabel: hints.Incomplete, XLabel: hints.Incomplete, YLabel: hints.Incomplete, Visible: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РѕР±С‰РёРµ РїР°СЂР°РјРµС‚СЂС‹ РіСЂР°С„РёРєР°"""; ...
        def SetProjectModified(self, ProjectId: hints.Incomplete, AModified: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі вЂ“ РїСЂРѕРµРєС‚ РјРѕРґРёС„РёС†РёСЂРѕРІР°РЅ"""; ...
        def BlockAfterEdit(self, BlockId: hints.Incomplete) -> hints.Hresult: """Р’С‹Р·РѕРІ СЃРµРєС†РёРё РїРѕСЃР»Рµ СЂРµРґР°РєС‚РёСЂРѕРІР°РЅРёСЏ Р±Р»РѕРєР°"""; ...
        def GetPropHandle(self, BlockId: hints.Incomplete, PropName: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СЃСЃС‹Р»РєСѓ РЅР° СЌР»РµРјРµРЅС‚ РґР°РЅРЅС‹С… РїРѕ РёРјРµРЅРё РЅР°СЃС‚СЂР°РёРІР°РµРјРѕРіРѕ СЃРІРѕР№СЃС‚РІР°"""; ...
        def GetGraphPropHandle(self, BlockId: hints.Incomplete, PropName: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СЃСЃС‹Р»РєСѓ РЅР° СЌР»РµРјРµРЅС‚ РґР°РЅРЅС‹С… РїРѕ РёРјРµРЅРё СЃРёСЃС‚РµРјРЅРѕРіРѕ СЃРІРѕР№СЃС‚РІР°"""; ...
        def SetFontData(self, PropHandle: hints.Incomplete, FontName: hints.Incomplete, Height: hints.Incomplete, Color: hints.Incomplete, Style: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РЅР°СЃС‚СЂРѕР№РєРё С€СЂРёС„С‚Р° РїРѕ СЃСЃС‹Р»РєРµ РЅР° СЌР»РµРјРµРЅС‚ РґР°РЅРЅС‹С…"""; ...
        def SetMainFormVisible(self, Value: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РІРёРґРёРјРѕСЃС‚СЊ РіР»Р°РІРЅРѕР№ С„РѕСЂРјС‹ РїСЂРёР»РѕР¶РµРЅРёСЏ"""; ...
        def SendDataToLayer(self, ProjectId: hints.Incomplete, LayerID: hints.Incomplete, Command: hints.Incomplete, InputData: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]: """РџРѕСЃР»Р°С‚СЊ РїСЂРѕРёР·РІРѕР»СЊРЅС‹Рµ РґР°РЅРЅС‹Рµ РІ СЂР°СЃС‡РµС‚РЅС‹Р№ СЃР»РѕР№ """; ...
        def SetShutdownOnLastRelease(self, Value: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі вЂ“ Р·Р°РєСЂС‹С‚СЊ РїСЂРёР»РѕР¶РµРЅРёРµ РїСЂРё РѕС‚СЃРѕРµРґРёРЅРµРЅРёРё РѕС‚ РЅРµРіРѕ РІСЃРµС… COM-РѕР±СЉРµРєС‚РѕРІ"""; ...
        def ProcessAllMessages(self) -> hints.Hresult: """РџСЂРёРЅСѓРґРёС‚РµР»СЊРЅРѕ РІС‹РїРѕР»РЅРёС‚СЊ РІСЃРµ РЅР°РєРѕРїРёРІС€РёРµСЃСЏ СЃРѕРѕР±С‰РµРЅРёСЏ"""; ...
        def SetPrjPosByPrjId(self, SrcPrjId: hints.Incomplete, DestPrjId: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕР»РѕР¶РµРЅРёРµ РѕРєРЅР° РїСЂРѕРµРєС‚Р° РІ СЃРѕРѕС‚РІРµС‚СЃС‚РІРёРё СЃ РґСЂСѓРіРёРј РїСЂРѕРµРєС‚РѕРј"""; ...
        def FormShow(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РџРѕРєР°Р·Р°С‚СЊ С„РѕСЂРјСѓ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ """; ...
        def FormBringToFront(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РџРµСЂРµРЅРµСЃС‚Рё С„РѕСЂРјСѓ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ РЅР° РїРµСЂРµРґРЅРёР№ РїР»Р°РЅ"""; ...
        def FormSendToBack(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РџРµСЂРµРЅРµСЃС‚Рё С„РѕСЂРјСѓ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ РЅР° Р·Р°РґРЅРёР№ РїР»Р°РЅ"""; ...
        def FormHide(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РЎРєСЂС‹С‚СЊ С„РѕСЂРјСѓ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def GetFormVisible(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ С„Р»Р°Рі РІРёРґРёРјРѕСЃС‚Рё С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def GetFormState(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СЃРѕСЃС‚РѕСЏРЅРёРµ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def SetFormState(self, ProjectId: hints.Incomplete, Value: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЃРѕСЃС‚РѕСЏРЅРёРµ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def GetFormHandle(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РґРµСЃРєСЂРёРїС‚РѕСЂ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def GetFormCoords(self, ProjectId: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete]: """РџРѕР»СѓС‡РёС‚СЊ РЅР°СЃС‚СЂРѕР№РєРё РѕС‚РѕР±СЂР°Р¶РµРЅРёСЏ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р°"""; ...
        def SetFormCoords(self, ProjectId: hints.Incomplete, cLeft: hints.Incomplete, cTop: hints.Incomplete, cRight: hints.Incomplete, cBottom: hints.Incomplete, Xcenter: hints.Incomplete, Ycenter: hints.Incomplete, cScale: hints.Incomplete, Flags: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РЅР°СЃС‚СЂРѕР№РєРё РѕС‚РѕР±СЂР°Р¶РµРЅРёСЏ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р°"""; ...
        def SetCmdStr(self, ProjectId: hints.Incomplete, CmdStr: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ Р·РЅР°С‡РµРЅРёРµ РѕР±С‰РµР№ РёРЅС„РѕСЂРјР°С†РёРѕРЅРЅРѕР№ СЃС‚СЂРѕРєРё РїСЂРѕРµРєС‚Р°"""; ...
        def GetCmdStr(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ Р·РЅР°С‡РµРЅРёРµ РѕР±С‰РµР№ РёРЅС„РѕСЂРјР°С†РёРѕРЅРЅРѕР№ СЃС‚СЂРѕРєРё РїСЂРѕРµРєС‚Р°"""; ...
        def SetNoCloseFlag(self, ProjectId: hints.Incomplete, Value: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі Р±Р»РѕРєРёСЂРѕРІРєРё Р·Р°РєСЂС‹С‚РёСЏ РѕРєРЅР° РїСЂРѕРµРєС‚Р°"""; ...
        def GetOpenedFileName(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РёРјСЏ (РїСѓС‚СЊ) РїСЂРѕРµРєС‚Р°"""; ...
        def SetFormCaption(self, ProjectId: hints.Incomplete, ACaption: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕРґРїРёСЃСЊ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р°"""; ...
        def ReadAsString(self, DataDescriptor: hints.Incomplete) -> hints.Incomplete: """Р§С‚РµРЅРёРµ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… СЃС‚СЂРѕРєРѕРІРѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def WriteAsString(self, DataDescriptor: hints.Incomplete, Source: hints.Incomplete) -> hints.Hresult: """Р—Р°РїРёСЃСЊ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… СЃС‚СЂРѕРєРѕРІРѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def SetPortInverse(self, PortId: hints.Incomplete, Inverse: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РІРёРґ РґР»СЏ РїРѕСЂС‚Р°"""; ...
        def SetPortItemId(self, PortId: hints.Incomplete, ItemId: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РІР°СЂРёР°РЅС‚ РґР»СЏ РїРѕСЂС‚Р°"""; ...
        def SetPortMode(self, PortId: hints.Incomplete, Mode: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЂРµР¶РёРј РґР»СЏ РїРѕСЂС‚Р°"""; ...
        def SetPortName(self, PortId: hints.Incomplete, PortName: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРјСЏ РґР»СЏ РїРѕСЂС‚Р°"""; ...
        def SetPortLineTypeId(self, PortId: hints.Incomplete, LineTypeId: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С‚РёРї Р»РёРЅРёРё СЃРІСЏР·Рё РґР»СЏ РїРѕСЂС‚Р°"""; ...
        def SetParentPrjHandle(self, ProjectId: hints.Incomplete, AHandle: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РґРµСЃРєСЂРёРїС‚РѕСЂ СЂРѕРґРёС‚РµР»СЊСЃРєРѕР№ С„РѕСЂРјС‹ РґР»СЏ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р°"""; ...
        def GetFormStyle(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СЃС‚РёР»СЊ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def SetFormStyle(self, ProjectId: hints.Incomplete, Value: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЃС‚РёР»СЊ С„РѕСЂРјС‹ РґР»СЏ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def GetFormBorderStyle(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СЃС‚РёР»СЊ РіСЂР°РЅРёС†С‹ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def SetFormBorderStyle(self, ProjectId: hints.Incomplete, Value: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЃС‚РёР»СЊ РіСЂР°РЅРёС†С‹ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def WriteAsFont(self, DataDesc: hints.Incomplete, FontName: hints.Incomplete, FontSize: hints.Incomplete, FontStyle: hints.Incomplete) -> hints.Hresult: """Р—Р°РїРёСЃСЊ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… С‚РёРїР° С€СЂРёС„С‚ РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def LoadSubmodel(self, BlockId: hints.Incomplete, FileName: hints.Incomplete) -> hints.Hresult: """Р—Р°РіСЂСѓР·РёС‚СЊ СЃСѓР±РјРѕРґРµР»СЊ РёР· С„Р°Р№Р»Р°"""; ...
        def AssignSubmodel(self, ProjectId: hints.Incomplete, BlockId: hints.Incomplete, FileName: hints.Incomplete) -> hints.Hresult: """Р—Р°РіСЂСѓР·РёС‚СЊ Рё СЃРІСЏР·Р°С‚СЊ СЃСѓР±РјРѕРґРµР»СЊ СЃ С„Р°Р№Р»РѕРј"""; ...
        def SaveProjectBinary(self, PrjId: hints.Incomplete, FileName: hints.Incomplete) -> hints.Hresult: """РЎРѕС…СЂР°РЅРёС‚СЊ РїСЂРѕРµРєС‚ РІ Р±РёРЅР°СЂРЅС‹Р№ С„Р°Р№Р»"""; ...
        def SaveProjectXML(self, PrjId: hints.Incomplete, FileName: hints.Incomplete) -> hints.Hresult: """РЎРѕС…СЂР°РЅРёС‚СЊ РїСЂРѕРµРєС‚ РІ XML С„Р°Р№Р»"""; ...
        def GetPortCount(self, BlockId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ РїРѕСЂС‚РѕРІ Р±Р»РѕРєР°"""; ...
        def GetPortInfo(self, PortId: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete]: """РџРѕР»СѓС‡РёС‚СЊ РёРЅС„РѕСЂРјР°С†РёСЋ Рѕ РїРѕСЂС‚Рµ"""; ...
        def GetBlockPort(self, BlockId: hints.Incomplete, Index: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїРѕСЂС‚Р° РїРѕ РЅРѕРјРµСЂСѓ"""; ...
        def CreatePrimitiv(self, ProjectId: hints.Incomplete, LayerNo: hints.Incomplete, ParentBlock: hints.Incomplete, PrimitivId: hints.Incomplete) -> hints.Incomplete: """РЎРѕР·РґР°С‚СЊ РіСЂР°С„РёС‡РµСЃРєРёР№ РїСЂРёРјРёС‚РёРІ РЅР° С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†Рµ РїСЂРѕРµРєС‚Р°"""; ...
        def AddObjectPoint(self, BlockId: hints.Incomplete, X: hints.Incomplete, Y: hints.Incomplete) -> hints.Hresult: """Р”РѕР±Р°РІРёС‚СЊ С‚РѕС‡РєСѓ РґР»СЏ Р±Р»РѕРєР°"""; ...
        def InsertObjectPoint(self, BlockId: hints.Incomplete, Index: hints.Incomplete, X: hints.Incomplete, Y: hints.Incomplete) -> hints.Hresult: """Р’СЃС‚Р°РІРёС‚СЊ С‚РѕС‡РєСѓ РґР»СЏ Р±Р»РѕРєР°"""; ...
        def DeleteObjectPoint(self, BlockId: hints.Incomplete, Index: hints.Incomplete, Count: hints.Incomplete) -> hints.Hresult: """РЈРґР°Р»РёС‚СЊ С‚РѕС‡РєСѓ РґР»СЏ Р±Р»РѕРєР°"""; ...
        def GetPointCount(self, BlockId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ С‚РѕС‡РµРє РґР»СЏ Р±Р»РѕРєР°"""; ...
        def SetPortInvisible(self, PortId: hints.Incomplete, Invisible: hints.Incomplete) -> hints.Incomplete: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі РІРёРґРёРјРѕСЃС‚Рё РґР»СЏ РїРѕСЂС‚Р°"""; ...
        def WriteProjectRestart(self, ProjectId: hints.Incomplete, FileName: hints.Incomplete) -> hints.Hresult: """Р—Р°РїРёСЃР°С‚СЊ СЂРµСЃС‚Р°СЂС‚ РїСЂРѕРµРєС‚Р° РІ С„Р°Р№Р»"""; ...
        def ReadProjectRestart(self, ProjectId: hints.Incomplete, FileName: hints.Incomplete) -> hints.Hresult: """РџСЂРѕС‡РёС‚Р°С‚СЊ СЂРµСЃС‚Р°СЂС‚ РїСЂРѕРµРєС‚Р° РёР· С„Р°Р№Р»Р°"""; ...
        def ResetProjectEngines(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РЎР±СЂРѕСЃ СѓСЃС‚СЂРѕР№СЃС‚РІ РјРµРЅРµРґР¶РµСЂР° РґР°РЅРЅС‹С…"""; ...
        def SetProjectReadRestartFile(self, ProjectId: hints.Incomplete, FileName: hints.Incomplete, fLoadRst: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРјСЏ СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ С‡С‚РµРЅРёСЏ РґР»СЏ РїСЂРѕРµРєС‚Р°"""; ...
        def SetProjectWriteRestartFile(self, ProjectId: hints.Incomplete, FileName: hints.Incomplete, fSaveRst: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРјСЏ СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ Р·Р°РїРёСЃРё РґР»СЏ РїСЂРѕРµРєС‚Р°"""; ...
        def WriteRestartPoint(self, ProjectId: hints.Incomplete) -> hints.Hresult: """Р—Р°РїРёСЃР°С‚СЊ С‚РѕС‡РєСѓ СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ РїСЂРѕРµРєС‚Р°"""; ...
        def ReadRestartPoint(self, ProjectId: hints.Incomplete) -> hints.Hresult: """РџСЂРѕС‡РёС‚Р°С‚СЊ С‚РѕС‡РєСѓ СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ РїСЂРѕРµРєС‚Р°"""; ...
        def GetProjectStateFlag(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ С„Р»Р°Рі СЃРѕСЃС‚РѕСЏРЅРёСЏ РїСЂРѕРµРєС‚Р°"""; ...
        def GetProcessID(self) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ РїСЂРѕС†РµСЃСЃР° РїСЂРѕРіСЂР°РјРјС‹"""; ...
        def SetSystemVariable(self, aVarName: hints.Incomplete, aValue: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ Р·РЅР°С‡РµРЅРёРµ РІРЅСѓС‚СЂРµРЅРЅРµР№ РїРµСЂРµРјРµРЅРЅРѕР№ РѕРєСЂСѓР¶РµРЅРёСЏ"""; ...
        def GetSystemVariableValue(self, aVarName: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ Р·РЅР°С‡РµРЅРёРµ РІРЅСѓС‚СЂРµРЅРЅРµР№ РїРµСЂРµРјРµРЅРЅРѕР№ РѕРєСЂСѓР¶РµРЅРёСЏ"""; ...
        def SetReadOnlyFlag(self, ProjectId: hints.Incomplete, ReadOnlyFlag: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі РѕС‚РєСЂС‹С‚РёСЏ РїСЂРѕРµРєС‚Р° С‚РѕР»СЊРєРѕ РЅР° С‡С‚РµРЅРёРµ"""; ...
        def SetDesktopAsParent(self, Value: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі РЅРµР·Р°РІРёСЃРёРјРѕСЃС‚Рё РѕРєРѕРЅ"""; ...
        def SetNoCloseAppFlag(self, Value: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі Р·Р°РїСЂРµС‚Р° Р·Р°РєСЂС‹С‚РёСЏ РїСЂРёР»РѕР¶РµРЅРёСЏ"""; ...
        def GetEditorFlags(self, ProjectId: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete]: """РџРѕР»СѓС‡РёС‚СЊ С„Р»Р°РіРё СЃРѕСЃС‚РѕСЏРЅРёСЏ РїСЂРѕРµРєС‚Р°"""; ...
        def SetCallbackHandleAndDataID(self, CallbackHWND: hints.Incomplete, CallBackDataId: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РґРµСЃРєСЂРёРїС‚РѕСЂ С„РѕСЂРјС‹ Рё РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ РґР°РЅРЅС‹С… РґР»СЏ РєРѕР»Р±РµРєР° РѕС‚РїСЂР°РІРєРё РёРЅС„РѕСЂРјР°С†РёРѕРЅРЅРѕРіРѕ СЃРѕРѕР±С‰РµРЅРёСЏ СѓРїСЂР°РІР»СЏСЋС‰РµРјСѓ РїСЂРѕС†РµСЃСЃСѓ"""; ...
        def GetPageObjectCount(self, ProjectId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ СЌР»РµРјРµРЅС‚РѕРІ РЅР° С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†Рµ РїСЂРѕРµРєС‚Р°"""; ...
        def GetPageBlockId(self, ProjectId: hints.Incomplete, BlockIndex: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) Р±Р»РѕРєР° РїРѕ РёРЅРґРµРєСЃСѓ"""; ...
        def GetBlockPropAsString(self, BlockId: hints.Incomplete, PropName: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ Р·РЅР°С‡РµРЅРёРµ СЃРІРѕР№СЃС‚РІР° Р±Р»РѕРєР° РєР°Рє СЃС‚СЂРѕРєСѓ"""; ...
        def GetBlockPluginName(self, BlockId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РёРјСЏ РєР»Р°СЃСЃР° РјРѕРґСѓР»СЏ СЂР°СЃС€РёСЂРµРЅРёСЏ (РїР»Р°РіРёРЅР°) Р±Р»РѕРєР°"""; ...
        def GetBlockCalcTemplate(self, BlockId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РєРѕРЅС„РёРіСѓСЂР°С†РёСЋ СЂР°СЃС‡РµС‚РЅРѕРіРѕ С€Р°Р±Р»РѕРЅР° Р±Р»РѕРєР°"""; ...
        def GetProjectDB(self, ProjectId: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]: """РџРѕР»СѓС‡РёС‚СЊ СЃРІРµРґРµРЅРёСЏ Рѕ Р±Р°Р·Рµ РґР°РЅРЅС‹С…, РїРѕРґРєР»СЋС‡РµРЅРЅРѕР№ Рє РїСЂРѕРµРєС‚Сѓ"""; ...
        def SetDBOverride(self, aOverrideDBPlugin: hints.Incomplete, aOverrideDBName: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРµСЂРµРѕРїСЂРµРґРµР»РµРЅРёРµ Р·Р°РіСЂСѓР·РєРё Р±Р°Р·С‹ РґР°РЅРЅС‹С…"""; ...
        def GetLayerName(self, ProjectId: hints.Incomplete, LayerNumber: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РёРјСЏ СЂР°СЃС‡РµС‚РЅРѕРіРѕ СЃР»РѕСЏ РїСЂРѕРµРєС‚Р° РїРѕ РёРЅРґРµРєСЃСѓ"""; ...
        def SendPluginCommand(self, PluginName: hints.Incomplete, CommandId: hints.Incomplete, CommandStr: hints.Incomplete, ObjId: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]: """РџРѕСЃР»Р°С‚СЊ РїСЂРѕРёР·РІРѕР»СЊРЅСѓСЋ РєРѕРјР°РЅРґСѓ Р·Р°РіСЂСѓР¶РµРЅРЅРѕРјСѓ РїР»Р°РіРёРЅСѓ"""; ...
        def ReloadProjectDB(self, ProjectId: hints.Incomplete, aDBPluginName: hints.Incomplete, aDBName: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРјРµРЅР° Р±Р°Р·С‹ РґР°РЅРЅС‹С… Рё РјРѕРґСѓР»СЏ Р±Р°Р·С‹ РґР°РЅРЅС‹С… РїСЂРѕРµРєС‚Р° Рё РїРµСЂРµР·Р°РіСЂСѓР·РёС‚СЊ"""; ...
        def SetRestartPreserveFlag(self, ProjectId: hints.Incomplete, fRestartPreserve: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі Р·Р°РїСЂРµС‚Р° СЃРѕС…СЂР°РЅРµРЅРёСЏ СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ РїСЂРѕРµРєС‚Р°"""; ...
        def GetProjectRestartNames(self, aPrjId: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete]: """РџРѕР»СѓС‡РёС‚СЊ РЅР°СЃС‚СЂРѕР№РєРё СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ РїСЂРѕРµРєС‚Р°"""; ...
        def PackStep(self, PackId: hints.Incomplete) -> hints.Hresult: """Р’С‹РїРѕР»РЅРёС‚СЊ С€Р°Рі СЂР°СЃС‡РµС‚Р° РґР»СЏ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def ProjectStep(self, ProjectId: hints.Incomplete) -> hints.Hresult: """Р’С‹РїРѕР»РЅРёС‚СЊ С€Р°Рі СЂР°СЃС‡РµС‚Р° РґР»СЏ РїСЂРѕРµРєС‚Р°"""; ...
        def PackGetProjCount(self, PackId: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ РїСЂРѕРµРєС‚РѕРІ РІ СЃРѕСЃС‚Р°РІРµ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def PackGetProjectIdByIndex(self, PackId: hints.Incomplete, aIndex: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїСЂРѕРµРєС‚Р° РІ СЃРѕСЃС‚Р°РІРµ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ РїРѕ РёРЅРґРµРєСЃСѓ"""; ...
        def RunToPack(self, PackId: hints.Incomplete, TargetTime: hints.Incomplete) -> hints.Incomplete: """Р—Р°РїСѓСЃС‚РёС‚СЊ СЂР°СЃС‡РµС‚ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ РґРѕ Р·Р°РґР°РЅРЅРѕРіРѕ РІСЂРµРјРµРЅРё"""; ...
        def WaitForTimePack(self, PackId: hints.Incomplete, TargetTime: hints.Incomplete) -> hints.Incomplete: """РћР¶РёРґР°РЅРёРµ РґРѕСЃС‚РёР¶РµРЅРёСЏ Р·Р°РґР°РЅРЅРѕРіРѕ РјРѕРґРµР»СЊРЅРѕРіРѕ РІСЂРµРјРµРЅРё, РµСЃР»Рё РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ Р·Р°РїСѓС‰РµРЅ"""; ...
        def SetRealTimeDelayPack(self, PackId: hints.Incomplete, aRTDelayFlag: hints.Incomplete, aRTDelayScale: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі СЃРёРЅС…СЂРѕРЅРёР·Р°С†РёРё СЃ СЂРµР°Р»СЊРЅС‹Рј РІСЂРµРјРµРЅРµРј Рё РєРѕСЌС„С„РёС†РёРµРЅС‚ СѓСЃРєРѕСЂРµРЅРёСЏ РґР»СЏ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def SetProjectRealTimeDelay(self, aProjectId: hints.Incomplete, aDelayFlag: hints.Incomplete, aDelayScale: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі СЃРёРЅС…СЂРѕРЅРёР·Р°С†РёРё СЃ СЂРµР°Р»СЊРЅС‹Рј РІСЂРµРјРµРЅРµРј Рё РєРѕСЌС„С„РёС†РёРµРЅС‚ СѓСЃРєРѕСЂРµРЅРёСЏ РґР»СЏ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def ReadPackRestart(self, PackId: hints.Incomplete, FileName: hints.Incomplete) -> hints.Hresult: """Р—Р°РіСЂСѓР·РёС‚СЊ СЂРµСЃС‚Р°СЂС‚ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def WritePackRestart(self, PackId: hints.Incomplete, FileName: hints.Incomplete) -> hints.Hresult: """РЎРѕС…СЂР°РЅРёС‚СЊ СЂРµСЃС‚Р°СЂС‚ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ"""; ...
        def GetArrayCount(self, DataDesc: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СЂР°Р·РјРµСЂРЅРѕСЃС‚СЊ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def GetExtArrayElement(self, DataDesc: hints.Incomplete, Index: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СЌР»РµРјРµРЅС‚ РІРµС‰РµСЃС‚РІРµРЅРЅРѕРіРѕ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def GetIntArrayElement(self, DataDesc: hints.Incomplete, Index: hints.Incomplete) -> hints.Incomplete: """РџРѕР»СѓС‡РёС‚СЊ СЌР»РµРјРµРЅС‚ С†РµР»РѕС‡РёСЃР»РµРЅРЅРѕРіРѕ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def SetExtArrayElement(self, DataDesc: hints.Incomplete, Index: hints.Incomplete, Source: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЌР»РµРјРµРЅС‚ РІРµС‰РµСЃС‚РІРµРЅРЅРѕРіРѕ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def SetIntArrayElement(self, DataDesc: hints.Incomplete, Index: hints.Incomplete, Source: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЌР»РµРјРµРЅС‚ С†РµР»РѕС‡РёСЃР»РµРЅРЅРѕРіРѕ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def SetArrayCount(self, DataDesc: hints.Incomplete, Count: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЂР°Р·РјРµСЂРЅРѕСЃС‚СЊ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ"""; ...
        def ExportDBToXML(self, ProjectId: hints.Incomplete, DBFileName: hints.Incomplete) -> hints.Incomplete: """Р­РєСЃРїРѕСЂС‚РёСЂРѕРІР°С‚СЊ Р±Р°Р·Сѓ РґР°РЅРЅС‹С… РїСЂРѕРµРєС‚Р° РІ XML"""; ...
        def SetSilentMode(self, Mode: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі - СЃРєСЂС‹С‚С‹Р№ СЂРµР¶РёРј СЂР°Р±РѕС‚С‹ РїСЂРѕРіСЂР°РјРјС‹"""; ...
        def SetJournalSavePeriod(self, Period: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРЅС‚РµСЂРІР°Р» Р·Р°РїРёСЃРё (РІ РјСЃ) Р»РѕРіР° РїСЂРѕРіСЂР°РјРјС‹ РІ pipe-РєР°РЅР°Р» Рё С„Р°Р№Р» Р¶СѓСЂРЅР°Р»Р°"""; ...
        def SetPipeName(self, PipeName: hints.Incomplete) -> hints.Hresult: """РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРјСЏ pipe-РєР°РЅР°Р»Р° РґР»СЏ РїРµСЂРµРґР°С‡Рё Р»РѕРіР° РїСЂРѕРіСЂР°РјРјС‹ (SimInTech - РєР»РёРµРЅС‚)"""; ...


MVTU_Server._com_interfaces_ = [IMVTU_Server]
MVTU_Server._outgoing_interfaces_ = [IMVTU_ServerEvents]


class TDataDescriptor(Structure):
    _recordinfo_ = ('{BDC713D0-9286-4488-AAC7-CCD925590D1C}', 1, 0, 0, '{9A591BFF-874A-4801-9C62-4B91C4C098F5}')


TDataDescriptor._pack_ = 4

TDataDescriptor._fields_ = [
    ('DataId', c_longlong),
    ('DataType', c_int),
]

assert sizeof(TDataDescriptor) == 12, sizeof(TDataDescriptor)
assert alignment(TDataDescriptor) == 4, alignment(TDataDescriptor)

IMVTU_Server._methods_ = [
    COMMETHOD(
        [dispid(201), helpstring('РџРѕР»СѓС‡РёС‚СЊ РѕР±С‰РµРµ РєРѕР»РёС‡РµСЃС‚РІРѕ Р·Р°РіСЂСѓР¶РµРЅРЅС‹С… РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'GetProjectCount',
        (['out'], POINTER(c_int), 'Count')
    ),
    COMMETHOD(
        [dispid(202), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїСЂРѕРµРєС‚Р° РїРѕ РёРЅРґРµРєСЃСѓ')],
        HRESULT,
        'GetProjectIdByNumber',
        (['in'], c_int, 'PrjNumber'),
        (['out'], POINTER(c_longlong), 'ID')
    ),
    COMMETHOD(
        [dispid(203), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїСЂРѕРµРєС‚Р° РїРѕ РёРјРµРЅРё С„Р°Р№Р»Р°')],
        HRESULT,
        'GetProjectIdByFileName',
        (['in'], BSTR, 'PrjFileName'),
        (['out'], POINTER(c_longlong), 'ID')
    ),
    COMMETHOD(
        [dispid(204), helpstring('РЎРѕР·РґР°РЅРёРµ СЃС‚Р°РЅРґР°СЂС‚РЅС‹С… СѓСЃС‚СЂРѕР№СЃС‚РІ РѕР±РјРµРЅР° РґР°РЅРЅС‹РјРё')],
        HRESULT,
        'OpenExchangeFile',
        (['in'], TExchangeMethod, 'ExchangeMethod'),
        (['in'], BSTR, 'FileName'),
        (['out'], POINTER(c_longlong), 'DataObjId')
    ),
    COMMETHOD(
        [dispid(205), helpstring('Р—Р°РєСЂС‹С‚РёРµ СѓСЃС‚СЂРѕР№СЃС‚РІР° РѕР±РјРµРЅР° РґР°РЅРЅС‹РјРё')],
        HRESULT,
        'CloseExchangeFile',
        (['in'], POINTER(c_longlong), 'EngineId')
    ),
    COMMETHOD(
        [dispid(206), helpstring('РџРѕРёСЃРє СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІ РїСЂРѕРµРєС‚Рµ РїРѕ РµРіРѕ РёРјРµРЅРё')],
        HRESULT,
        'FindProjectData',
        (['in'], BSTR, 'DataName'),
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'AccesForWrite'),
        (['out'], POINTER(TDataDescriptor), 'DataDesc')
    ),
    COMMETHOD(
        [dispid(207), helpstring('Р—Р°РїРёСЃСЊ РјР°СЃСЃРёРІР° РґР°РЅРЅС‹С… РІ СѓСЃС‚СЂРѕР№СЃС‚РІРѕ РѕР±РјРµРЅР° СЃРѕРіР»Р°СЃРЅРѕ РїРѕР»СѓС‡РµРЅРЅС‹Рј РґРµСЃРєСЂРёРїС‚РѕСЂР°Рј')],
        HRESULT,
        'Read',
        (['in'], THandleArray, 'Handles'),
        (['in'], c_longlong, 'EngineId')
    ),
    COMMETHOD(
        [dispid(208), helpstring('Р—Р°РїРёСЃСЊ РјР°СЃСЃРёРІР° РґР°РЅРЅС‹С… РёР· СѓСЃС‚СЂРѕР№СЃС‚РІР° РѕР±РјРµРЅР° СЃРѕРіР»Р°СЃРЅРѕ РїРѕР»СѓС‡РµРЅРЅС‹Рј РґРµСЃРєСЂРёРїС‚РѕСЂР°Рј')],
        HRESULT,
        'Write',
        (['in'], THandleArray, 'Handles'),
        (['in'], c_longlong, 'EngineId')
    ),
    COMMETHOD(
        [dispid(209), helpstring('РћС‡РёСЃС‚РєР° РІРЅСѓС‚СЂРµРЅРЅРµРіРѕ СЃРїРёСЃРєР° РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ РЅР° С‡С‚РµРЅРёРµ')],
        HRESULT,
        'ClearReadList',
    ),
    COMMETHOD(
        [dispid(210), helpstring('РћС‡РёСЃС‚РєР° РІРЅСѓС‚СЂРµРЅРЅРµРіРѕ СЃРїРёСЃРєР° РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ РЅР° Р·Р°РїРёСЃСЊ')],
        HRESULT,
        'ClearWriteList',
    ),
    COMMETHOD(
        [dispid(211), helpstring('Р”РѕР±Р°РІР»РµРЅРёРµ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІРѕ РІРЅСѓС‚СЂРµРЅРЅРёР№ СЃРїРёСЃРѕРє РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ РЅР° С‡С‚РµРЅРёРµ')],
        HRESULT,
        'AddToReadList',
        (['in'], TDataDescriptor, 'DataDesc')
    ),
    COMMETHOD(
        [dispid(212), helpstring('Р”РѕР±Р°РІР»РµРЅРёРµ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІРѕ РІРЅСѓС‚СЂРµРЅРЅРёР№ СЃРїРёСЃРѕРє РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ РЅР° Р·Р°РїРёСЃСЊ')],
        HRESULT,
        'AddToWriteList',
        (['in'], TDataDescriptor, 'DataDesc')
    ),
    COMMETHOD(
        [dispid(213), helpstring('Р—Р°РїРёСЃСЊ РјР°СЃСЃРёРІР° РґР°РЅРЅС‹С… РІ СѓСЃС‚СЂРѕР№СЃС‚РІРѕ РѕР±РјРµРЅР° СЃРѕРіР»Р°СЃРЅРѕ РІРЅСѓС‚СЂРµРЅРЅРµРјСѓ СЃРїРёСЃРєСѓ РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ')],
        HRESULT,
        'ReadList',
        (['in'], c_longlong, 'EngineId')
    ),
    COMMETHOD(
        [dispid(214), helpstring('Р—Р°РїРёСЃСЊ РјР°СЃСЃРёРІР° РґР°РЅРЅС‹С… РёР· СѓСЃС‚СЂРѕР№СЃС‚РІР° РѕР±РјРµРЅР° СЃРѕРіР»Р°СЃРЅРѕ РІРЅСѓС‚СЂРµРЅРЅРµРјСѓ СЃРїРёСЃРєСѓ РґРµСЃРєСЂРёРїС‚РѕСЂРѕРІ')],
        HRESULT,
        'WriteList',
        (['in'], c_longlong, 'EngineId')
    ),
    COMMETHOD(
        [dispid(215), helpstring('РћС‚РєСЂС‹С‚СЊ РїСЂРѕРµРєС‚')],
        HRESULT,
        'OpenProject',
        (['in'], BSTR, 'PrjFileName'),
        (['out'], POINTER(c_longlong), 'ProjectId')
    ),
    COMMETHOD(
        [dispid(216), helpstring('Р—Р°РєСЂС‹С‚СЊ РїСЂРѕРµРєС‚')],
        HRESULT,
        'CloseProject',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(217), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) С‚РµРєСѓС‰РµРіРѕ Р°РєС‚РёРІРЅРѕРіРѕ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'GetActiveProject',
        (['out'], POINTER(c_longlong), 'ProjectId')
    ),
    COMMETHOD(
        [dispid(218), helpstring('Р\x98РЅРёС†РёР°Р»РёР·РёСЂРѕРІР°С‚СЊ РїСЂРѕРµРєС‚')],
        HRESULT,
        'ProjectStart',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(219), helpstring('Р—Р°РїСѓСЃС‚РёС‚СЊ РїСЂРѕРµРєС‚')],
        HRESULT,
        'ProjectRun',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(220), helpstring('РћСЃС‚Р°РЅРѕРІРёС‚СЊ РїСЂРѕРµРєС‚')],
        HRESULT,
        'ProjectStop',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(221), helpstring('РџРѕСЃС‚Р°РІРёС‚СЊ РїСЂРѕРµРєС‚ РЅР° РїР°СѓР·Сѓ')],
        HRESULT,
        'ProjectPause',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(222), helpstring('Р§С‚РµРЅРёРµ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІРµС‰РµСЃС‚РІРµРЅРЅРѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ ')],
        HRESULT,
        'ReadAsFloat',
        (['in'], TDataDescriptor, 'DataDesc'),
        (['out'], POINTER(c_double), 'Result')
    ),
    COMMETHOD(
        [dispid(223), helpstring('Р§С‚РµРЅРёРµ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… С†РµР»РѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'ReadAsInteger',
        (['in'], TDataDescriptor, 'DataDesc'),
        (['out'], POINTER(c_longlong), 'Result')
    ),
    COMMETHOD(
        [dispid(224), helpstring('Р—Р°РїРёСЃСЊ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІРµС‰РµСЃС‚РІРµРЅРЅРѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'WriteAsFloat',
        (['in'], TDataDescriptor, 'DataDesc'),
        (['in'], c_double, 'Source')
    ),
    COMMETHOD(
        [dispid(225), helpstring('Р—Р°РїРёСЃСЊ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… С†РµР»РѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'WriteAsInteger',
        (['in'], TDataDescriptor, 'DataDesc'),
        (['in'], c_longlong, 'Source')
    ),
    COMMETHOD(
        [dispid(226), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїСЂРѕРµРєС‚Р° РїРѕ COM-РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂСѓ')],
        HRESULT,
        'GetProjectByCOMName',
        (['in'], BSTR, 'COMName'),
        (['out'], POINTER(c_longlong), 'ProjectId')
    ),
    COMMETHOD(
        [dispid(227), helpstring('РџРѕРёСЃРє СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІ СЃРёРіРЅР°Р»Р°С… РїСЂРѕРµРєС‚Р° Рё Р±Р°Р·Рµ РґР°РЅРЅС‹С… РїРѕ РµРіРѕ РёРјРµРЅРё')],
        HRESULT,
        'FindSignalData',
        (['in'], BSTR, 'SignalName'),
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(TDataDescriptor), 'DataDesc')
    ),
    COMMETHOD(
        [dispid(228), helpstring('РџРѕР»СѓС‡РёС‚СЊ С‚РµРєСѓС‰РµРµ РјРѕРґРµР»СЊРЅРѕРµ РІСЂРµРјСЏ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'GetProjectTime',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_double), 'PrjTime')
    ),
    COMMETHOD(
        [dispid(229), helpstring('РћР¶РёРґР°РЅРёРµ РґРѕСЃС‚РёР¶РµРЅРёСЏ Р·Р°РґР°РЅРЅРѕРіРѕ РјРѕРґРµР»СЊРЅРѕРіРѕ РІСЂРµРјРµРЅРё, РµСЃР»Рё РїСЂРѕРµРєС‚ Р·Р°РїСѓС‰РµРЅ')],
        HRESULT,
        'WaitForTime',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_double, 'TargetTime'),
        (['out'], POINTER(c_longlong), 'Result')
    ),
    COMMETHOD(
        [dispid(230), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ РїРѕ РёРЅРґРµРєСЃСѓ')],
        HRESULT,
        'GetPackId',
        (['in'], c_int, 'PackNumber'),
        (['out'], POINTER(c_longlong), 'PackId')
    ),
    COMMETHOD(
        [dispid(231), helpstring('РџРѕР»СѓС‡РёС‚СЊ РѕР±С‰РµРµ РєРѕР»РёС‡РµСЃС‚РІРѕ Р·Р°РіСЂСѓР¶РµРЅРЅС‹С… РїР°РєРµС‚РѕРІ РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'GetPackCount',
        (['out'], POINTER(c_int), 'Count')
    ),
    COMMETHOD(
        [dispid(232), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїСЂРѕРµРєС‚Р° РїРѕ РёРјРµРЅРё С„Р°Р№Р»Р°')],
        HRESULT,
        'GetPackIdByFileName',
        (['in'], BSTR, 'PackFileName'),
        (['out'], POINTER(c_longlong), 'PackId')
    ),
    COMMETHOD(
        [dispid(233), helpstring('РџРѕРёСЃРє СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… РІ СЃРёРіРЅР°Р»Р°С… РїР°РєРµС‚Р°С… РїСЂРѕРµРєС‚Р° Рё Р±Р°Р·Рµ РґР°РЅРЅС‹С… РїРѕ РµРіРѕ РёРјРµРЅРё')],
        HRESULT,
        'FindPackSignal',
        (['in'], c_longlong, 'PackId'),
        (['in'], BSTR, 'SignalName'),
        (['out'], POINTER(TDataDescriptor), 'DataDesc')
    ),
    COMMETHOD(
        [dispid(234), helpstring('Р\x98РЅРёС†РёР°Р»РёР·РёСЂРѕРІР°С‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'PackStart',
        (['in'], c_longlong, 'PackId')
    ),
    COMMETHOD(
        [dispid(235), helpstring('Р—Р°РїСѓСЃС‚РёС‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'PackRun',
        (['in'], c_longlong, 'PackId')
    ),
    COMMETHOD(
        [dispid(236), helpstring('РџРѕСЃС‚Р°РІРёС‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ РЅР° РїР°СѓР·Сѓ')],
        HRESULT,
        'PackPause',
        (['in'], c_longlong, 'PackId')
    ),
    COMMETHOD(
        [dispid(237), helpstring('РћСЃС‚Р°РЅРѕРІРёС‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'PackStop',
        (['in'], c_longlong, 'PackId')
    ),
    COMMETHOD(
        [dispid(238), helpstring('РћС‚РєСЂС‹С‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'OpenPack',
        (['in'], BSTR, 'FileName'),
        (['out'], POINTER(c_longlong), 'PackId')
    ),
    COMMETHOD(
        [dispid(239), helpstring('Р—Р°РєСЂС‹С‚СЊ РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'ClosePack',
        (['in'], c_longlong, 'PackId')
    ),
    COMMETHOD(
        [dispid(240), helpstring('РЎРѕР·РґР°С‚СЊ РЅРѕРІС‹Р№ РїСѓСЃС‚РѕР№ РїСЂРѕРµРєС‚')],
        HRESULT,
        'NewProject',
        (['out'], POINTER(c_longlong), 'ProjectId')
    ),
    COMMETHOD(
        [dispid(241), helpstring('РћР¶РёРґР°РЅРёРµ РїРѕР»РЅРѕР№ Р·Р°РіСЂСѓР·РєРё РїСЂРѕРіСЂР°РјРјС‹')],
        HRESULT,
        'WaitForAllLoading',
    ),
    COMMETHOD(
        [dispid(242), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЃРїРёСЃРѕРє СЃРёРіРЅР°Р»РѕРІ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'GetProjectSignalList',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_longlong), 'ListId')
    ),
    COMMETHOD(
        [dispid(243), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЃРїРёСЃРѕРє СЃРёРіРЅР°Р»РѕРІ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'GetPackSignalList',
        (['in'], c_longlong, 'PackId'),
        (['out'], POINTER(c_longlong), 'ListId')
    ),
    COMMETHOD(
        [dispid(244), helpstring('РџРѕР»СѓС‡РёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ СЌР»РµРјРµРЅС‚РѕРІ РІ СЃРїРёСЃРєРµ')],
        HRESULT,
        'GetListCount',
        (['in'], c_longlong, 'ListId'),
        (['out'], POINTER(c_longlong), 'Count')
    ),
    COMMETHOD(
        [dispid(245), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЌР»РµРјРµРЅС‚ РґР°РЅРЅС‹С… РёР· СЃРїРёСЃРєР° РїРѕ РёРЅРґРµРєСЃСѓ')],
        HRESULT,
        'GetDataInfoFromList',
        (['in'], c_longlong, 'ListId'),
        (['in'], c_int, 'ElementNumber'),
        (['out'], POINTER(VARIANT), 'DataName'),
        (['out'], POINTER(VARIANT), 'DataCaption'),
        (['out'], POINTER(TDataDescriptor), 'DataDesc')
    ),
    COMMETHOD(
        [dispid(246), helpstring('РџРѕР»СѓС‡РёС‚СЊ РёРЅРґРµРєСЃ СЌР»РµРјРµРЅС‚Р° РІ СЃРїРёСЃРєРµ РїРѕ РёРјРµРЅРё СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С…')],
        HRESULT,
        'FindDataInListByName',
        (['in'], c_longlong, 'ListId'),
        (['in'], BSTR, 'Name'),
        (['out'], POINTER(c_int), 'ElementNumber')
    ),
    COMMETHOD(
        [dispid(247), helpstring('Р—Р°РїСѓСЃС‚РёС‚СЊ СЂР°СЃС‡РµС‚ РїСЂРѕРµРєС‚Р° РґРѕ Р·Р°РґР°РЅРЅРѕРіРѕ РІСЂРµРјРµРЅРё')],
        HRESULT,
        'RunTo',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_double, 'TargetTime'),
        (['out'], POINTER(c_longlong), 'Result')
    ),
    COMMETHOD(
        [dispid(248), helpstring('РћС‚РєСЂС‹С‚СЊ С€Р°Р±Р»РѕРЅ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'OpenTemplate',
        (['in'], BSTR, 'TemplateName'),
        (['out'], POINTER(c_longlong), 'ProjectId')
    ),
    COMMETHOD(
        [dispid(249), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РіР»Р°РІРЅРѕР№ СЃС‚СЂР°РЅРёС†С‹ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'GetMainPage',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_longlong), 'PageId')
    ),
    COMMETHOD(
        [dispid(250), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ Р·РЅР°С‡РµРЅРёРµ СЃРІРѕР№СЃС‚РІР° СЂР°СЃС‡РµС‚РЅРѕРіРѕ СЃР»РѕСЏ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'SetLayerProp',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'LayerNo'),
        (['in'], BSTR, 'PropName'),
        (['in'], BSTR, 'StrValue'),
        (['out'], POINTER(c_longlong), 'Result')
    ),
    COMMETHOD(
        [dispid(251), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РЅР°СЃС‚СЂРѕР№РєРё С„РѕСЂРјС‹ Рё СЂРµСЃС‚Р°СЂС‚Р° РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'SetSysProp',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'WindowLeft'),
        (['in'], c_int, 'WindowTop'),
        (['in'], c_int, 'WindowWidth'),
        (['in'], c_int, 'WindowHeight'),
        (['in'], c_int, 'fLoadRestart'),
        (['in'], BSTR, 'LoadRestartFile'),
        (['in'], c_int, 'fChangeRestartTime'),
        (['in'], c_double, 'NewRestartTime'),
        (['in'], c_int, 'fRestartSave'),
        (['in'], BSTR, 'SaveRestartFile'),
        (['in'], c_int, 'fSaveTimedRestart'),
        (['in'], c_double, 'RestartStep'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(252), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЂР°Р·РјРµСЂС‹ РѕРєРЅР° РёРЅРґРёРІРёРґСѓР°Р»СЊРЅРѕ РґР»СЏ СЃС‚СЂР°РЅРёС†С‹')],
        HRESULT,
        'SetPageWindow',
        (['in'], c_longlong, 'PageId'),
        (['in'], c_int, 'Left'),
        (['in'], c_int, 'Top'),
        (['in'], c_int, 'Width'),
        (['in'], c_int, 'Height'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(253), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕР»РѕР¶РµРЅРёРµ РѕС‚РѕР±СЂР°Р¶РµРЅРёСЏ РґР»СЏ СЃС‚СЂР°РЅРёС†С‹')],
        HRESULT,
        'SetPageCoords',
        (['in'], c_longlong, 'PageId'),
        (['in'], c_double, 'X'),
        (['in'], c_double, 'Y'),
        (['in'], c_double, 'Scale'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(254), helpstring('РџРѕРєР°Р·Р°С‚СЊ РІСЃРµ Р±Р»РѕРєРё РЅР° С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†Рµ')],
        HRESULT,
        'ShowAllBlocks',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(255), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С‚РµРєСѓС‰СѓСЋ СЃС‚СЂР°РЅРёС†Сѓ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'SetCurrentPage',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_longlong, 'PageId'),
        (['out'], POINTER(c_longlong), 'Result')
    ),
    COMMETHOD(
        [dispid(256), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЃРєСЂРёРїС‚ РґР»СЏ С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†С‹')],
        HRESULT,
        'SetPageScript',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], BSTR, 'Script'),
        (['in'], c_int, 'CompileNow'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(257), helpstring('РЎРѕР·РґР°С‚СЊ РЅРѕРІС‹Р№ Р±Р»РѕРє РЅР° С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†Рµ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'CreateBlock',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'LayerNo'),
        (['in'], c_longlong, 'ParentBlock'),
        (['in'], BSTR, 'LibRecordName'),
        (['out'], POINTER(c_longlong), 'BlockId')
    ),
    COMMETHOD(
        [dispid(258), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕР»РѕР¶РµРЅРёРµ Р±Р»РѕРєР°')],
        HRESULT,
        'SetBlockPosition',
        (['in'], c_longlong, 'BlockId'),
        (['in'], c_double, 'Left'),
        (['in'], c_double, 'Top'),
        (['in'], c_double, 'Width'),
        (['in'], c_double, 'Height'),
        (['in'], c_double, 'Angle'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(259), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ Р·РЅР°С‡РµРЅРёРµ СЃРёСЃС‚РµРјРЅРѕРіРѕ СЃРІРѕР№СЃС‚РІР° Р±Р»РѕРєР°')],
        HRESULT,
        'SetGraphBlockProp',
        (['in'], c_longlong, 'BlockId'),
        (['in'], BSTR, 'PropName'),
        (['in'], BSTR, 'StrValue'),
        (['out'], POINTER(c_longlong), 'Result')
    ),
    COMMETHOD(
        [dispid(260), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ Р·РЅР°С‡РµРЅРёРµ РЅР°СЃС‚СЂР°РёРІР°РµРјРѕРіРѕ СЃРІРѕР№СЃС‚РІР° Р±Р»РѕРєР°')],
        HRESULT,
        'SetBlockProp',
        (['in'], c_longlong, 'BlockId'),
        (['in'], BSTR, 'PropName'),
        (['in'], BSTR, 'StrValue'),
        (['out'], POINTER(c_longlong), 'Result')
    ),
    COMMETHOD(
        [dispid(261), helpstring('Р’С‹РїРѕР»РЅРёС‚СЊ СЃРєСЂРёРїС‚ РґР»СЏ СЃРІРѕР№СЃС‚РІР° РїСЂРё РµРіРѕ РёР·РјРµРЅРµРЅРёРё (РЅР°РїСЂРёРјРµСЂ, РёР·РјРµРЅРёС‚СЊ С‡РёСЃР»Рѕ РїРѕСЂС‚РѕРІ РІ Р·Р°РІРёСЃРёРјРѕСЃС‚Рё РѕС‚ РїР°СЂР°РјРµС‚СЂР°)')],
        HRESULT,
        'ExecutePropScript',
        (['in'], c_longlong, 'BlockId'),
        (['in'], c_longlong, 'DataId'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(262), helpstring('РџРѕР»СѓС‡РёС‚СЊ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ РІС…РѕРґР° Р±Р»РѕРєР° РїРѕ РµРіРѕ РЅРѕРјРµСЂСѓ')],
        HRESULT,
        'GetInPort',
        (['in'], c_longlong, 'BlockId'),
        (['in'], c_int, 'InNo'),
        (['out'], POINTER(c_longlong), 'PortId')
    ),
    COMMETHOD(
        [dispid(263), helpstring('РџРѕР»СѓС‡РёС‚СЊ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ РІС‹С…РѕРґР° Р±Р»РѕРєР° РїРѕ РµРіРѕ РЅРѕРјРµСЂСѓ')],
        HRESULT,
        'GetOutPort',
        (['in'], c_longlong, 'BlockId'),
        (['in'], c_int, 'OutNo'),
        (['out'], POINTER(c_longlong), 'PortId')
    ),
    COMMETHOD(
        [dispid(264), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕР»РѕР¶РµРЅРёРµ РїРѕСЂС‚Р° Р±Р»РѕРєР° (СЃР»РµРІР°, СЃРїСЂР°РІР°, СЃРЅРёР·Сѓ, СЃРІРµСЂС…Сѓ)')],
        HRESULT,
        'SetPortSide',
        (['in'], c_longlong, 'PortId'),
        (['in'], c_int, 'Side'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(265), helpstring('РЎРѕР·РґР°С‚СЊ Р»РёРЅРёСЋ СЃРІСЏР·Рё')],
        HRESULT,
        'CreateWire',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'LayerNo'),
        (['in'], c_int, 'WireType'),
        (['in'], c_longlong, 'ParentWire'),
        (['in'], c_int, 'ParentPointNo'),
        (['in'], c_longlong, 'StartPort'),
        (['in'], c_longlong, 'EndPort'),
        (['in'], c_int, 'PointCount'),
        (['out'], POINTER(c_longlong), 'WireId')
    ),
    COMMETHOD(
        [dispid(266), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕР»РѕР¶РµРЅРёРµ РѕРїРѕСЂРЅРѕР№ С‚РѕС‡РєРё Р»РёРЅРёРё СЃРІСЏР·Рё')],
        HRESULT,
        'SetWirePoint',
        (['in'], c_longlong, 'WireId'),
        (['in'], c_int, 'PointNo'),
        (['in'], c_double, 'X'),
        (['in'], c_double, 'Y'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(267), helpstring('Р’С‹СЂРѕРІРЅСЏС‚СЊ Р»РёРЅРёСЋ СЃРІСЏР·Рё')],
        HRESULT,
        'NormalizeWire',
        (['in'], c_longlong, 'WireId')
    ),
    COMMETHOD(
        [dispid(268), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) СЃС‚СЂР°РЅРёС†С‹ РґР»СЏ Р±Р»РѕРєР°-СЃСѓР±РјРѕРґРµР»Рё')],
        HRESULT,
        'GetSubmodelPage',
        (['in'], c_longlong, 'BlockId'),
        (['out'], POINTER(c_longlong), 'PageId')
    ),
    COMMETHOD(
        [dispid(269), helpstring('РџРѕРґРЅСЏС‚СЊСЃСЏ РЅР° СѓСЂРѕРІРµРЅСЊ РІС‹С€Рµ РѕС‚ Р·Р°РґР°РЅРЅРѕР№ СЃС‚СЂР°РЅРёС†С‹')],
        HRESULT,
        'PageUp',
        (['in'], c_longlong, 'PageId'),
        (['out'], POINTER(c_longlong), 'UpPageId')
    ),
    COMMETHOD(
        [dispid(270), helpstring('РџРѕР»РЅРѕСЃС‚СЊСЋ РїРµСЂРµСЂРёСЃРѕРІР°С‚СЊ РѕРєРЅР° РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'RepaintEditor',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(271), helpstring('РћС‡РёСЃС‚РёС‚СЊ СЃРїРёСЃРѕРє РґРµР№СЃС‚РІРёР№ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'ClearProjectActions',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(272), helpstring('Р\x98Р·РјРµРЅРёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ РїРѕСЂС‚РѕРІ Сѓ Р±Р»РѕРєР°')],
        HRESULT,
        'SetPortCount',
        (['in'], c_longlong, 'BlockId'),
        (['in'], c_int, 'Count'),
        (['in'], c_int, 'DefaultMode'),
        (['in'], c_int, 'DefaultType'),
        (['in'], c_int, 'DefaultSide'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(273), helpstring('Р\x98Р·РјРµРЅРёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ РїРѕСЂС‚РѕРІ, СѓРґРѕРІР»РµС‚РІРѕСЂСЏСЋС‰РёС… Р·Р°РґР°РЅРЅС‹Рј СѓСЃР»РѕРІРёСЏРј')],
        HRESULT,
        'SetCondPortCount',
        (['in'], c_longlong, 'BlockId'),
        (['in'], c_int, 'Count'),
        (['in'], c_int, 'Mode'),
        (['in'], c_int, 'AType'),
        (['in'], c_int, 'DefaultSide'),
        (['in'], BSTR, 'AName'),
        (['in'], c_int, 'APortVariant'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(274), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†С‹')],
        HRESULT,
        'GetCurentPage',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_longlong), 'PageId')
    ),
    COMMETHOD(
        [dispid(275), helpstring('Р\x98РЅРёС†РёР°Р»РёР·РёСЂРѕРІР°С‚СЊ Р±Р»РѕРє')],
        HRESULT,
        'InitBlock',
        (['in'], c_longlong, 'BlockId')
    ),
    COMMETHOD(
        [dispid(276), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЃСЃС‹Р»РєСѓ СѓСЃС‚СЂРѕР№СЃС‚РІР°, Р°СЃСЃРѕС†РёРёСЂРѕРІР°РЅРЅРѕРіРѕ СЃ Р±Р»РѕРєРѕРј')],
        HRESULT,
        'GetBlockEngine',
        (['in'], c_longlong, 'BlockId'),
        (['out'], POINTER(c_longlong), 'EngineId')
    ),
    COMMETHOD(
        [dispid(277), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РѕР±С‰РёРµ РїР°СЂР°РјРµС‚СЂС‹ РіСЂР°С„РёРєР°')],
        HRESULT,
        'SetGraphicView',
        (['in'], c_longlong, 'EngineId'),
        (['in'], c_ulong, 'Color'),
        (['in'], c_int, 'Left'),
        (['in'], c_int, 'Top'),
        (['in'], c_int, 'Width'),
        (['in'], c_int, 'Height'),
        (['in'], c_int, 'FormMode'),
        (['in'], BSTR, 'PlotCaption'),
        (['in'], BSTR, 'MainLabel'),
        (['in'], BSTR, 'XLabel'),
        (['in'], BSTR, 'YLabel'),
        (['in'], c_int, 'Visible')
    ),
    COMMETHOD(
        [dispid(278), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі вЂ“ РїСЂРѕРµРєС‚ РјРѕРґРёС„РёС†РёСЂРѕРІР°РЅ')],
        HRESULT,
        'SetProjectModified',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'AModified')
    ),
    COMMETHOD(
        [dispid(279), helpstring('Р’С‹Р·РѕРІ СЃРµРєС†РёРё РїРѕСЃР»Рµ СЂРµРґР°РєС‚РёСЂРѕРІР°РЅРёСЏ Р±Р»РѕРєР°')],
        HRESULT,
        'BlockAfterEdit',
        (['in'], c_longlong, 'BlockId')
    ),
    COMMETHOD(
        [dispid(280), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЃСЃС‹Р»РєСѓ РЅР° СЌР»РµРјРµРЅС‚ РґР°РЅРЅС‹С… РїРѕ РёРјРµРЅРё РЅР°СЃС‚СЂР°РёРІР°РµРјРѕРіРѕ СЃРІРѕР№СЃС‚РІР°')],
        HRESULT,
        'GetPropHandle',
        (['in'], c_longlong, 'BlockId'),
        (['in'], BSTR, 'PropName'),
        (['out'], POINTER(c_longlong), 'PropHandle')
    ),
    COMMETHOD(
        [dispid(281), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЃСЃС‹Р»РєСѓ РЅР° СЌР»РµРјРµРЅС‚ РґР°РЅРЅС‹С… РїРѕ РёРјРµРЅРё СЃРёСЃС‚РµРјРЅРѕРіРѕ СЃРІРѕР№СЃС‚РІР°')],
        HRESULT,
        'GetGraphPropHandle',
        (['in'], c_longlong, 'BlockId'),
        (['in'], BSTR, 'PropName'),
        (['out'], POINTER(c_longlong), 'PropHandle')
    ),
    COMMETHOD(
        [dispid(282), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РЅР°СЃС‚СЂРѕР№РєРё С€СЂРёС„С‚Р° РїРѕ СЃСЃС‹Р»РєРµ РЅР° СЌР»РµРјРµРЅС‚ РґР°РЅРЅС‹С…')],
        HRESULT,
        'SetFontData',
        (['in'], c_longlong, 'PropHandle'),
        (['in'], BSTR, 'FontName'),
        (['in'], c_int, 'Height'),
        (['in'], c_int, 'Color'),
        (['in'], c_char, 'Style')
    ),
    COMMETHOD(
        [dispid(283), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РІРёРґРёРјРѕСЃС‚СЊ РіР»Р°РІРЅРѕР№ С„РѕСЂРјС‹ РїСЂРёР»РѕР¶РµРЅРёСЏ')],
        HRESULT,
        'SetMainFormVisible',
        (['in'], c_int, 'Value')
    ),
    COMMETHOD(
        [dispid(284), helpstring('РџРѕСЃР»Р°С‚СЊ РїСЂРѕРёР·РІРѕР»СЊРЅС‹Рµ РґР°РЅРЅС‹Рµ РІ СЂР°СЃС‡РµС‚РЅС‹Р№ СЃР»РѕР№ ')],
        HRESULT,
        'SendDataToLayer',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'LayerID'),
        (['in'], c_int, 'Command'),
        (['in'], BSTR, 'InputData'),
        (['out'], POINTER(c_longlong), 'Response'),
        (['out'], POINTER(VARIANT), 'OutData')
    ),
    COMMETHOD(
        [dispid(285), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі вЂ“ Р·Р°РєСЂС‹С‚СЊ РїСЂРёР»РѕР¶РµРЅРёРµ РїСЂРё РѕС‚СЃРѕРµРґРёРЅРµРЅРёРё РѕС‚ РЅРµРіРѕ РІСЃРµС… COM-РѕР±СЉРµРєС‚РѕРІ')],
        HRESULT,
        'SetShutdownOnLastRelease',
        (['in'], c_int, 'Value')
    ),
    COMMETHOD(
        [dispid(286), helpstring('РџСЂРёРЅСѓРґРёС‚РµР»СЊРЅРѕ РІС‹РїРѕР»РЅРёС‚СЊ РІСЃРµ РЅР°РєРѕРїРёРІС€РёРµСЃСЏ СЃРѕРѕР±С‰РµРЅРёСЏ')],
        HRESULT,
        'ProcessAllMessages',
    ),
    COMMETHOD(
        [dispid(287), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕР»РѕР¶РµРЅРёРµ РѕРєРЅР° РїСЂРѕРµРєС‚Р° РІ СЃРѕРѕС‚РІРµС‚СЃС‚РІРёРё СЃ РґСЂСѓРіРёРј РїСЂРѕРµРєС‚РѕРј')],
        HRESULT,
        'SetPrjPosByPrjId',
        (['in'], c_longlong, 'SrcPrjId'),
        (['in'], c_longlong, 'DestPrjId')
    ),
    COMMETHOD(
        [dispid(288), helpstring('РџРѕРєР°Р·Р°С‚СЊ С„РѕСЂРјСѓ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ ')],
        HRESULT,
        'FormShow',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(289), helpstring('РџРµСЂРµРЅРµСЃС‚Рё С„РѕСЂРјСѓ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ РЅР° РїРµСЂРµРґРЅРёР№ РїР»Р°РЅ')],
        HRESULT,
        'FormBringToFront',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(290), helpstring('РџРµСЂРµРЅРµСЃС‚Рё С„РѕСЂРјСѓ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ РЅР° Р·Р°РґРЅРёР№ РїР»Р°РЅ')],
        HRESULT,
        'FormSendToBack',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(291), helpstring('РЎРєСЂС‹С‚СЊ С„РѕСЂРјСѓ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'FormHide',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(292), helpstring('РџРѕР»СѓС‡РёС‚СЊ С„Р»Р°Рі РІРёРґРёРјРѕСЃС‚Рё С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'GetFormVisible',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_int), 'Value')
    ),
    COMMETHOD(
        [dispid(293), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЃРѕСЃС‚РѕСЏРЅРёРµ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'GetFormState',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_int), 'Value')
    ),
    COMMETHOD(
        [dispid(294), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЃРѕСЃС‚РѕСЏРЅРёРµ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'SetFormState',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'Value')
    ),
    COMMETHOD(
        [dispid(295), helpstring('РџРѕР»СѓС‡РёС‚СЊ РґРµСЃРєСЂРёРїС‚РѕСЂ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'GetFormHandle',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_ulonglong), 'FormHandle')
    ),
    COMMETHOD(
        [dispid(296), helpstring('РџРѕР»СѓС‡РёС‚СЊ РЅР°СЃС‚СЂРѕР№РєРё РѕС‚РѕР±СЂР°Р¶РµРЅРёСЏ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'GetFormCoords',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_int), 'cLeft'),
        (['out'], POINTER(c_int), 'cTop'),
        (['out'], POINTER(c_int), 'cRight'),
        (['out'], POINTER(c_int), 'cBottom'),
        (['out'], POINTER(c_double), 'Xcenter'),
        (['out'], POINTER(c_double), 'Ycenter'),
        (['out'], POINTER(c_double), 'cScale')
    ),
    COMMETHOD(
        [dispid(297), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РЅР°СЃС‚СЂРѕР№РєРё РѕС‚РѕР±СЂР°Р¶РµРЅРёСЏ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'SetFormCoords',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'cLeft'),
        (['in'], c_int, 'cTop'),
        (['in'], c_int, 'cRight'),
        (['in'], c_int, 'cBottom'),
        (['in'], c_double, 'Xcenter'),
        (['in'], c_double, 'Ycenter'),
        (['in'], c_double, 'cScale'),
        (['in'], c_int, 'Flags')
    ),
    COMMETHOD(
        [dispid(298), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ Р·РЅР°С‡РµРЅРёРµ РѕР±С‰РµР№ РёРЅС„РѕСЂРјР°С†РёРѕРЅРЅРѕР№ СЃС‚СЂРѕРєРё РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'SetCmdStr',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], BSTR, 'CmdStr')
    ),
    COMMETHOD(
        [dispid(299), helpstring('РџРѕР»СѓС‡РёС‚СЊ Р·РЅР°С‡РµРЅРёРµ РѕР±С‰РµР№ РёРЅС„РѕСЂРјР°С†РёРѕРЅРЅРѕР№ СЃС‚СЂРѕРєРё РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'GetCmdStr',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(VARIANT), 'CmdStr')
    ),
    COMMETHOD(
        [dispid(300), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі Р±Р»РѕРєРёСЂРѕРІРєРё Р·Р°РєСЂС‹С‚РёСЏ РѕРєРЅР° РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'SetNoCloseFlag',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'Value')
    ),
    COMMETHOD(
        [dispid(301), helpstring('РџРѕР»СѓС‡РёС‚СЊ РёРјСЏ (РїСѓС‚СЊ) РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'GetOpenedFileName',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(VARIANT), 'AFileName')
    ),
    COMMETHOD(
        [dispid(302), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРѕРґРїРёСЃСЊ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'SetFormCaption',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], BSTR, 'ACaption')
    ),
    COMMETHOD(
        [dispid(303), helpstring('Р§С‚РµРЅРёРµ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… СЃС‚СЂРѕРєРѕРІРѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'ReadAsString',
        (['in'], TDataDescriptor, 'DataDescriptor'),
        (['out'], POINTER(VARIANT), 'Result')
    ),
    COMMETHOD(
        [dispid(304), helpstring('Р—Р°РїРёСЃСЊ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… СЃС‚СЂРѕРєРѕРІРѕРіРѕ С‚РёРїР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'WriteAsString',
        (['in'], TDataDescriptor, 'DataDescriptor'),
        (['in'], BSTR, 'Source')
    ),
    COMMETHOD(
        [dispid(305), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РІРёРґ РґР»СЏ РїРѕСЂС‚Р°')],
        HRESULT,
        'SetPortInverse',
        (['in'], c_longlong, 'PortId'),
        (['in'], c_int, 'Inverse'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(306), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РІР°СЂРёР°РЅС‚ РґР»СЏ РїРѕСЂС‚Р°')],
        HRESULT,
        'SetPortItemId',
        (['in'], c_longlong, 'PortId'),
        (['in'], c_int, 'ItemId'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(307), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЂРµР¶РёРј РґР»СЏ РїРѕСЂС‚Р°')],
        HRESULT,
        'SetPortMode',
        (['in'], c_longlong, 'PortId'),
        (['in'], c_int, 'Mode'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(308), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРјСЏ РґР»СЏ РїРѕСЂС‚Р°')],
        HRESULT,
        'SetPortName',
        (['in'], c_longlong, 'PortId'),
        (['in'], BSTR, 'PortName'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(309), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С‚РёРї Р»РёРЅРёРё СЃРІСЏР·Рё РґР»СЏ РїРѕСЂС‚Р°')],
        HRESULT,
        'SetPortLineTypeId',
        (['in'], c_longlong, 'PortId'),
        (['in'], c_int, 'LineTypeId'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(310), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РґРµСЃРєСЂРёРїС‚РѕСЂ СЂРѕРґРёС‚РµР»СЊСЃРєРѕР№ С„РѕСЂРјС‹ РґР»СЏ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'SetParentPrjHandle',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_longlong, 'AHandle')
    ),
    COMMETHOD(
        [dispid(311), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЃС‚РёР»СЊ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'GetFormStyle',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_int), 'Value')
    ),
    COMMETHOD(
        [dispid(312), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЃС‚РёР»СЊ С„РѕСЂРјС‹ РґР»СЏ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'SetFormStyle',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'Value')
    ),
    COMMETHOD(
        [dispid(313), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЃС‚РёР»СЊ РіСЂР°РЅРёС†С‹ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'GetFormBorderStyle',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_int), 'Value')
    ),
    COMMETHOD(
        [dispid(314), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЃС‚РёР»СЊ РіСЂР°РЅРёС†С‹ С„РѕСЂРјС‹ РїСЂРѕРµРєС‚Р° РёР»Рё РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'SetFormBorderStyle',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'Value')
    ),
    COMMETHOD(
        [dispid(315), helpstring('Р—Р°РїРёСЃСЊ СЌР»РµРјРµРЅС‚Р° РґР°РЅРЅС‹С… С‚РёРїР° С€СЂРёС„С‚ РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'WriteAsFont',
        (['in'], TDataDescriptor, 'DataDesc'),
        (['in'], BSTR, 'FontName'),
        (['in'], c_int, 'FontSize'),
        (['in'], c_char, 'FontStyle')
    ),
    COMMETHOD(
        [dispid(316), helpstring('Р—Р°РіСЂСѓР·РёС‚СЊ СЃСѓР±РјРѕРґРµР»СЊ РёР· С„Р°Р№Р»Р°')],
        HRESULT,
        'LoadSubmodel',
        (['in'], c_longlong, 'BlockId'),
        (['in'], BSTR, 'FileName')
    ),
    COMMETHOD(
        [dispid(317), helpstring('Р—Р°РіСЂСѓР·РёС‚СЊ Рё СЃРІСЏР·Р°С‚СЊ СЃСѓР±РјРѕРґРµР»СЊ СЃ С„Р°Р№Р»РѕРј')],
        HRESULT,
        'AssignSubmodel',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_longlong, 'BlockId'),
        (['in'], BSTR, 'FileName')
    ),
    COMMETHOD(
        [dispid(318), helpstring('РЎРѕС…СЂР°РЅРёС‚СЊ РїСЂРѕРµРєС‚ РІ Р±РёРЅР°СЂРЅС‹Р№ С„Р°Р№Р»')],
        HRESULT,
        'SaveProjectBinary',
        (['in'], c_longlong, 'PrjId'),
        (['in'], BSTR, 'FileName')
    ),
    COMMETHOD(
        [dispid(319), helpstring('РЎРѕС…СЂР°РЅРёС‚СЊ РїСЂРѕРµРєС‚ РІ XML С„Р°Р№Р»')],
        HRESULT,
        'SaveProjectXML',
        (['in'], c_longlong, 'PrjId'),
        (['in'], BSTR, 'FileName')
    ),
    COMMETHOD(
        [dispid(320), helpstring('РџРѕР»СѓС‡РёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ РїРѕСЂС‚РѕРІ Р±Р»РѕРєР°')],
        HRESULT,
        'GetPortCount',
        (['in'], c_longlong, 'BlockId'),
        (['out'], POINTER(c_int), 'Count')
    ),
    COMMETHOD(
        [dispid(321), helpstring('РџРѕР»СѓС‡РёС‚СЊ РёРЅС„РѕСЂРјР°С†РёСЋ Рѕ РїРѕСЂС‚Рµ')],
        HRESULT,
        'GetPortInfo',
        (['in'], c_longlong, 'PortId'),
        (['out'], POINTER(VARIANT), 'Name'),
        (['out'], POINTER(c_int), 'Side'),
        (['out'], POINTER(c_int), 'Mode'),
        (['out'], POINTER(c_int), 'TypeId'),
        (['out'], POINTER(c_int), 'ItemId'),
        (['out'], POINTER(c_int), 'IsInverse'),
        (['out'], POINTER(c_int), 'IsCenter'),
        (['out'], POINTER(c_int), 'IsInvisible'),
        (['out'], POINTER(c_double), 'X'),
        (['out'], POINTER(c_double), 'Y'),
        (['out'], POINTER(c_double), 'XGlobal'),
        (['out'], POINTER(c_double), 'YGlobal')
    ),
    COMMETHOD(
        [dispid(322), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїРѕСЂС‚Р° РїРѕ РЅРѕРјРµСЂСѓ')],
        HRESULT,
        'GetBlockPort',
        (['in'], c_longlong, 'BlockId'),
        (['in'], c_int, 'Index'),
        (['out'], POINTER(c_longlong), 'PortId')
    ),
    COMMETHOD(
        [dispid(323), helpstring('РЎРѕР·РґР°С‚СЊ РіСЂР°С„РёС‡РµСЃРєРёР№ РїСЂРёРјРёС‚РёРІ РЅР° С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†Рµ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'CreatePrimitiv',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'LayerNo'),
        (['in'], c_longlong, 'ParentBlock'),
        (['in'], c_int, 'PrimitivId'),
        (['out'], POINTER(c_longlong), 'BlockId')
    ),
    COMMETHOD(
        [dispid(324), helpstring('Р”РѕР±Р°РІРёС‚СЊ С‚РѕС‡РєСѓ РґР»СЏ Р±Р»РѕРєР°')],
        HRESULT,
        'AddObjectPoint',
        (['in'], c_longlong, 'BlockId'),
        (['in'], c_double, 'X'),
        (['in'], c_double, 'Y')
    ),
    COMMETHOD(
        [dispid(325), helpstring('Р’СЃС‚Р°РІРёС‚СЊ С‚РѕС‡РєСѓ РґР»СЏ Р±Р»РѕРєР°')],
        HRESULT,
        'InsertObjectPoint',
        (['in'], c_longlong, 'BlockId'),
        (['in'], c_int, 'Index'),
        (['in'], c_double, 'X'),
        (['in'], c_double, 'Y')
    ),
    COMMETHOD(
        [dispid(326), helpstring('РЈРґР°Р»РёС‚СЊ С‚РѕС‡РєСѓ РґР»СЏ Р±Р»РѕРєР°')],
        HRESULT,
        'DeleteObjectPoint',
        (['in'], c_longlong, 'BlockId'),
        (['in'], c_int, 'Index'),
        (['in'], c_int, 'Count')
    ),
    COMMETHOD(
        [dispid(327), helpstring('РџРѕР»СѓС‡РёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ С‚РѕС‡РµРє РґР»СЏ Р±Р»РѕРєР°')],
        HRESULT,
        'GetPointCount',
        (['in'], c_longlong, 'BlockId'),
        (['out'], POINTER(c_int), 'Count')
    ),
    COMMETHOD(
        [dispid(328), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі РІРёРґРёРјРѕСЃС‚Рё РґР»СЏ РїРѕСЂС‚Р°')],
        HRESULT,
        'SetPortInvisible',
        (['in'], c_longlong, 'PortId'),
        (['in'], c_int, 'Invisible'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(329), helpstring('Р—Р°РїРёСЃР°С‚СЊ СЂРµСЃС‚Р°СЂС‚ РїСЂРѕРµРєС‚Р° РІ С„Р°Р№Р»')],
        HRESULT,
        'WriteProjectRestart',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], BSTR, 'FileName')
    ),
    COMMETHOD(
        [dispid(330), helpstring('РџСЂРѕС‡РёС‚Р°С‚СЊ СЂРµСЃС‚Р°СЂС‚ РїСЂРѕРµРєС‚Р° РёР· С„Р°Р№Р»Р°')],
        HRESULT,
        'ReadProjectRestart',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], BSTR, 'FileName')
    ),
    COMMETHOD(
        [dispid(331), helpstring('РЎР±СЂРѕСЃ СѓСЃС‚СЂРѕР№СЃС‚РІ РјРµРЅРµРґР¶РµСЂР° РґР°РЅРЅС‹С…')],
        HRESULT,
        'ResetProjectEngines',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(332), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРјСЏ СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ С‡С‚РµРЅРёСЏ РґР»СЏ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'SetProjectReadRestartFile',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], BSTR, 'FileName'),
        (['in'], c_int, 'fLoadRst')
    ),
    COMMETHOD(
        [dispid(333), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРјСЏ СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ Р·Р°РїРёСЃРё РґР»СЏ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'SetProjectWriteRestartFile',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], BSTR, 'FileName'),
        (['in'], c_int, 'fSaveRst')
    ),
    COMMETHOD(
        [dispid(334), helpstring('Р—Р°РїРёСЃР°С‚СЊ С‚РѕС‡РєСѓ СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'WriteRestartPoint',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(335), helpstring('РџСЂРѕС‡РёС‚Р°С‚СЊ С‚РѕС‡РєСѓ СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'ReadRestartPoint',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(336), helpstring('РџРѕР»СѓС‡РёС‚СЊ С„Р»Р°Рі СЃРѕСЃС‚РѕСЏРЅРёСЏ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'GetProjectStateFlag',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_int), 'StateFlag')
    ),
    COMMETHOD(
        [dispid(337), helpstring('РџРѕР»СѓС‡РёС‚СЊ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ РїСЂРѕС†РµСЃСЃР° РїСЂРѕРіСЂР°РјРјС‹')],
        HRESULT,
        'GetProcessID',
        (['out'], POINTER(c_ulong), 'PID')
    ),
    COMMETHOD(
        [dispid(338), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ Р·РЅР°С‡РµРЅРёРµ РІРЅСѓС‚СЂРµРЅРЅРµР№ РїРµСЂРµРјРµРЅРЅРѕР№ РѕРєСЂСѓР¶РµРЅРёСЏ')],
        HRESULT,
        'SetSystemVariable',
        (['in'], BSTR, 'aVarName'),
        (['in'], BSTR, 'aValue')
    ),
    COMMETHOD(
        [dispid(339), helpstring('РџРѕР»СѓС‡РёС‚СЊ Р·РЅР°С‡РµРЅРёРµ РІРЅСѓС‚СЂРµРЅРЅРµР№ РїРµСЂРµРјРµРЅРЅРѕР№ РѕРєСЂСѓР¶РµРЅРёСЏ')],
        HRESULT,
        'GetSystemVariableValue',
        (['in'], BSTR, 'aVarName'),
        (['out'], POINTER(VARIANT), 'aValue')
    ),
    COMMETHOD(
        [dispid(340), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі РѕС‚РєСЂС‹С‚РёСЏ РїСЂРѕРµРєС‚Р° С‚РѕР»СЊРєРѕ РЅР° С‡С‚РµРЅРёРµ')],
        HRESULT,
        'SetReadOnlyFlag',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'ReadOnlyFlag')
    ),
    COMMETHOD(
        [dispid(341), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі РЅРµР·Р°РІРёСЃРёРјРѕСЃС‚Рё РѕРєРѕРЅ')],
        HRESULT,
        'SetDesktopAsParent',
        (['in'], c_int, 'Value')
    ),
    COMMETHOD(
        [dispid(342), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі Р·Р°РїСЂРµС‚Р° Р·Р°РєСЂС‹С‚РёСЏ РїСЂРёР»РѕР¶РµРЅРёСЏ')],
        HRESULT,
        'SetNoCloseAppFlag',
        (['in'], c_int, 'Value')
    ),
    COMMETHOD(
        [dispid(343), helpstring('РџРѕР»СѓС‡РёС‚СЊ С„Р»Р°РіРё СЃРѕСЃС‚РѕСЏРЅРёСЏ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'GetEditorFlags',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_int), 'aModifiedFlag'),
        (['out'], POINTER(c_int), 'aSavedFlag'),
        (['out'], POINTER(c_int), 'aCurPageModified'),
        (['out'], POINTER(c_int), 'ReadOnly')
    ),
    COMMETHOD(
        [dispid(344), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РґРµСЃРєСЂРёРїС‚РѕСЂ С„РѕСЂРјС‹ Рё РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ РґР°РЅРЅС‹С… РґР»СЏ РєРѕР»Р±РµРєР° РѕС‚РїСЂР°РІРєРё РёРЅС„РѕСЂРјР°С†РёРѕРЅРЅРѕРіРѕ СЃРѕРѕР±С‰РµРЅРёСЏ СѓРїСЂР°РІР»СЏСЋС‰РµРјСѓ РїСЂРѕС†РµСЃСЃСѓ')],
        HRESULT,
        'SetCallbackHandleAndDataID',
        (['in'], c_ulonglong, 'CallbackHWND'),
        (['in'], c_ulonglong, 'CallBackDataId')
    ),
    COMMETHOD(
        [dispid(345), helpstring('РџРѕР»СѓС‡РёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ СЌР»РµРјРµРЅС‚РѕРІ РЅР° С‚РµРєСѓС‰РµР№ СЃС‚СЂР°РЅРёС†Рµ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'GetPageObjectCount',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(c_int), 'ObjCount')
    ),
    COMMETHOD(
        [dispid(346), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) Р±Р»РѕРєР° РїРѕ РёРЅРґРµРєСЃСѓ')],
        HRESULT,
        'GetPageBlockId',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'BlockIndex'),
        (['out'], POINTER(c_longlong), 'BlockId')
    ),
    COMMETHOD(
        [dispid(347), helpstring('РџРѕР»СѓС‡РёС‚СЊ Р·РЅР°С‡РµРЅРёРµ СЃРІРѕР№СЃС‚РІР° Р±Р»РѕРєР° РєР°Рє СЃС‚СЂРѕРєСѓ')],
        HRESULT,
        'GetBlockPropAsString',
        (['in'], c_longlong, 'BlockId'),
        (['in'], BSTR, 'PropName'),
        (['out'], POINTER(VARIANT), 'ValueAsString')
    ),
    COMMETHOD(
        [dispid(348), helpstring('РџРѕР»СѓС‡РёС‚СЊ РёРјСЏ РєР»Р°СЃСЃР° РјРѕРґСѓР»СЏ СЂР°СЃС€РёСЂРµРЅРёСЏ (РїР»Р°РіРёРЅР°) Р±Р»РѕРєР°')],
        HRESULT,
        'GetBlockPluginName',
        (['in'], c_longlong, 'BlockId'),
        (['out'], POINTER(VARIANT), 'PluginClassName')
    ),
    COMMETHOD(
        [dispid(349), helpstring('РџРѕР»СѓС‡РёС‚СЊ РєРѕРЅС„РёРіСѓСЂР°С†РёСЋ СЂР°СЃС‡РµС‚РЅРѕРіРѕ С€Р°Р±Р»РѕРЅР° Р±Р»РѕРєР°')],
        HRESULT,
        'GetBlockCalcTemplate',
        (['in'], c_longlong, 'BlockId'),
        (['out'], POINTER(VARIANT), 'CalcTemplateStr')
    ),
    COMMETHOD(
        [dispid(350), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЃРІРµРґРµРЅРёСЏ Рѕ Р±Р°Р·Рµ РґР°РЅРЅС‹С…, РїРѕРґРєР»СЋС‡РµРЅРЅРѕР№ Рє РїСЂРѕРµРєС‚Сѓ')],
        HRESULT,
        'GetProjectDB',
        (['in'], c_longlong, 'ProjectId'),
        (['out'], POINTER(VARIANT), 'DBPlugin'),
        (['out'], POINTER(VARIANT), 'DBName')
    ),
    COMMETHOD(
        [dispid(351), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РїРµСЂРµРѕРїСЂРµРґРµР»РµРЅРёРµ Р·Р°РіСЂСѓР·РєРё Р±Р°Р·С‹ РґР°РЅРЅС‹С…')],
        HRESULT,
        'SetDBOverride',
        (['in'], BSTR, 'aOverrideDBPlugin'),
        (['in'], BSTR, 'aOverrideDBName')
    ),
    COMMETHOD(
        [dispid(352), helpstring('РџРѕР»СѓС‡РёС‚СЊ РёРјСЏ СЂР°СЃС‡РµС‚РЅРѕРіРѕ СЃР»РѕСЏ РїСЂРѕРµРєС‚Р° РїРѕ РёРЅРґРµРєСЃСѓ')],
        HRESULT,
        'GetLayerName',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'LayerNumber'),
        (['out'], POINTER(VARIANT), 'LayerName')
    ),
    COMMETHOD(
        [dispid(353), helpstring('РџРѕСЃР»Р°С‚СЊ РїСЂРѕРёР·РІРѕР»СЊРЅСѓСЋ РєРѕРјР°РЅРґСѓ Р·Р°РіСЂСѓР¶РµРЅРЅРѕРјСѓ РїР»Р°РіРёРЅСѓ')],
        HRESULT,
        'SendPluginCommand',
        (['in'], BSTR, 'PluginName'),
        (['in'], c_int, 'CommandId'),
        (['in'], BSTR, 'CommandStr'),
        (['in'], c_longlong, 'ObjId'),
        (['out'], POINTER(VARIANT), 'ResultStr'),
        (['out'], POINTER(c_longlong), 'ResultPtr')
    ),
    COMMETHOD(
        [dispid(354), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРјРµРЅР° Р±Р°Р·С‹ РґР°РЅРЅС‹С… Рё РјРѕРґСѓР»СЏ Р±Р°Р·С‹ РґР°РЅРЅС‹С… РїСЂРѕРµРєС‚Р° Рё РїРµСЂРµР·Р°РіСЂСѓР·РёС‚СЊ')],
        HRESULT,
        'ReloadProjectDB',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], BSTR, 'aDBPluginName'),
        (['in'], BSTR, 'aDBName')
    ),
    COMMETHOD(
        [dispid(355), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі Р·Р°РїСЂРµС‚Р° СЃРѕС…СЂР°РЅРµРЅРёСЏ СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'SetRestartPreserveFlag',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], c_int, 'fRestartPreserve')
    ),
    COMMETHOD(
        [dispid(356), helpstring('РџРѕР»СѓС‡РёС‚СЊ РЅР°СЃС‚СЂРѕР№РєРё СЂРµСЃС‚Р°СЂС‚Р° РґР»СЏ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'GetProjectRestartNames',
        (['in'], c_longlong, 'aPrjId'),
        (['out'], POINTER(VARIANT), 'aReadRestartFile'),
        (['out'], POINTER(VARIANT), 'aWriteRestartFile'),
        (['out'], POINTER(c_int), 'aReadRestartFlag'),
        (['out'], POINTER(c_int), 'aWriteRestartFlag'),
        (['out'], POINTER(c_double), 'aNewRestartTime'),
        (['out'], POINTER(c_int), 'aSetNewTimeFlag')
    ),
    COMMETHOD(
        [dispid(357), helpstring('Р’С‹РїРѕР»РЅРёС‚СЊ С€Р°Рі СЂР°СЃС‡РµС‚Р° РґР»СЏ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'PackStep',
        (['in'], c_longlong, 'PackId')
    ),
    COMMETHOD(
        [dispid(358), helpstring('Р’С‹РїРѕР»РЅРёС‚СЊ С€Р°Рі СЂР°СЃС‡РµС‚Р° РґР»СЏ РїСЂРѕРµРєС‚Р°')],
        HRESULT,
        'ProjectStep',
        (['in'], c_longlong, 'ProjectId')
    ),
    COMMETHOD(
        [dispid(359), helpstring('РџРѕР»СѓС‡РёС‚СЊ РєРѕР»РёС‡РµСЃС‚РІРѕ РїСЂРѕРµРєС‚РѕРІ РІ СЃРѕСЃС‚Р°РІРµ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'PackGetProjCount',
        (['in'], c_longlong, 'PackId'),
        (['out'], POINTER(c_int), 'ProjCount')
    ),
    COMMETHOD(
        [dispid(360), helpstring('РџРѕР»СѓС‡РёС‚СЊ СѓРЅРёРєР°Р»СЊРЅС‹Р№ РёРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ (СЃСЃС‹Р»РєСѓ) РїСЂРѕРµРєС‚Р° РІ СЃРѕСЃС‚Р°РІРµ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ РїРѕ РёРЅРґРµРєСЃСѓ')],
        HRESULT,
        'PackGetProjectIdByIndex',
        (['in'], c_longlong, 'PackId'),
        (['in'], c_int, 'aIndex'),
        (['out'], POINTER(c_longlong), 'ProjectId')
    ),
    COMMETHOD(
        [dispid(361), helpstring('Р—Р°РїСѓСЃС‚РёС‚СЊ СЂР°СЃС‡РµС‚ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ РґРѕ Р·Р°РґР°РЅРЅРѕРіРѕ РІСЂРµРјРµРЅРё')],
        HRESULT,
        'RunToPack',
        (['in'], c_longlong, 'PackId'),
        (['in'], c_double, 'TargetTime'),
        (['out'], POINTER(c_longlong), 'aResult')
    ),
    COMMETHOD(
        [dispid(362), helpstring('РћР¶РёРґР°РЅРёРµ РґРѕСЃС‚РёР¶РµРЅРёСЏ Р·Р°РґР°РЅРЅРѕРіРѕ РјРѕРґРµР»СЊРЅРѕРіРѕ РІСЂРµРјРµРЅРё, РµСЃР»Рё РїР°РєРµС‚ РїСЂРѕРµРєС‚РѕРІ Р·Р°РїСѓС‰РµРЅ')],
        HRESULT,
        'WaitForTimePack',
        (['in'], c_longlong, 'PackId'),
        (['in'], c_double, 'TargetTime'),
        (['out'], POINTER(c_longlong), 'aResult')
    ),
    COMMETHOD(
        [dispid(363), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі СЃРёРЅС…СЂРѕРЅРёР·Р°С†РёРё СЃ СЂРµР°Р»СЊРЅС‹Рј РІСЂРµРјРµРЅРµРј Рё РєРѕСЌС„С„РёС†РёРµРЅС‚ СѓСЃРєРѕСЂРµРЅРёСЏ РґР»СЏ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'SetRealTimeDelayPack',
        (['in'], c_longlong, 'PackId'),
        (['in'], c_int, 'aRTDelayFlag'),
        (['in'], c_double, 'aRTDelayScale')
    ),
    COMMETHOD(
        [dispid(364), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі СЃРёРЅС…СЂРѕРЅРёР·Р°С†РёРё СЃ СЂРµР°Р»СЊРЅС‹Рј РІСЂРµРјРµРЅРµРј Рё РєРѕСЌС„С„РёС†РёРµРЅС‚ СѓСЃРєРѕСЂРµРЅРёСЏ РґР»СЏ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'SetProjectRealTimeDelay',
        (['in'], c_longlong, 'aProjectId'),
        (['in'], c_int, 'aDelayFlag'),
        (['in'], c_double, 'aDelayScale')
    ),
    COMMETHOD(
        [dispid(365), helpstring('Р—Р°РіСЂСѓР·РёС‚СЊ СЂРµСЃС‚Р°СЂС‚ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'ReadPackRestart',
        (['in'], c_longlong, 'PackId'),
        (['in'], BSTR, 'FileName')
    ),
    COMMETHOD(
        [dispid(366), helpstring('РЎРѕС…СЂР°РЅРёС‚СЊ СЂРµСЃС‚Р°СЂС‚ РїР°РєРµС‚Р° РїСЂРѕРµРєС‚РѕРІ')],
        HRESULT,
        'WritePackRestart',
        (['in'], c_longlong, 'PackId'),
        (['in'], BSTR, 'FileName')
    ),
    COMMETHOD(
        [dispid(367), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЂР°Р·РјРµСЂРЅРѕСЃС‚СЊ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'GetArrayCount',
        (['in'], TDataDescriptor, 'DataDesc'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(368), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЌР»РµРјРµРЅС‚ РІРµС‰РµСЃС‚РІРµРЅРЅРѕРіРѕ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'GetExtArrayElement',
        (['in'], TDataDescriptor, 'DataDesc'),
        (['in'], c_int, 'Index'),
        (['out'], POINTER(c_double), 'Result')
    ),
    COMMETHOD(
        [dispid(369), helpstring('РџРѕР»СѓС‡РёС‚СЊ СЌР»РµРјРµРЅС‚ С†РµР»РѕС‡РёСЃР»РµРЅРЅРѕРіРѕ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'GetIntArrayElement',
        (['in'], TDataDescriptor, 'DataDesc'),
        (['in'], c_int, 'Index'),
        (['out'], POINTER(c_longlong), 'Result')
    ),
    COMMETHOD(
        [dispid(370), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЌР»РµРјРµРЅС‚ РІРµС‰РµСЃС‚РІРµРЅРЅРѕРіРѕ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'SetExtArrayElement',
        (['in'], TDataDescriptor, 'DataDesc'),
        (['in'], c_int, 'Index'),
        (['in'], c_double, 'Source')
    ),
    COMMETHOD(
        [dispid(371), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЌР»РµРјРµРЅС‚ С†РµР»РѕС‡РёСЃР»РµРЅРЅРѕРіРѕ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'SetIntArrayElement',
        (['in'], TDataDescriptor, 'DataDesc'),
        (['in'], c_int, 'Index'),
        (['in'], c_longlong, 'Source')
    ),
    COMMETHOD(
        [dispid(372), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ СЂР°Р·РјРµСЂРЅРѕСЃС‚СЊ РјР°СЃСЃРёРІР° РїРѕ РґРµСЃРєСЂРёРїС‚РѕСЂСѓ')],
        HRESULT,
        'SetArrayCount',
        (['in'], TDataDescriptor, 'DataDesc'),
        (['in'], c_int, 'Count')
    ),
    COMMETHOD(
        [dispid(373), helpstring('Р\xadРєСЃРїРѕСЂС‚РёСЂРѕРІР°С‚СЊ Р±Р°Р·Сѓ РґР°РЅРЅС‹С… РїСЂРѕРµРєС‚Р° РІ XML')],
        HRESULT,
        'ExportDBToXML',
        (['in'], c_longlong, 'ProjectId'),
        (['in'], BSTR, 'DBFileName'),
        (['out'], POINTER(c_int), 'Result')
    ),
    COMMETHOD(
        [dispid(374), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ С„Р»Р°Рі - СЃРєСЂС‹С‚С‹Р№ СЂРµР¶РёРј СЂР°Р±РѕС‚С‹ РїСЂРѕРіСЂР°РјРјС‹')],
        HRESULT,
        'SetSilentMode',
        (['in'], c_int, 'Mode')
    ),
    COMMETHOD(
        [dispid(375), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРЅС‚РµСЂРІР°Р» Р·Р°РїРёСЃРё (РІ РјСЃ) Р»РѕРіР° РїСЂРѕРіСЂР°РјРјС‹ РІ pipe-РєР°РЅР°Р» Рё С„Р°Р№Р» Р¶СѓСЂРЅР°Р»Р°')],
        HRESULT,
        'SetJournalSavePeriod',
        (['in'], c_int, 'Period')
    ),
    COMMETHOD(
        [dispid(376), helpstring('РЈСЃС‚Р°РЅРѕРІРёС‚СЊ РёРјСЏ pipe-РєР°РЅР°Р»Р° РґР»СЏ РїРµСЂРµРґР°С‡Рё Р»РѕРіР° РїСЂРѕРіСЂР°РјРјС‹ (SimInTech - РєР»РёРµРЅС‚)')],
        HRESULT,
        'SetPipeName',
        (['in'], BSTR, 'PipeName')
    ),
]


class Library(object):
    """MVTU Library"""
    name = 'mmain'
    _reg_typelib_ = ('{BDC713D0-9286-4488-AAC7-CCD925590D1C}', 1, 0)

__all__ = [
    'IMVTU_Server', 'exmFile', 'exmMemMapFile', 'IMVTU_ServerEvents',
    'TDataDescriptor', 'Library', 'THandleArray', 'TExchangeMethod',
    'MVTU_Server', 'typelib_path'
]

_check_version('1.5.0', 1782246484.000000)

