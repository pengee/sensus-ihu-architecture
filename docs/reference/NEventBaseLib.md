# System interface reference: `NEventBaseLib`

??? warning "Generated file — do not edit by hand"
    Regenerate: `python tools/sdk_surface.py . <path-to-NEventBaseLib.dll> --index docs/reference/index.md` (generated 2026-12-30T07:12:43Z).

Evidence base: IHU 3.2 export table of `NEventBaseLib.dll` (`RAMIMAGE/modules`). C++ names demangled with `dbghelp!UndecorateSymbolNameW`; **signatures only — no code bodies** ([legal](../legal.md)). This is the framework surface (classes, methods, signatures, ordinals) — link-level, complementary to the module reports.

**464 named exports** = 464 decorated C++ + 0 undecorated C; **0 ordinal-only** (unnamed). Grouped into **83 classes**
.

## Classes

??? example "`NHandlerBase` — 36 members"

    ```
    class NHandlerBase & NHandlerBase::operator=(class NHandlerBase const &)
    int NHandlerBase::PostEvent(class NEvent *)
    int NHandlerBase::PostEvent(class NEvent *,unsigned long)
    int NHandlerBase::PostEventByProcBit(class NEvent *,unsigned long)
    NHandlerBase::NHandlerBase(class NHandlerBase const &)
    NHandlerBase::NHandlerBase(wchar_t const *,int)
    virtual int NHandlerBase::DiagControl(unsigned long,unsigned char *,unsigned long,unsigned char *,unsigned long)
    virtual int NHandlerBase::DiagControlInfo(unsigned long,unsigned long *)
    virtual int NHandlerBase::GetDriverVersion(unsigned long,wchar_t *,unsigned long)
    virtual int NHandlerBase::GetHwVersion(unsigned long,wchar_t *,unsigned long)
    virtual int NHandlerBase::IoControl(unsigned long,unsigned long,unsigned char *,unsigned long,unsigned char *,unsigned long)
    virtual int NHandlerBase::PostShutdown(void)
    virtual int NHandlerBase::RequestSanity(void)
    virtual NHandlerBase::~NHandlerBase(void)
    virtual void * NHandlerBase::RestartHandler(void)
    virtual void * NHandlerBase::ResumeHandler(void)
    virtual void * NHandlerBase::Shutdown(void)
    virtual void * NHandlerBase::SuspendHandler(void)
    virtual void NHandlerBase::NotifyProcAbendInfoCb(struct NProcAbendInfo const &)
    virtual void NHandlerBase::OnInitialize(void)
    virtual void NHandlerBase::OnInitThread(int)
    virtual void NHandlerBase::OnRequestSanity(void)
    virtual void NHandlerBase::OnRun(void)
    virtual void NHandlerBase::OnStart(void)
    virtual void NHandlerBase::OnStop(void)
    virtual void NHandlerBase::Run(void)
    void NHandlerBase::CallbackRegisteredObj(unsigned long,void *,unsigned long)
    void NHandlerBase::Initialize(void *)
    void NHandlerBase::Initialize(void)
    void NHandlerBase::RegisterCallbackObj(class NHandlerCallback *)
    void NHandlerBase::RegisterSanity(unsigned short)
    void NHandlerBase::Start(void)
    void NHandlerBase::Stop(void)
    void NHandlerBase::UnregisterCallbackObj(class NHandlerCallback *)
    void NHandlerBase::UnregisterSanity(void)
    wchar_t const * NHandlerBase::GetHandlerName(void)
    ```

??? example "`NEventHandler` — 32 members"

    ```
    class NEventHandler & NEventHandler::operator=(class NEventHandler const &)
    class NString const & NEventHandler::GetEventName(void)
    int NEventHandler::DispatchEvent(void)
    int NEventHandler::DispatchInterrupt(void)
    int NEventHandler::DispatchMessageW(void)
    int NEventHandler::DispatchTimerMsg(class NTimer *,int)
    int NEventHandler::GetThreadTime(unsigned long *)
    int NEventHandler::ProcessEvents(void)
    NEventHandler::NEventHandler(class NEventHandler const &)
    NEventHandler::NEventHandler(int)
    unsigned long NEventHandler::GetEventQueueNo(unsigned long)
    unsigned long NEventHandler::GetNumOfEventHandles(void)
    virtual NEventHandler::~NEventHandler(void)
    virtual void NEventHandler::Initialize(void)
    virtual void NEventHandler::PostEvent(class NEvent *)
    virtual void NEventHandler::PushEvent(class NEvent *)
    void * * NEventHandler::GetEventHandles(void)
    void NEventHandler::`default constructor closure'(void)
    void NEventHandler::EventWaitLoop(void)
    void NEventHandler::FinalizeEventLoop(void)
    void NEventHandler::GetDispatchWarningInfo(struct __nEventHandlerWarning *)
    void NEventHandler::InitializeEventLoop(void)
    void NEventHandler::Notify(void)
    void NEventHandler::NotifyProcessAbend(unsigned long)
    void NEventHandler::RegisterTraceLog(class NTraceLog *,unsigned long)
    void NEventHandler::SetDispatchErrorTime(unsigned long)
    void NEventHandler::SetDispatchWarningInfo(struct __nEventHandlerWarning const *)
    void NEventHandler::SetEventLog(wchar_t *,unsigned long)
    void NEventHandler::SetInterrupter(class NEventInterrupterBase *)
    void NEventHandler::Stop(void)
    void NEventHandler::WriteDispatchEndLog(enum NEvHndlrEventType,class NEvent *)
    void NEventHandler::WriteDispatchStartLog(enum NEvHndlrEventType,class NEvent *)
    ```

??? example "`NEventTransmitter` — 18 members"

    ```
    class NEvent * NEventTransmitter::CreateLargeSizeEvent(class NEvent *,int,unsigned long,unsigned long,unsigned long *)
    class NEventTransmitter & NEventTransmitter::operator=(class NEventTransmitter const &)
    int NEventTransmitter::PostEvent(class NEvent *,unsigned long,struct NSendEventInfo *)
    int NEventTransmitter::PostEvent(class NEvent *,unsigned long,unsigned long)
    NEventTransmitter::NEventTransmitter(class NEventTransmitter const &)
    NEventTransmitter::NEventTransmitter(void)
    static class NEventTransmitter * NEventTransmitter::Instance(void)
    static void NEventTransmitter::Destroy(void)
    unsigned long NEventTransmitter::GetProcBitByProcId(unsigned long)
    unsigned long NEventTransmitter::GetSequenceNo(void)
    unsigned long NEventTransmitter::RegisterProcBit(unsigned long)
    virtual NEventTransmitter::~NEventTransmitter(void)
    void NEventTransmitter::DeleteLargeSizeEvent(unsigned long,unsigned long)
    void NEventTransmitter::NotifyProcessAbend(unsigned long)
    void NEventTransmitter::QuitProcess(unsigned long)
    void NEventTransmitter::QuitProcess(unsigned long,int)
    void NEventTransmitter::SetHandlerInfo(class NHandlerBase * *,unsigned long,class NSyncObject *)
    void NEventTransmitter::UnregisterProcBit(unsigned long)
    ```

??? example "`NProcFuncProxy` — 17 members"

    ```
    class NProcFuncProxy & NProcFuncProxy::operator=(class NProcFuncProxy const &)
    int NProcFuncProxy::Connect(void)
    int NProcFuncProxy::IsConnected(void)
    NProcFuncProxy::NProcFuncProxy(class NProcFuncProxy const &)
    NProcFuncProxy::NProcFuncProxy(void)
    virtual enum NPROC_FUNC_RESULT NProcFuncProxy::CallFunctionAsync(unsigned long,unsigned char *,unsigned long)
    virtual enum NPROC_FUNC_RESULT NProcFuncProxy::CallFunctionSync(unsigned long,unsigned char *,unsigned long,unsigned char *,unsigned long,unsigned long)
    virtual NProcFuncProxy::~NProcFuncProxy(void)
    void NProcFuncProxy::Disconnect(int)
    void NProcFuncProxy::Disconnect(void)
    void NProcFuncProxy::ProcFuncError(wchar_t const *,unsigned long,unsigned char *,unsigned long,unsigned long,unsigned long)
    void NProcFuncProxy::SetConnectInterval(unsigned long)
    void NProcFuncProxy::SetConnectRetry(unsigned long)
    void NProcFuncProxy::SetMaxDataSize(unsigned long)
    void NProcFuncProxy::SetProxyName(wchar_t const *)
    void NProcFuncProxy::SetStubName(wchar_t const *)
    wchar_t const * NProcFuncProxy::GetStubName(void)
    ```

??? example "`NEventObjList` — 16 members"

    ```
    class NEvent * NEventObjList::GetElement(long)const
    class NEvent * NEventObjList::GetLast(void)const
    class NEvent * NEventObjList::Nth(long)const
    class NEvent * NEventObjList::Pop(void)
    class NEvent * NEventObjList::RemoveLast(void)
    class NEventObjList & NEventObjList::operator=(class NEventObjList const &)
    int NEventObjList::Add(class NEvent const *,class NEvent const *)
    int NEventObjList::Insert(class NEvent const *,class NEvent const *)
    int NEventObjList::InsertPos(class NEvent const *,unsigned long)
    int NEventObjList::Push(class NEvent const *)
    NEventObjList::NEventObjList(class NEventObjList const &)
    NEventObjList::NEventObjList(void)
    virtual NEventObjList::~NEventObjList(void)
    void NEventObjList::Clear(void)
    void NEventObjList::DeleteData(void)
    void NEventObjList::Remove(class NEvent const *)
    ```

??? example "`NHandlerEventBaseObjList` — 16 members"

    ```
    class NHandlerEventBase * NHandlerEventBaseObjList::GetElement(long)const
    class NHandlerEventBase * NHandlerEventBaseObjList::GetLast(void)const
    class NHandlerEventBase * NHandlerEventBaseObjList::Nth(long)const
    class NHandlerEventBase * NHandlerEventBaseObjList::Pop(void)
    class NHandlerEventBase * NHandlerEventBaseObjList::RemoveLast(void)
    class NHandlerEventBaseObjList & NHandlerEventBaseObjList::operator=(class NHandlerEventBaseObjList const &)
    int NHandlerEventBaseObjList::Add(class NHandlerEventBase const *,class NHandlerEventBase const *)
    int NHandlerEventBaseObjList::Insert(class NHandlerEventBase const *,class NHandlerEventBase const *)
    int NHandlerEventBaseObjList::InsertPos(class NHandlerEventBase const *,unsigned long)
    int NHandlerEventBaseObjList::Push(class NHandlerEventBase const *)
    NHandlerEventBaseObjList::NHandlerEventBaseObjList(class NHandlerEventBaseObjList const &)
    NHandlerEventBaseObjList::NHandlerEventBaseObjList(void)
    virtual NHandlerEventBaseObjList::~NHandlerEventBaseObjList(void)
    void NHandlerEventBaseObjList::Clear(void)
    void NHandlerEventBaseObjList::DeleteData(void)
    void NHandlerEventBaseObjList::Remove(class NHandlerEventBase const *)
    ```

??? example "`NHandlerProxyBase` — 16 members"

    ```
    class NHandlerProxyBase & NHandlerProxyBase::operator=(class NHandlerProxyBase const &)
    int NHandlerProxyBase::CopyHandlerEvent(class NHandlerEventBase *,class NHandlerEventBase const *)
    int NHandlerProxyBase::GetCurrentEvent(class NHandlerEventBase *)
    int NHandlerProxyBase::SetCurrentEvent(class NHandlerEventBase *)
    NHandlerProxyBase::NHandlerProxyBase(class NHandlerProxyBase const &)
    NHandlerProxyBase::NHandlerProxyBase(wchar_t const *)
    unsigned long NHandlerProxyBase::GetSeqNum(void)
    virtual enum NPROC_FUNC_RESULT NHandlerProxyBase::CallFunctionAsync(unsigned long,unsigned char *,unsigned long)
    virtual enum NPROC_FUNC_RESULT NHandlerProxyBase::CallFunctionSync(unsigned long,unsigned char *,unsigned long,unsigned char *,unsigned long,unsigned long)
    virtual int NHandlerProxyBase::OnCopyHandlerEvent(long,class NHandlerEventBase *,class NHandlerEventBase const *)
    virtual NHandlerProxyBase::~NHandlerProxyBase(void)
    virtual void NHandlerProxyBase::OnPostEvent(long,unsigned char *,unsigned long)
    void NHandlerProxyBase::NotifyEventHandler(class NEventHandler *)
    void NHandlerProxyBase::PostEvent(class NEvent *)
    void NHandlerProxyBase::PostEvent(long,unsigned char *,unsigned long)
    void NHandlerProxyBase::RegisterTraceLog(class NTraceLog *)
    ```

??? example "`NLargeSizeEventMemoryObjList` — 16 members"

    ```
    class NLargeSizeEventMemory * NLargeSizeEventMemoryObjList::GetElement(long)const
    class NLargeSizeEventMemory * NLargeSizeEventMemoryObjList::GetLast(void)const
    class NLargeSizeEventMemory * NLargeSizeEventMemoryObjList::Nth(long)const
    class NLargeSizeEventMemory * NLargeSizeEventMemoryObjList::Pop(void)
    class NLargeSizeEventMemory * NLargeSizeEventMemoryObjList::RemoveLast(void)
    class NLargeSizeEventMemoryObjList & NLargeSizeEventMemoryObjList::operator=(class NLargeSizeEventMemoryObjList const &)
    int NLargeSizeEventMemoryObjList::Add(class NLargeSizeEventMemory const *,class NLargeSizeEventMemory const *)
    int NLargeSizeEventMemoryObjList::Insert(class NLargeSizeEventMemory const *,class NLargeSizeEventMemory const *)
    int NLargeSizeEventMemoryObjList::InsertPos(class NLargeSizeEventMemory const *,unsigned long)
    int NLargeSizeEventMemoryObjList::Push(class NLargeSizeEventMemory const *)
    NLargeSizeEventMemoryObjList::NLargeSizeEventMemoryObjList(class NLargeSizeEventMemoryObjList const &)
    NLargeSizeEventMemoryObjList::NLargeSizeEventMemoryObjList(void)
    virtual NLargeSizeEventMemoryObjList::~NLargeSizeEventMemoryObjList(void)
    void NLargeSizeEventMemoryObjList::Clear(void)
    void NLargeSizeEventMemoryObjList::DeleteData(void)
    void NLargeSizeEventMemoryObjList::Remove(class NLargeSizeEventMemory const *)
    ```

??? example "`NProcSanityInfoObjList` — 16 members"

    ```
    class NProcSanityInfo * NProcSanityInfoObjList::GetElement(long)const
    class NProcSanityInfo * NProcSanityInfoObjList::GetLast(void)const
    class NProcSanityInfo * NProcSanityInfoObjList::Nth(long)const
    class NProcSanityInfo * NProcSanityInfoObjList::Pop(void)
    class NProcSanityInfo * NProcSanityInfoObjList::RemoveLast(void)
    class NProcSanityInfoObjList & NProcSanityInfoObjList::operator=(class NProcSanityInfoObjList const &)
    int NProcSanityInfoObjList::Add(class NProcSanityInfo const *,class NProcSanityInfo const *)
    int NProcSanityInfoObjList::Insert(class NProcSanityInfo const *,class NProcSanityInfo const *)
    int NProcSanityInfoObjList::InsertPos(class NProcSanityInfo const *,unsigned long)
    int NProcSanityInfoObjList::Push(class NProcSanityInfo const *)
    NProcSanityInfoObjList::NProcSanityInfoObjList(class NProcSanityInfoObjList const &)
    NProcSanityInfoObjList::NProcSanityInfoObjList(void)
    virtual NProcSanityInfoObjList::~NProcSanityInfoObjList(void)
    void NProcSanityInfoObjList::Clear(void)
    void NProcSanityInfoObjList::DeleteData(void)
    void NProcSanityInfoObjList::Remove(class NProcSanityInfo const *)
    ```

??? example "`NEvent` — 15 members"

    ```
    class NEvent & NEvent::operator=(class NEvent const &)
    NEvent::NEvent(class NEvent const &)
    NEvent::NEvent(long)
    NEvent::NEvent(long,unsigned long)
    NEvent::NEvent(void)
    static void * NEvent::operator new(unsigned int)
    static void NEvent::operator delete(void *)
    virtual int NEvent::IsLageSizeEvent(void)
    virtual int NEvent::Pack(unsigned char *,int,int *)
    virtual long NEvent::GetEventType(void)const
    virtual long NEvent::GetLogData(char *)
    virtual NEvent::~NEvent(void)
    virtual unsigned long NEvent::GetEventPriority(void)const
    virtual unsigned long NEvent::GetPackedSize(void)
    virtual void NEvent::SetEventPriority(unsigned long)
    ```

??? example "`NEventList` — 15 members"

    ```
    class NEvent * NEventList::GetElement(long)const
    class NEvent * NEventList::GetLast(void)const
    class NEvent * NEventList::Nth(long)const
    class NEvent * NEventList::Pop(void)
    class NEvent * NEventList::RemoveLast(void)
    class NEventList & NEventList::operator=(class NEventList const &)
    int NEventList::Add(class NEvent const *,class NEvent const *)
    int NEventList::Insert(class NEvent const *,class NEvent const *)
    int NEventList::InsertPos(class NEvent const *,unsigned long)
    int NEventList::Push(class NEvent const *)
    NEventList::NEventList(class NEventList const &)
    NEventList::NEventList(void)
    virtual NEventList::~NEventList(void)
    void NEventList::DeleteData(void)
    void NEventList::Remove(class NEvent const *)
    ```

??? example "`NHandlerCallbackList` — 15 members"

    ```
    class NHandlerCallback * NHandlerCallbackList::GetElement(long)const
    class NHandlerCallback * NHandlerCallbackList::GetLast(void)const
    class NHandlerCallback * NHandlerCallbackList::Nth(long)const
    class NHandlerCallback * NHandlerCallbackList::Pop(void)
    class NHandlerCallback * NHandlerCallbackList::RemoveLast(void)
    class NHandlerCallbackList & NHandlerCallbackList::operator=(class NHandlerCallbackList const &)
    int NHandlerCallbackList::Add(class NHandlerCallback const *,class NHandlerCallback const *)
    int NHandlerCallbackList::Insert(class NHandlerCallback const *,class NHandlerCallback const *)
    int NHandlerCallbackList::InsertPos(class NHandlerCallback const *,unsigned long)
    int NHandlerCallbackList::Push(class NHandlerCallback const *)
    NHandlerCallbackList::NHandlerCallbackList(class NHandlerCallbackList const &)
    NHandlerCallbackList::NHandlerCallbackList(void)
    virtual NHandlerCallbackList::~NHandlerCallbackList(void)
    void NHandlerCallbackList::DeleteData(void)
    void NHandlerCallbackList::Remove(class NHandlerCallback const *)
    ```

??? example "`NEventWatcher` — 14 members"

    ```
    class NEventWatcher & NEventWatcher::operator=(class NEventWatcher const &)
    class NHandlerProxyBase * NEventWatcher::GetHandlerProxy(unsigned long)
    NEventWatcher::NEventWatcher(class NEventWatcher const &)
    NEventWatcher::NEventWatcher(void)
    static class NEventWatcher * NEventWatcher::Instance(void)
    static void NEventWatcher::Destroy(void)
    virtual NEventWatcher::~NEventWatcher(void)
    virtual void NEventWatcher::Initialize(void)
    virtual void NEventWatcher::OnFuncCallReq(unsigned long,unsigned long,unsigned char *,unsigned long,unsigned char *,unsigned long)
    virtual void NEventWatcher::Stop(void)
    void NEventWatcher::NotifyEventHandler(class NEventHandler *)
    void NEventWatcher::RegisterHandlerProxy(class NHandlerProxyBase *,unsigned long)
    void NEventWatcher::RegisterTraceLog(class NTraceLog *,unsigned long)
    void NEventWatcher::Start(wchar_t const *)
    ```

??? example "`NProcSanityChecker` — 13 members"

    ```
    NProcSanityChecker::NProcSanityChecker(void)
    static class NProcSanityChecker * NProcSanityChecker::Instance(void)
    static int NProcSanityChecker::IsActive(void)
    static void NProcSanityChecker::Destroy(void)
    virtual NProcSanityChecker::~NProcSanityChecker(void)
    virtual void NProcSanityChecker::OnTimer(void)
    void NProcSanityChecker::OutputThreadCallStack(void *)
    void NProcSanityChecker::RegisterSanityCheck(unsigned long,unsigned short)
    void NProcSanityChecker::RequestSanity(unsigned long)
    void NProcSanityChecker::SanityReplied(unsigned long)
    void NProcSanityChecker::StartSanityCheck(int,class NWdtCallback *,int)
    void NProcSanityChecker::StopSanityCheck(void)
    void NProcSanityChecker::UnregisterSanityCheck(unsigned long)
    ```

??? example "`NProcFuncStub` — 12 members"

    ```
    NProcFuncStub::NProcFuncStub(void)
    virtual int NProcFuncStub::RequestSanity(void)
    virtual NProcFuncStub::~NProcFuncStub(void)
    virtual void NProcFuncStub::Initialize(void)
    virtual void NProcFuncStub::Run(void)
    virtual void NProcFuncStub::Start(wchar_t *)
    virtual void NProcFuncStub::Stop(void)
    void NProcFuncStub::ParseMsg(unsigned char *,unsigned long)
    void NProcFuncStub::SetMaxDataSize(unsigned long)
    void NProcFuncStub::SetMsgBuffSize(unsigned long)
    void NProcFuncStub::SetName(wchar_t const *)
    wchar_t const * NProcFuncStub::GetName(void)
    ```

??? example "`NEventBaseProxy` — 11 members"

    ```
    class NEventBaseProxy & NEventBaseProxy::operator=(class NEventBaseProxy const &)
    NEventBaseProxy::NEventBaseProxy(class NEventBaseProxy const &)
    NEventBaseProxy::NEventBaseProxy(void)
    static class NEventBaseProxy * NEventBaseProxy::Instance(void)
    static void NEventBaseProxy::Destroy(void)
    virtual NEventBaseProxy::~NEventBaseProxy(void)
    void NEventBaseProxy::DeleteLargeSizeEvent(unsigned long)
    void NEventBaseProxy::NotifyProcessAbend(unsigned long)
    void NEventBaseProxy::QuitProcess(void)
    void NEventBaseProxy::RegisterProcSanityCheck(unsigned short)
    void NEventBaseProxy::ReplyProcSanity(void)
    ```

??? example "`NEventLogFile` — 10 members"

    ```
    class NEventLogFile & NEventLogFile::operator=(class NEventLogFile const &)
    int NEventLogFile::LogClose(void)
    int NEventLogFile::LogOpen(void)
    int NEventLogFile::LogOut(unsigned long,void *,unsigned long)
    NEventLogFile::NEventLogFile(class NEventLogFile const &)
    NEventLogFile::NEventLogFile(void)
    static class NEventLogFile * NEventLogFile::Instance(void)
    static void NEventLogFile::Destroy(void)
    virtual int NEventLogFile::RecoveryLogFile(void)
    virtual NEventLogFile::~NEventLogFile(void)
    ```

??? example "`NLargeSizeEvent` — 10 members"

    ```
    class NLargeSizeEvent & NLargeSizeEvent::operator=(class NLargeSizeEvent const &)
    NLargeSizeEvent::NLargeSizeEvent(class NLargeSizeEvent const &)
    NLargeSizeEvent::NLargeSizeEvent(int,long,unsigned long)
    NLargeSizeEvent::NLargeSizeEvent(unsigned char *,int *)
    NLargeSizeEvent::NLargeSizeEvent(void)
    virtual int NLargeSizeEvent::IsLageSizeEvent(void)
    virtual int NLargeSizeEvent::Pack(unsigned char *,int,int *)
    virtual long NLargeSizeEvent::GetEventType(void)const
    virtual NLargeSizeEvent::~NLargeSizeEvent(void)
    virtual void NLargeSizeEvent::DoAction(class NEventHandler *)
    ```

??? example "`NLargeSizeEventMemory` — 10 members"

    ```
    class NLargeSizeEventMemory & NLargeSizeEventMemory::operator=(class NLargeSizeEventMemory const &)
    NLargeSizeEventMemory::NLargeSizeEventMemory(class NLargeSizeEventMemory const &)
    NLargeSizeEventMemory::NLargeSizeEventMemory(unsigned long)
    NLargeSizeEventMemory::NLargeSizeEventMemory(unsigned long,unsigned long)
    unsigned char * NLargeSizeEventMemory::AllocEventMemory(class NEvent *,int)
    unsigned char * NLargeSizeEventMemory::OpenEventMemory(void)
    virtual NLargeSizeEventMemory::~NLargeSizeEventMemory(void)
    void NLargeSizeEventMemory::FreeEventMemory(void)
    void NLargeSizeEventMemory::Lock(void)
    void NLargeSizeEventMemory::UnLock(void)
    ```

??? example "`NHandlerRequestReceiver` — 8 members"

    ```
    class NHandlerRequestReceiver & NHandlerRequestReceiver::operator=(class NHandlerRequestReceiver const &)
    NHandlerRequestReceiver::NHandlerRequestReceiver(class NHandlerBase *,wchar_t const *)
    NHandlerRequestReceiver::NHandlerRequestReceiver(class NHandlerRequestReceiver const &)
    virtual NHandlerRequestReceiver::~NHandlerRequestReceiver(void)
    virtual void NHandlerRequestReceiver::Initialize(void)
    virtual void NHandlerRequestReceiver::OnFuncCallReq(unsigned long,unsigned long,unsigned char *,unsigned long,unsigned char *,unsigned long)
    virtual void NHandlerRequestReceiver::Start(void)
    virtual void NHandlerRequestReceiver::Stop(void)
    ```

??? example "`NEventListIterator` — 7 members"

    ```
    class NEvent * NEventListIterator::Current(void)const
    class NEvent * NEventListIterator::operator()(void)
    class NEventListIterator & NEventListIterator::operator=(class NEventListIterator const &)
    NEventListIterator::NEventListIterator(class NEventList const &,long)
    NEventListIterator::NEventListIterator(class NEventListIterator const &)
    NEventListIterator::NEventListIterator(void)
    virtual NEventListIterator::~NEventListIterator(void)
    ```

??? example "`NEventObjListIterator` — 7 members"

    ```
    class NEvent * NEventObjListIterator::Current(void)const
    class NEvent * NEventObjListIterator::operator()(void)
    class NEventObjListIterator & NEventObjListIterator::operator=(class NEventObjListIterator const &)
    NEventObjListIterator::NEventObjListIterator(class NEventObjList const &,long)
    NEventObjListIterator::NEventObjListIterator(class NEventObjListIterator const &)
    NEventObjListIterator::NEventObjListIterator(void)
    virtual NEventObjListIterator::~NEventObjListIterator(void)
    ```

??? example "`NHandlerCallbackListIterator` — 7 members"

    ```
    class NHandlerCallback * NHandlerCallbackListIterator::Current(void)const
    class NHandlerCallback * NHandlerCallbackListIterator::operator()(void)
    class NHandlerCallbackListIterator & NHandlerCallbackListIterator::operator=(class NHandlerCallbackListIterator const &)
    NHandlerCallbackListIterator::NHandlerCallbackListIterator(class NHandlerCallbackList const &,long)
    NHandlerCallbackListIterator::NHandlerCallbackListIterator(class NHandlerCallbackListIterator const &)
    NHandlerCallbackListIterator::NHandlerCallbackListIterator(void)
    virtual NHandlerCallbackListIterator::~NHandlerCallbackListIterator(void)
    ```

??? example "`NHandlerEventBaseObjListIterator` — 7 members"

    ```
    class NHandlerEventBase * NHandlerEventBaseObjListIterator::Current(void)const
    class NHandlerEventBase * NHandlerEventBaseObjListIterator::operator()(void)
    class NHandlerEventBaseObjListIterator & NHandlerEventBaseObjListIterator::operator=(class NHandlerEventBaseObjListIterator const &)
    NHandlerEventBaseObjListIterator::NHandlerEventBaseObjListIterator(class NHandlerEventBaseObjList const &,long)
    NHandlerEventBaseObjListIterator::NHandlerEventBaseObjListIterator(class NHandlerEventBaseObjListIterator const &)
    NHandlerEventBaseObjListIterator::NHandlerEventBaseObjListIterator(void)
    virtual NHandlerEventBaseObjListIterator::~NHandlerEventBaseObjListIterator(void)
    ```

??? example "`NLargeSizeEventMemoryObjListIterator` — 7 members"

    ```
    class NLargeSizeEventMemory * NLargeSizeEventMemoryObjListIterator::Current(void)const
    class NLargeSizeEventMemory * NLargeSizeEventMemoryObjListIterator::operator()(void)
    class NLargeSizeEventMemoryObjListIterator & NLargeSizeEventMemoryObjListIterator::operator=(class NLargeSizeEventMemoryObjListIterator const &)
    NLargeSizeEventMemoryObjListIterator::NLargeSizeEventMemoryObjListIterator(class NLargeSizeEventMemoryObjList const &,long)
    NLargeSizeEventMemoryObjListIterator::NLargeSizeEventMemoryObjListIterator(class NLargeSizeEventMemoryObjListIterator const &)
    NLargeSizeEventMemoryObjListIterator::NLargeSizeEventMemoryObjListIterator(void)
    virtual NLargeSizeEventMemoryObjListIterator::~NLargeSizeEventMemoryObjListIterator(void)
    ```

??? example "`NProcSanityEvent` — 7 members"

    ```
    class NProcSanityEvent & NProcSanityEvent::operator=(class NProcSanityEvent const &)
    NProcSanityEvent::NProcSanityEvent(class NProcSanityEvent const &)
    NProcSanityEvent::NProcSanityEvent(unsigned char *,int *)
    NProcSanityEvent::NProcSanityEvent(void)
    virtual int NProcSanityEvent::Pack(unsigned char *,int,int *)
    virtual NProcSanityEvent::~NProcSanityEvent(void)
    virtual void NProcSanityEvent::DoAction(class NEventHandler *)
    ```

??? example "`NProcSanityInfo` — 7 members"

    ```
    class NProcSanityInfo & NProcSanityInfo::operator=(class NProcSanityInfo const &)
    enum NPROC_SANITYCHECK NProcSanityInfo::Check(unsigned short)
    NProcSanityInfo::NProcSanityInfo(unsigned long,unsigned short)
    NProcSanityInfo::~NProcSanityInfo(void)
    unsigned long NProcSanityInfo::GetProcessID(void)
    unsigned short NProcSanityInfo::GetInterval(void)
    void NProcSanityInfo::SanityReplied(void)
    ```

??? example "`NProcSanityInfoObjListIterator` — 7 members"

    ```
    class NProcSanityInfo * NProcSanityInfoObjListIterator::Current(void)const
    class NProcSanityInfo * NProcSanityInfoObjListIterator::operator()(void)
    class NProcSanityInfoObjListIterator & NProcSanityInfoObjListIterator::operator=(class NProcSanityInfoObjListIterator const &)
    NProcSanityInfoObjListIterator::NProcSanityInfoObjListIterator(class NProcSanityInfoObjList const &,long)
    NProcSanityInfoObjListIterator::NProcSanityInfoObjListIterator(class NProcSanityInfoObjListIterator const &)
    NProcSanityInfoObjListIterator::NProcSanityInfoObjListIterator(void)
    virtual NProcSanityInfoObjListIterator::~NProcSanityInfoObjListIterator(void)
    ```

??? example "`NProcSanitySystem` — 7 members"

    ```
    class NProcSanitySystem & NProcSanitySystem::operator=(class NProcSanitySystem const &)
    NProcSanitySystem::NProcSanitySystem(class NProcSanitySystem const &)
    NProcSanitySystem::NProcSanitySystem(void)
    virtual NProcSanitySystem::~NProcSanitySystem(void)
    void NProcSanitySystem::StartSanityCheck(int,class NWdtCallback *)
    void NProcSanitySystem::StartSanityCheck(int,class NWdtCallback *,int)
    void NProcSanitySystem::StopSanityCheck(void)
    ```

??? example "`NEventBaseLibInitializer` — 6 members"

    ```
    class NEventBaseLibInitializer & NEventBaseLibInitializer::operator=(class NEventBaseLibInitializer const &)
    int NEventBaseLibInitializer::Initialize(void)
    int NEventBaseLibInitializer::InitializeForSsb(void)
    NEventBaseLibInitializer::NEventBaseLibInitializer(class NEventBaseLibInitializer const &)
    NEventBaseLibInitializer::NEventBaseLibInitializer(void)
    virtual NEventBaseLibInitializer::~NEventBaseLibInitializer(void)
    ```

??? example "`NHandlerEventBase` — 6 members"

    ```
    class NHandlerEventBase & NHandlerEventBase::operator=(class NHandlerEventBase const &)
    NHandlerEventBase::NHandlerEventBase(class NHandlerEventBase const &)
    NHandlerEventBase::NHandlerEventBase(long)
    virtual NHandlerEventBase::~NHandlerEventBase(void)
    virtual void NHandlerEventBase::DoAction(class NEventHandler *)
    void NHandlerEventBase::SetCurrentEvent(void)
    ```

??? example "`NHandlerThread` — 6 members"

    ```
    class NHandlerThread & NHandlerThread::operator=(class NHandlerThread const &)
    NHandlerThread::NHandlerThread(class NHandlerThread const &)
    NHandlerThread::NHandlerThread(void)
    virtual NHandlerThread::~NHandlerThread(void)
    virtual unsigned long NHandlerThread::WaitEvent(unsigned long)
    virtual void NHandlerThread::SetWaitEvent(unsigned long,void * *)
    ```

??? example "`NEventBaseReceiver` — 5 members"

    ```
    NEventBaseReceiver::NEventBaseReceiver(void)
    virtual NEventBaseReceiver::~NEventBaseReceiver(void)
    virtual void NEventBaseReceiver::OnFuncCallReq(unsigned long,unsigned long,unsigned char *,unsigned long,unsigned char *,unsigned long)
    void NEventBaseReceiver::NotifyProcessAbend(unsigned long,unsigned char *,unsigned long)
    void NEventBaseReceiver::QuitProcess(unsigned long)
    ```

??? example "`NEventInterrupterBase` — 4 members"

    ```
    class NEventInterrupterBase & NEventInterrupterBase::operator=(class NEventInterrupterBase const &)
    NEventInterrupterBase::NEventInterrupterBase(class NEventInterrupterBase const &)
    NEventInterrupterBase::NEventInterrupterBase(void)
    virtual NEventInterrupterBase::~NEventInterrupterBase(void)
    ```

??? example "`NHandlerCallback` — 4 members"

    ```
    class NHandlerCallback & NHandlerCallback::operator=(class NHandlerCallback const &)
    NHandlerCallback::NHandlerCallback(class NHandlerCallback const &)
    NHandlerCallback::NHandlerCallback(void)
    virtual NHandlerCallback::~NHandlerCallback(void)
    ```

??? example "`NQuitProc` — 4 members"

    ```
    class NQuitProc & NQuitProc::operator=(class NQuitProc const &)
    NQuitProc::NQuitProc(void)
    NQuitProc::~NQuitProc(void)
    void NQuitProc::Quit(void)
    ```

??? example "`NTraceLog` — 4 members"

    ```
    NTraceLog::NTraceLog(class NTraceLog const &)
    NTraceLog::NTraceLog(void)
    virtual class NTraceLog & NTraceLog::operator=(class NTraceLog const &)
    virtual NTraceLog::~NTraceLog(void)
    ```

??? example "`class NEventBaseProxy * NEventBaseProxy` — 1 members"

    ```
    static class NEventBaseProxy * NEventBaseProxy::_instance
    ```

??? example "`class NEventLogFile * NEventLogFile` — 1 members"

    ```
    static class NEventLogFile * NEventLogFile::_instance
    ```

??? example "`class NEventTransmitter * NEventTransmitter` — 1 members"

    ```
    static class NEventTransmitter * NEventTransmitter::_instance
    ```

??? example "`class NEventWatcher * NEventWatcher` — 1 members"

    ```
    static class NEventWatcher * NEventWatcher::_instance
    ```

??? example "`class NProcSanityChecker * NProcSanityChecker` — 1 members"

    ```
    static class NProcSanityChecker * NProcSanityChecker::_instance
    ```

??? example "`class NSyncObject NEventBaseProxy` — 1 members"

    ```
    static class NSyncObject NEventBaseProxy::sync
    ```

??? example "`class NSyncObject NEventLogFile` — 1 members"

    ```
    static class NSyncObject NEventLogFile::nCreateSync
    ```

??? example "`class NSyncObject NEventTransmitter` — 1 members"

    ```
    static class NSyncObject NEventTransmitter::inst_sync
    ```

??? example "`class NSyncObject NEventWatcher` — 1 members"

    ```
    static class NSyncObject NEventWatcher::sync
    ```

??? example "`class NSyncObject NProcSanityChecker` — 1 members"

    ```
    static class NSyncObject NProcSanityChecker::create_sync
    ```

??? example "`const NEvent` — 1 members"

    ```
    const NEvent::`vftable'
    ```

??? example "`const NEventBaseLibInitializer` — 1 members"

    ```
    const NEventBaseLibInitializer::`vftable'
    ```

??? example "`const NEventBaseProxy` — 1 members"

    ```
    const NEventBaseProxy::`vftable'
    ```

??? example "`const NEventBaseReceiver` — 1 members"

    ```
    const NEventBaseReceiver::`vftable'
    ```

??? example "`const NEventHandler` — 1 members"

    ```
    const NEventHandler::`vftable'
    ```

??? example "`const NEventInterrupterBase` — 1 members"

    ```
    const NEventInterrupterBase::`vftable'
    ```

??? example "`const NEventList` — 1 members"

    ```
    const NEventList::`vftable'
    ```

??? example "`const NEventListIterator` — 1 members"

    ```
    const NEventListIterator::`vftable'
    ```

??? example "`const NEventLogFile` — 1 members"

    ```
    const NEventLogFile::`vftable'
    ```

??? example "`const NEventObjList` — 1 members"

    ```
    const NEventObjList::`vftable'
    ```

??? example "`const NEventObjListIterator` — 1 members"

    ```
    const NEventObjListIterator::`vftable'
    ```

??? example "`const NEventTransmitter` — 1 members"

    ```
    const NEventTransmitter::`vftable'
    ```

??? example "`const NEventWatcher` — 1 members"

    ```
    const NEventWatcher::`vftable'
    ```

??? example "`const NHandlerBase` — 1 members"

    ```
    const NHandlerBase::`vftable'
    ```

??? example "`const NHandlerCallback` — 1 members"

    ```
    const NHandlerCallback::`vftable'
    ```

??? example "`const NHandlerCallbackList` — 1 members"

    ```
    const NHandlerCallbackList::`vftable'
    ```

??? example "`const NHandlerCallbackListIterator` — 1 members"

    ```
    const NHandlerCallbackListIterator::`vftable'
    ```

??? example "`const NHandlerEventBase` — 1 members"

    ```
    const NHandlerEventBase::`vftable'
    ```

??? example "`const NHandlerEventBaseObjList` — 1 members"

    ```
    const NHandlerEventBaseObjList::`vftable'
    ```

??? example "`const NHandlerEventBaseObjListIterator` — 1 members"

    ```
    const NHandlerEventBaseObjListIterator::`vftable'
    ```

??? example "`const NHandlerProxyBase` — 1 members"

    ```
    const NHandlerProxyBase::`vftable'
    ```

??? example "`const NHandlerRequestReceiver` — 1 members"

    ```
    const NHandlerRequestReceiver::`vftable'
    ```

??? example "`const NHandlerThread` — 1 members"

    ```
    const NHandlerThread::`vftable'
    ```

??? example "`const NLargeSizeEvent` — 1 members"

    ```
    const NLargeSizeEvent::`vftable'
    ```

??? example "`const NLargeSizeEventMemory` — 1 members"

    ```
    const NLargeSizeEventMemory::`vftable'
    ```

??? example "`const NLargeSizeEventMemoryObjList` — 1 members"

    ```
    const NLargeSizeEventMemoryObjList::`vftable'
    ```

??? example "`const NLargeSizeEventMemoryObjListIterator` — 1 members"

    ```
    const NLargeSizeEventMemoryObjListIterator::`vftable'
    ```

??? example "`const NProcFuncProxy` — 1 members"

    ```
    const NProcFuncProxy::`vftable'
    ```

??? example "`const NProcFuncStub` — 1 members"

    ```
    const NProcFuncStub::`vftable'
    ```

??? example "`const NProcSanityChecker` — 1 members"

    ```
    const NProcSanityChecker::`vftable'
    ```

??? example "`const NProcSanityEvent` — 1 members"

    ```
    const NProcSanityEvent::`vftable'
    ```

??? example "`const NProcSanityInfoObjList` — 1 members"

    ```
    const NProcSanityInfoObjList::`vftable'
    ```

??? example "`const NProcSanityInfoObjListIterator` — 1 members"

    ```
    const NProcSanityInfoObjListIterator::`vftable'
    ```

??? example "`const NProcSanitySystem` — 1 members"

    ```
    const NProcSanitySystem::`vftable'
    ```

??? example "`const NTraceLog` — 1 members"

    ```
    const NTraceLog::`vftable'
    ```

??? example "`void * NEvent` — 1 members"

    ```
    static void * NEvent::heap_mem
    ```

