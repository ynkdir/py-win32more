from __future__ import annotations
from win32more._prelude import *
import win32more.Windows.AI.IsolationSession.Preview
import win32more.Windows.Foundation
import win32more.Windows.Foundation.Collections
import win32more.Windows.UI
class IIsoSessionError(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionError'
    _iid_ = Guid('{39e104da-6f4b-5fe8-a63f-f28fd8c3d606}')
    @winrt_commethod(6)
    def get_Code(self) -> win32more.Windows.Foundation.HResult: ...
    @winrt_commethod(7)
    def get_IsError(self) -> Boolean: ...
    @winrt_commethod(8)
    def get_Message(self) -> hstr: ...
    @winrt_commethod(9)
    def get_Remediation(self) -> hstr: ...
    Code = property(get_Code, None)
    IsError = property(get_IsError, None)
    Message = property(get_Message, None)
    Remediation = property(get_Remediation, None)
class IIsoSessionErrorPreview2(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionErrorPreview2'
    _iid_ = Guid('{d01fc5cc-fdfc-513a-9045-235932a03212}')
    @winrt_commethod(6)
    def get_Diagnostics(self) -> hstr: ...
    @winrt_commethod(7)
    def get_FailingStage(self) -> hstr: ...
    @winrt_commethod(8)
    def get_UnderlyingError(self) -> win32more.Windows.Foundation.HResult: ...
    Diagnostics = property(get_Diagnostics, None)
    FailingStage = property(get_FailingStage, None)
    UnderlyingError = property(get_UnderlyingError, None)
class IIsoSessionErrorPreview3(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionErrorPreview3'
    _iid_ = Guid('{a81bc040-b534-5786-986e-9530bd12e588}')
    @winrt_commethod(6)
    def Format(self) -> hstr: ...
class IIsoSessionOps(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionOps'
    _iid_ = Guid('{abe3e450-1dd6-5c8f-88d1-f5522b785b96}')
    @winrt_commethod(6)
    def get_BehaviorVersion(self) -> Int32: ...
    @winrt_commethod(7)
    def AddUserAsync(self, optEnterpriseAccountName: hstr, optWamToken: hstr) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionUserResult]: ...
    @winrt_commethod(8)
    def GetFeatureLevel(self, feature: win32more.Windows.AI.IsolationSession.Preview.IsoSessionFeature) -> Int32: ...
    @winrt_commethod(9)
    def RemoveUserAsync(self, agentUserName: hstr) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionResult]: ...
    @winrt_commethod(10)
    def RunProcessWithOptionsAsync(self, agentUserName: hstr, processPath: hstr, arguments: hstr, options: win32more.Windows.AI.IsolationSession.Preview.IsoSessionProcessOptions) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionProcessResult]: ...
    @winrt_commethod(11)
    def StartSessionAsync(self, agentUserName: hstr, optWamToken: hstr) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionResult]: ...
    @winrt_commethod(12)
    def StopSessionAsync(self, agentUserName: hstr) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionResult]: ...
    BehaviorVersion = property(get_BehaviorVersion, None)
class IIsoSessionOpsPreview2(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionOpsPreview2'
    _iid_ = Guid('{2e26214d-02c1-5dc5-9ce7-f9a41cddd5b1}')
    @winrt_commethod(6)
    def AddUserAsync2(self, optAppId: hstr, optEnterpriseAccountName: hstr, optWamToken: hstr) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionUserResult]: ...
class IIsoSessionOpsPreview3(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionOpsPreview3'
    _iid_ = Guid('{142b6655-e129-570d-902f-c20483662239}')
    @winrt_commethod(6)
    def get_IsLocalAgentUserSupported(self) -> Boolean: ...
    @winrt_commethod(7)
    def get_IsEnterpriseAgentUserSupported(self) -> Boolean: ...
    @winrt_commethod(8)
    def get_IsAppScopedRegistrationSupported(self) -> Boolean: ...
    IsAppScopedRegistrationSupported = property(get_IsAppScopedRegistrationSupported, None)
    IsEnterpriseAgentUserSupported = property(get_IsEnterpriseAgentUserSupported, None)
    IsLocalAgentUserSupported = property(get_IsLocalAgentUserSupported, None)
class IIsoSessionOpsPreview4(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionOpsPreview4'
    _iid_ = Guid('{4d27018c-d1b8-5cdb-9e41-97635fbb59fd}')
    @winrt_commethod(6)
    def get_IsDeducedEnterpriseAgentUserSupported(self) -> Boolean: ...
    @winrt_commethod(7)
    def AddUserAsync3(self, optAppId: hstr, parentWindowId: win32more.Windows.UI.WindowId) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionUserResult]: ...
    @winrt_commethod(8)
    def StartSessionAsync2(self, agentUserName: hstr, parentWindowId: win32more.Windows.UI.WindowId) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionResult]: ...
    IsDeducedEnterpriseAgentUserSupported = property(get_IsDeducedEnterpriseAgentUserSupported, None)
class IIsoSessionProcess(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionProcess'
    _iid_ = Guid('{1cccc074-ce04-527c-8b2f-d367930af570}')
    @winrt_commethod(6)
    def get_ErrorHandle(self) -> UInt64: ...
    @winrt_commethod(7)
    def get_ExitCode(self) -> Int32: ...
    @winrt_commethod(8)
    def get_InputHandle(self) -> UInt64: ...
    @winrt_commethod(9)
    def get_OutputHandle(self) -> UInt64: ...
    @winrt_commethod(10)
    def CloseStandardInput(self) -> Void: ...
    @winrt_commethod(11)
    def ResizeConsole(self, columns: UInt16, rows: UInt16) -> Void: ...
    @winrt_commethod(12)
    def SendCtrlClose(self) -> Void: ...
    @winrt_commethod(13)
    def Terminate(self) -> Void: ...
    @winrt_commethod(14)
    def WaitForExit(self, timeoutMs: UInt32) -> Int32: ...
    ErrorHandle = property(get_ErrorHandle, None)
    ExitCode = property(get_ExitCode, None)
    InputHandle = property(get_InputHandle, None)
    OutputHandle = property(get_OutputHandle, None)
class IIsoSessionProcessOptions(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions'
    _iid_ = Guid('{20e0f2f6-3b48-5f60-b97c-e856754ded74}')
    @winrt_commethod(6)
    def get_Environment(self) -> win32more.Windows.Foundation.Collections.IMap[hstr, hstr]: ...
    @winrt_commethod(7)
    def get_InteractiveConsole(self) -> Boolean: ...
    @winrt_commethod(8)
    def put_InteractiveConsole(self, value: Boolean) -> Void: ...
    @winrt_commethod(9)
    def get_RedirectStandardError(self) -> Boolean: ...
    @winrt_commethod(10)
    def put_RedirectStandardError(self, value: Boolean) -> Void: ...
    @winrt_commethod(11)
    def get_RedirectStandardInput(self) -> Boolean: ...
    @winrt_commethod(12)
    def put_RedirectStandardInput(self, value: Boolean) -> Void: ...
    @winrt_commethod(13)
    def get_RedirectStandardOutput(self) -> Boolean: ...
    @winrt_commethod(14)
    def put_RedirectStandardOutput(self, value: Boolean) -> Void: ...
    @winrt_commethod(15)
    def get_TimeoutMilliseconds(self) -> UInt32: ...
    @winrt_commethod(16)
    def put_TimeoutMilliseconds(self, value: UInt32) -> Void: ...
    @winrt_commethod(17)
    def get_WorkingDirectory(self) -> hstr: ...
    @winrt_commethod(18)
    def put_WorkingDirectory(self, value: hstr) -> Void: ...
    Environment = property(get_Environment, None)
    InteractiveConsole = property(get_InteractiveConsole, put_InteractiveConsole)
    RedirectStandardError = property(get_RedirectStandardError, put_RedirectStandardError)
    RedirectStandardInput = property(get_RedirectStandardInput, put_RedirectStandardInput)
    RedirectStandardOutput = property(get_RedirectStandardOutput, put_RedirectStandardOutput)
    TimeoutMilliseconds = property(get_TimeoutMilliseconds, put_TimeoutMilliseconds)
    WorkingDirectory = property(get_WorkingDirectory, put_WorkingDirectory)
class IIsoSessionProcessPreview2(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionProcessPreview2'
    _iid_ = Guid('{eb6a3efa-736d-5301-a241-6d36eda0905a}')
    @winrt_commethod(6)
    def get_IsRunning(self) -> Boolean: ...
    @winrt_commethod(7)
    def add_Exited(self, handler: win32more.Windows.Foundation.TypedEventHandler[win32more.Windows.AI.IsolationSession.Preview.IsoSessionProcess, IInspectable]) -> win32more.Windows.Foundation.EventRegistrationToken: ...
    @winrt_commethod(8)
    def remove_Exited(self, token: win32more.Windows.Foundation.EventRegistrationToken) -> Void: ...
    IsRunning = property(get_IsRunning, None)
    Exited = event(add_Exited, remove_Exited)
class IIsoSessionProcessResult(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionProcessResult'
    _iid_ = Guid('{30c5f8a5-efb8-5872-b8f9-be625090b9ba}')
    @winrt_commethod(6)
    def get_Error(self) -> win32more.Windows.AI.IsolationSession.Preview.IsoSessionError: ...
    @winrt_commethod(7)
    def get_Process(self) -> win32more.Windows.AI.IsolationSession.Preview.IsoSessionProcess: ...
    Error = property(get_Error, None)
    Process = property(get_Process, None)
class IIsoSessionResult(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionResult'
    _iid_ = Guid('{c0f5de66-c487-571c-87a0-13a0854a7db0}')
    @winrt_commethod(6)
    def get_Error(self) -> win32more.Windows.AI.IsolationSession.Preview.IsoSessionError: ...
    Error = property(get_Error, None)
class IIsoSessionUserResult(ComPtr):
    extends: IInspectable
    _classid_ = 'Windows.AI.IsolationSession.Preview.IIsoSessionUserResult'
    _iid_ = Guid('{8733fb07-cce2-5483-95a7-0a68cbd7641a}')
    @winrt_commethod(6)
    def get_AgentUserName(self) -> hstr: ...
    @winrt_commethod(7)
    def get_AgentUserSid(self) -> hstr: ...
    @winrt_commethod(8)
    def get_EphemeralWorkspacePath(self) -> hstr: ...
    @winrt_commethod(9)
    def get_Error(self) -> win32more.Windows.AI.IsolationSession.Preview.IsoSessionError: ...
    AgentUserName = property(get_AgentUserName, None)
    AgentUserSid = property(get_AgentUserSid, None)
    EphemeralWorkspacePath = property(get_EphemeralWorkspacePath, None)
    Error = property(get_Error, None)
class IsoSessionError(ComPtr):
    extends: IInspectable
    default_interface: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionError
    _classid_ = 'Windows.AI.IsolationSession.Preview.IsoSessionError'
    def __init__(self, *args, **kwargs):
        if kwargs:
            super().__init__(**kwargs)
        elif len(args) == 0:
            super().__init__(move=win32more.Windows.AI.IsolationSession.Preview.IsoSessionError.CreateInstance(*args))
        else:
            raise ValueError('no matched constructor')
    @winrt_activatemethod
    def CreateInstance(cls) -> win32more.Windows.AI.IsolationSession.Preview.IsoSessionError: ...
    @winrt_mixinmethod
    def get_Code(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionError) -> win32more.Windows.Foundation.HResult: ...
    @winrt_mixinmethod
    def get_IsError(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionError) -> Boolean: ...
    @winrt_mixinmethod
    def get_Message(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionError) -> hstr: ...
    @winrt_mixinmethod
    def get_Remediation(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionError) -> hstr: ...
    @winrt_mixinmethod
    def get_Diagnostics(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionErrorPreview2) -> hstr: ...
    @winrt_mixinmethod
    def get_FailingStage(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionErrorPreview2) -> hstr: ...
    @winrt_mixinmethod
    def get_UnderlyingError(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionErrorPreview2) -> win32more.Windows.Foundation.HResult: ...
    @winrt_mixinmethod
    def Format(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionErrorPreview3) -> hstr: ...
    Code = property(get_Code, None)
    Diagnostics = property(get_Diagnostics, None)
    FailingStage = property(get_FailingStage, None)
    IsError = property(get_IsError, None)
    Message = property(get_Message, None)
    Remediation = property(get_Remediation, None)
    UnderlyingError = property(get_UnderlyingError, None)
class IsoSessionFeature(Enum, Int32):
    _name_ = 'Windows.AI.IsolationSession.Preview.IsoSessionFeature'
    Unknown = 0
    LocalAgentUser = 1
    EnterpriseAgentUser = 2
    AppScopedRegistration = 3
    DeducedEnterpriseAgentUser = 4
class IsoSessionOps(ComPtr):
    extends: IInspectable
    default_interface: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOps
    _classid_ = 'Windows.AI.IsolationSession.Preview.IsoSessionOps'
    def __init__(self, *args, **kwargs):
        if kwargs:
            super().__init__(**kwargs)
        elif len(args) == 0:
            super().__init__(move=win32more.Windows.AI.IsolationSession.Preview.IsoSessionOps.CreateInstance(*args))
        else:
            raise ValueError('no matched constructor')
    @winrt_activatemethod
    def CreateInstance(cls) -> win32more.Windows.AI.IsolationSession.Preview.IsoSessionOps: ...
    @winrt_mixinmethod
    def get_BehaviorVersion(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOps) -> Int32: ...
    @winrt_mixinmethod
    def AddUserAsync(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOps, optEnterpriseAccountName: hstr, optWamToken: hstr) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionUserResult]: ...
    @winrt_mixinmethod
    def GetFeatureLevel(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOps, feature: win32more.Windows.AI.IsolationSession.Preview.IsoSessionFeature) -> Int32: ...
    @winrt_mixinmethod
    def RemoveUserAsync(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOps, agentUserName: hstr) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionResult]: ...
    @winrt_mixinmethod
    def RunProcessWithOptionsAsync(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOps, agentUserName: hstr, processPath: hstr, arguments: hstr, options: win32more.Windows.AI.IsolationSession.Preview.IsoSessionProcessOptions) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionProcessResult]: ...
    @winrt_mixinmethod
    def StartSessionAsync(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOps, agentUserName: hstr, optWamToken: hstr) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionResult]: ...
    @winrt_mixinmethod
    def StopSessionAsync(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOps, agentUserName: hstr) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionResult]: ...
    @winrt_mixinmethod
    def AddUserAsync2(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOpsPreview2, optAppId: hstr, optEnterpriseAccountName: hstr, optWamToken: hstr) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionUserResult]: ...
    @winrt_mixinmethod
    def get_IsLocalAgentUserSupported(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOpsPreview3) -> Boolean: ...
    @winrt_mixinmethod
    def get_IsEnterpriseAgentUserSupported(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOpsPreview3) -> Boolean: ...
    @winrt_mixinmethod
    def get_IsAppScopedRegistrationSupported(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOpsPreview3) -> Boolean: ...
    @winrt_mixinmethod
    def get_IsDeducedEnterpriseAgentUserSupported(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOpsPreview4) -> Boolean: ...
    @winrt_mixinmethod
    def AddUserAsync3(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOpsPreview4, optAppId: hstr, parentWindowId: win32more.Windows.UI.WindowId) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionUserResult]: ...
    @winrt_mixinmethod
    def StartSessionAsync2(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionOpsPreview4, agentUserName: hstr, parentWindowId: win32more.Windows.UI.WindowId) -> win32more.Windows.Foundation.IAsyncOperation[win32more.Windows.AI.IsolationSession.Preview.IsoSessionResult]: ...
    BehaviorVersion = property(get_BehaviorVersion, None)
    IsAppScopedRegistrationSupported = property(get_IsAppScopedRegistrationSupported, None)
    IsDeducedEnterpriseAgentUserSupported = property(get_IsDeducedEnterpriseAgentUserSupported, None)
    IsEnterpriseAgentUserSupported = property(get_IsEnterpriseAgentUserSupported, None)
    IsLocalAgentUserSupported = property(get_IsLocalAgentUserSupported, None)
class IsoSessionProcess(ComPtr):
    extends: IInspectable
    implements: Tuple[ContextManagerProtocol]
    default_interface: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcess
    _classid_ = 'Windows.AI.IsolationSession.Preview.IsoSessionProcess'
    @winrt_mixinmethod
    def get_ErrorHandle(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcess) -> UInt64: ...
    @winrt_mixinmethod
    def get_ExitCode(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcess) -> Int32: ...
    @winrt_mixinmethod
    def get_InputHandle(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcess) -> UInt64: ...
    @winrt_mixinmethod
    def get_OutputHandle(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcess) -> UInt64: ...
    @winrt_mixinmethod
    def CloseStandardInput(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcess) -> Void: ...
    @winrt_mixinmethod
    def ResizeConsole(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcess, columns: UInt16, rows: UInt16) -> Void: ...
    @winrt_mixinmethod
    def SendCtrlClose(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcess) -> Void: ...
    @winrt_mixinmethod
    def Terminate(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcess) -> Void: ...
    @winrt_mixinmethod
    def WaitForExit(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcess, timeoutMs: UInt32) -> Int32: ...
    @winrt_mixinmethod
    def get_IsRunning(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessPreview2) -> Boolean: ...
    @winrt_mixinmethod
    def add_Exited(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessPreview2, handler: win32more.Windows.Foundation.TypedEventHandler[win32more.Windows.AI.IsolationSession.Preview.IsoSessionProcess, IInspectable]) -> win32more.Windows.Foundation.EventRegistrationToken: ...
    @winrt_mixinmethod
    def remove_Exited(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessPreview2, token: win32more.Windows.Foundation.EventRegistrationToken) -> Void: ...
    @winrt_mixinmethod
    def Close(self: win32more.Windows.Foundation.IClosable) -> Void: ...
    ErrorHandle = property(get_ErrorHandle, None)
    ExitCode = property(get_ExitCode, None)
    InputHandle = property(get_InputHandle, None)
    IsRunning = property(get_IsRunning, None)
    OutputHandle = property(get_OutputHandle, None)
    Exited = event(add_Exited, remove_Exited)
class IsoSessionProcessOptions(ComPtr):
    extends: IInspectable
    default_interface: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions
    _classid_ = 'Windows.AI.IsolationSession.Preview.IsoSessionProcessOptions'
    def __init__(self, *args, **kwargs):
        if kwargs:
            super().__init__(**kwargs)
        elif len(args) == 0:
            super().__init__(move=win32more.Windows.AI.IsolationSession.Preview.IsoSessionProcessOptions.CreateInstance(*args))
        else:
            raise ValueError('no matched constructor')
    @winrt_activatemethod
    def CreateInstance(cls) -> win32more.Windows.AI.IsolationSession.Preview.IsoSessionProcessOptions: ...
    @winrt_mixinmethod
    def get_Environment(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions) -> win32more.Windows.Foundation.Collections.IMap[hstr, hstr]: ...
    @winrt_mixinmethod
    def get_InteractiveConsole(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions) -> Boolean: ...
    @winrt_mixinmethod
    def put_InteractiveConsole(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions, value: Boolean) -> Void: ...
    @winrt_mixinmethod
    def get_RedirectStandardError(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions) -> Boolean: ...
    @winrt_mixinmethod
    def put_RedirectStandardError(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions, value: Boolean) -> Void: ...
    @winrt_mixinmethod
    def get_RedirectStandardInput(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions) -> Boolean: ...
    @winrt_mixinmethod
    def put_RedirectStandardInput(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions, value: Boolean) -> Void: ...
    @winrt_mixinmethod
    def get_RedirectStandardOutput(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions) -> Boolean: ...
    @winrt_mixinmethod
    def put_RedirectStandardOutput(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions, value: Boolean) -> Void: ...
    @winrt_mixinmethod
    def get_TimeoutMilliseconds(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions) -> UInt32: ...
    @winrt_mixinmethod
    def put_TimeoutMilliseconds(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions, value: UInt32) -> Void: ...
    @winrt_mixinmethod
    def get_WorkingDirectory(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions) -> hstr: ...
    @winrt_mixinmethod
    def put_WorkingDirectory(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessOptions, value: hstr) -> Void: ...
    Environment = property(get_Environment, None)
    InteractiveConsole = property(get_InteractiveConsole, put_InteractiveConsole)
    RedirectStandardError = property(get_RedirectStandardError, put_RedirectStandardError)
    RedirectStandardInput = property(get_RedirectStandardInput, put_RedirectStandardInput)
    RedirectStandardOutput = property(get_RedirectStandardOutput, put_RedirectStandardOutput)
    TimeoutMilliseconds = property(get_TimeoutMilliseconds, put_TimeoutMilliseconds)
    WorkingDirectory = property(get_WorkingDirectory, put_WorkingDirectory)
class IsoSessionProcessResult(ComPtr):
    extends: IInspectable
    default_interface: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessResult
    _classid_ = 'Windows.AI.IsolationSession.Preview.IsoSessionProcessResult'
    @winrt_mixinmethod
    def get_Error(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessResult) -> win32more.Windows.AI.IsolationSession.Preview.IsoSessionError: ...
    @winrt_mixinmethod
    def get_Process(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionProcessResult) -> win32more.Windows.AI.IsolationSession.Preview.IsoSessionProcess: ...
    Error = property(get_Error, None)
    Process = property(get_Process, None)
class IsoSessionResult(ComPtr):
    extends: IInspectable
    default_interface: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionResult
    _classid_ = 'Windows.AI.IsolationSession.Preview.IsoSessionResult'
    @winrt_mixinmethod
    def get_Error(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionResult) -> win32more.Windows.AI.IsolationSession.Preview.IsoSessionError: ...
    Error = property(get_Error, None)
class IsoSessionUserResult(ComPtr):
    extends: IInspectable
    default_interface: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionUserResult
    _classid_ = 'Windows.AI.IsolationSession.Preview.IsoSessionUserResult'
    @winrt_mixinmethod
    def get_AgentUserName(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionUserResult) -> hstr: ...
    @winrt_mixinmethod
    def get_AgentUserSid(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionUserResult) -> hstr: ...
    @winrt_mixinmethod
    def get_EphemeralWorkspacePath(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionUserResult) -> hstr: ...
    @winrt_mixinmethod
    def get_Error(self: win32more.Windows.AI.IsolationSession.Preview.IIsoSessionUserResult) -> win32more.Windows.AI.IsolationSession.Preview.IsoSessionError: ...
    AgentUserName = property(get_AgentUserName, None)
    AgentUserSid = property(get_AgentUserSid, None)
    EphemeralWorkspacePath = property(get_EphemeralWorkspacePath, None)
    Error = property(get_Error, None)


make_ready(__name__)
