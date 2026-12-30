# System interface reference: `NStandardLib`

??? warning "Generated file — do not edit by hand"
    Regenerate: `python tools/sdk_surface.py . <path-to-NStandardLib.dll> --index docs/reference/index.md` (generated 2026-12-30T07:12:43Z).

Evidence base: IHU 3.2 export table of `NStandardLib.dll` (`RAMIMAGE/modules`). C++ names demangled with `dbghelp!UndecorateSymbolNameW`; **signatures only — no code bodies** ([legal](../legal.md)). This is the framework surface (classes, methods, signatures, ordinals) — link-level, complementary to the module reports.

**1266 named exports** = 1266 decorated C++ + 0 undecorated C; **0 ordinal-only** (unnamed). Grouped into **182 classes**
 + 65 global C++ functions.

??? info "Global C++ functions (65)"

    ```
    class NString operator+(class NString const &,class NString const &)
    class NTime operator+(class NTime const &,class NTimeSpan const &)
    class NTime operator-(class NTime const &,class NTimeSpan const &)
    class NTimeHoliday operator+(class NTimeHoliday const &,class NTimeSpan const &)
    class NTimeHoliday operator-(class NTimeHoliday const &,class NTimeSpan const &)
    class NTimeSpan operator+(class NTimeSpan const &,class NTimeSpan const &)
    class NTimeSpan operator-(class NTime const &,class NTime const &)
    class NTimeSpan operator-(class NTimeSpan const &,class NTimeSpan const &)
    enum NStringType GetStringType(char const *,unsigned long)
    enum NStringType GetStringType(wchar_t const *,unsigned long)
    int CharLen(unsigned long,char const *)
    int CharToChar(char const *,int,char *,int)
    int CharToUTF8(char const *,int,char *,int)
    int CharToWChar(char const *,int,wchar_t *,int)
    int CharToWChar(char const *,int,wchar_t *,int,unsigned long)
    int CharToWChar(unsigned long,char const *,int,wchar_t *,int)
    int CharToWChar(unsigned long,char const *,int,wchar_t *,int,unsigned long)
    int DecodeSurrogatePair(wchar_t,wchar_t,unsigned long *)
    int EUCJToSJIS(char const *,int,char *,int)
    int EUCJToWChar(char const *,int,wchar_t *,int)
    int JISToSJIS(char const *,int,char *,int)
    int JISToWChar(char const *,int,wchar_t *,int)
    int SJISToEUCJ(char const *,int,char *,int)
    int SJISToJIS(char const *,int,char *,int)
    int UTF8ToChar(char const *,int,char *,int)
    int UTF8ToWChar(char const *,int,wchar_t *,int)
    int WCharToChar(unsigned long,wchar_t const *,int,char *,int)
    int WCharToChar(unsigned long,wchar_t const *,int,char *,int,char *)
    int WCharToChar(wchar_t const *,int,char *,int)
    int WCharToChar(wchar_t const *,int,char *,int,char *)
    int WCharToEUCJ(wchar_t const *,int,char *,int)
    int WCharToEUCJ(wchar_t const *,int,char *,int,char *)
    int WCharToJIS(wchar_t const *,int,char *,int)
    int WCharToJIS(wchar_t const *,int,char *,int,char *)
    int WCharToUTF8(wchar_t const *,int,char *,int)
    int WCharToWChar(wchar_t const *,int,wchar_t *,int)
    long const bcd2bin(unsigned char const *,short)
    long const cnv_bin(unsigned char const *,short)
    long const three_b2long(unsigned char const *)
    long const three_big2long(unsigned char const *)
    long i_cos(unsigned long)
    long i_hypot(long,long)
    long i_sin(unsigned long)
    long i_tan(unsigned long)
    short i_atan2(long,long)
    unsigned char const cnv_bin(char const *)
    unsigned long const b2dword(unsigned char const *)
    unsigned long const bcd2sa(unsigned char const *)
    unsigned long const big2dword(unsigned char const *)
    unsigned long const three_b2dword(unsigned char const *)
    unsigned long const three_big2dword(unsigned char const *)
    unsigned long GetCpuCoreNum(void)
    unsigned long i_sqrt(unsigned long)
    unsigned long NGetLastError(void)
    unsigned short const b2word(unsigned char const *)
    unsigned short const big2word(unsigned char const *)
    unsigned short i_atan(unsigned long)
    void dword2b(unsigned char *,unsigned long)
    void dword2big(unsigned char *,unsigned long)
    void encodeMelcoGPSFormat(unsigned char *,long,short)
    void NSetLastError(unsigned long)
    void NSystemError(unsigned long,char const *,unsigned long,unsigned long,unsigned long,int)
    void NSystemError(unsigned long,wchar_t const *,unsigned long,unsigned long,unsigned long,int)
    void word2b(unsigned char *,unsigned short)
    void word2big(unsigned char *,unsigned short)
    ```

## Classes

??? example "`NString` — 101 members"

    ```
    class NString & NString::operator+=(class NString const &)
    class NString & NString::operator=(class NString const &)
    class NString * NString::GetSubset(int)const
    class NString NString::Left(int)const
    class NString NString::Mid(int)const
    class NString NString::Mid(int,int)const
    class NString NString::Right(int)const
    class NStringBuffer * NString::Alloc(int)
    enum NStringType NString::GetStringType(unsigned long)const
    int NString::Add(unsigned long,char const *)
    int NString::Add(unsigned long,char const *,int)
    int NString::Compare(unsigned long,class NString const &)const
    int NString::Compare(unsigned long,class NString const &,int)const
    int NString::Compare(unsigned long,class NString const &,int,int)const
    int NString::ConvertOneAlphabetToZenkaku(int,wchar_t *,int)
    int NString::ConvertOneKanaToHankaku(int,wchar_t *,int)
    int NString::ConvertOneKanaToZenkaku(int,int,wchar_t *,int,int)
    int NString::ConvertToHankaku(wchar_t const *,wchar_t *)
    int NString::ConvertToHiragana(wchar_t const *,wchar_t *)
    int NString::ConvertToKatakana(wchar_t const *,wchar_t *)
    int NString::ConvertToZenkaku(wchar_t const *,wchar_t *)
    int NString::Find(wchar_t const *,int)const
    int NString::FindWhiteSpace(int)const
    int NString::GetCharLen(wchar_t const *)const
    int NString::GetCharLength(int)const
    int NString::GetEUCJ(char *,int)const
    int NString::GetJIS(char *,int)const
    int NString::GetLength(void)const
    int NString::GetString(char *,int)const
    int NString::GetString(unsigned long,char *,int)const
    int NString::GetString(wchar_t *,int)const
    int NString::GetStringLength(wchar_t const *,int)const
    int NString::GetUTF8(char *,int)const
    int NString::IsDigit(wchar_t)const
    int NString::IsNullBuffer(void)const
    int NString::operator!=(class NString const &)const
    int NString::operator==(class NString const &)const
    int NString::Replace(wchar_t const *,wchar_t const *)
    int NString::Search(class NString const &,unsigned long,enum NStringSearchHitPattern *)const
    int NString::Set(unsigned long,char const *)
    int NString::Set(unsigned long,char const *,int)
    int NString::SetWithExCharTable(unsigned long,char const *,int,unsigned long)
    int NString::SetWithExCharTable(unsigned long,char const *,unsigned long)
    int NString::TrimAtCtrlChar(void)
    NString::NString(char const *)
    NString::NString(char const *,int)
    NString::NString(class NString const &)
    NString::NString(int)
    NString::NString(void)
    NString::NString(wchar_t const *)
    NString::NString(wchar_t const *,int)
    NString::operator wchar_t const *(void)const
    static void NString::PrivateHeapCreate(void)
    static void NString::PrivateHeapDestroy(void)
    unsigned long NString::GetLocaleID(void)const
    virtual class NString * NString::Clone(void)
    virtual NString::~NString(void)
    void NString::Add(char const *)
    void NString::Add(char const *,int)
    void NString::Add(wchar_t const *)
    void NString::Add(wchar_t const *,int)
    void NString::Copy(class NString const *)
    void NString::Format(char const *,...)
    void NString::Format(wchar_t const *,...)
    void NString::FormatInternal(wchar_t const *,char *)
    void NString::Free(class NStringBuffer *)
    void NString::IndependentBuffer(int,int)
    void NString::MakeHankaku(void)
    void NString::MakeHiragana(void)
    void NString::MakeKatakana(void)
    void NString::MakeLower(void)
    void NString::MakeUpper(void)
    void NString::MakeZenkaku(void)
    void NString::MapString(unsigned long)
    void NString::RecalcLength(int)
    void NString::RecalcLength(void)
    void NString::Release(void)
    void NString::ReleaseBuffer(void)
    void NString::ReplaceBuffer(class NStringBuffer *)
    void NString::Set(char const *)
    void NString::Set(char const *,int)
    void NString::Set(wchar_t const *)
    void NString::Set(wchar_t const *,int)
    void NString::SetEUCJ(char const *)
    void NString::SetEUCJ(char const *,int)
    void NString::SetJIS(char const *)
    void NString::SetJIS(char const *,int)
    void NString::SetUTF8(char const *)
    void NString::SetUTF8(char const *,int)
    void NString::SetWithExCharTable(char const *,int,unsigned long)
    void NString::SetWithExCharTable(char const *,unsigned long)
    void NString::TakeLeft(int)
    void NString::TakeMid(int)
    void NString::TakeMid(int,int)
    void NString::TakeRight(int)
    void NString::TrimLeft(void)
    void NString::TrimRight(void)
    wchar_t * NString::GetBuffer(int)
    wchar_t const * NString::GetNextChar(wchar_t const *)const
    wchar_t const * NString::GetString(void)const
    wchar_t NString::operator[](int)const
    ```

??? example "`NTime` — 44 members"

    ```
    __int64 NTime::MakeCmsec(void)const
    class NTime & NTime::operator+=(class NTimeSpan const &)
    class NTime & NTime::operator-=(class NTimeSpan const &)
    class NTime & NTime::operator=(class NTime const &)
    int NTime::CalcTopDays(int)const
    int NTime::GetDay(void)const
    int NTime::GetDayOfWeek(void)const
    int NTime::GetHour(void)const
    int NTime::GetMilliSeconds(void)const
    int NTime::GetMinute(void)const
    int NTime::GetMonth(void)const
    int NTime::GetNthWeekOfMonth(int)const
    int NTime::GetSecond(void)const
    int NTime::GetYear(void)const
    int NTime::IsGPSValidTimeDate(void)const
    int NTime::IsInclude(class NTime &,class NTime &,int,int)const
    int NTime::IsLastWeekOfMonth(int)const
    int NTime::IsReapyear(int)const
    int NTime::IsReapyear(void)const
    int NTime::IsValidDate(void)const
    int NTime::IsValidTime(void)const
    int NTime::IsValidTimeDate(void)const
    int NTime::operator!=(class NTime const &)const
    int NTime::operator<(class NTime const &)const
    int NTime::operator<=(class NTime const &)const
    int NTime::operator==(class NTime const &)const
    int NTime::operator>(class NTime const &)const
    int NTime::operator>=(class NTime const &)const
    NTime::NTime(class NTime const &)
    NTime::NTime(int,int,int,int,int,int,int)
    NTime::NTime(void)
    static unsigned long NTime::GetTickCount(void)
    virtual NTime::~NTime(void)
    virtual void NTime::DecodeCmsec(__int64)
    void NTime::ConvertLSTToUTC(void)
    void NTime::ConvertUTCToLST(void)
    void NTime::Get(struct _SYSTEMTIME *)const
    void NTime::GetLocalTime(void)
    void NTime::GetSystemTime(void)
    void NTime::Set(int,int,int,int,int,int,int)
    void NTime::Set(struct _SYSTEMTIME const &)
    void NTime::SetDate(int,int,int)
    void NTime::SetDateByDayOfWeek(int,int,int,int)
    void NTime::SetTime(int,int,int,int)
    ```

??? example "`NThread` — 28 members"

    ```
    class NThread & NThread::operator=(class NThread const &)
    int NThread::CheckQuit(void)
    int NThread::GetPriorityExt(void)
    int NThread::IsAlive(void)
    int NThread::Join(unsigned long)
    int NThread::SetPriorityExt(int)
    int NThread::SetPriorityHigh(void)
    int NThread::SetPriorityLow(void)
    int NThread::SetPriorityNormal(void)
    int NThread::StopThread(unsigned long)
    int NThread::Terminate(void)
    int NThread::Wait(unsigned long)
    NThread::NThread(class NThread const &)
    NThread::NThread(void)
    static void NThread::ThreadProc(void *)
    unsigned long NThread::GetThreadID(void)
    virtual int NThread::RequestSanity(void)
    virtual NThread::~NThread(void)
    virtual void NThread::Run(void)
    void NThread::DispatchWindowMessages(void)
    void NThread::ExecRun(void)
    void NThread::Notify(void)
    void NThread::RegisterSanityCheck(unsigned short)
    void NThread::ReplySanity(void)
    void NThread::Reset(void)
    void NThread::StartThread(wchar_t const *)
    void NThread::UnregisterSanityCheck(void)
    wchar_t const * NThread::GetName(void)
    ```

??? example "`NLogFile` — 27 members"

    ```
    class NLogFile & NLogFile::operator=(class NLogFile const &)
    int NLogFile::CreateLogFileHandle(wchar_t *,unsigned long)
    int NLogFile::GetDiagStatus(unsigned long,unsigned long *)
    int NLogFile::GetDriverVersion(unsigned long,wchar_t *,unsigned long)
    int NLogFile::GetHwVersion(unsigned long,wchar_t *,unsigned long)
    int NLogFile::StrCopy(wchar_t *,unsigned int,wchar_t *)
    NLogFile::NLogFile(class NLogFile const &)
    NLogFile::NLogFile(void)
    virtual class NLogInf * NLogFile::SyncInit(wchar_t const *)
    virtual int NLogFile::Close(void)
    virtual int NLogFile::CreateLogFileHandle(wchar_t const *)
    virtual int NLogFile::DeleteFileW(wchar_t *)
    virtual int NLogFile::Initialize(unsigned long)
    virtual int NLogFile::IsOpen(void)
    virtual int NLogFile::MakeProperFileName(wchar_t *,wchar_t *,wchar_t *)
    virtual int NLogFile::Open(wchar_t *,unsigned long,unsigned long)
    virtual int NLogFile::Printf(char const *)
    virtual int NLogFile::Printf(wchar_t const *)
    virtual int NLogFile::Read(void *,unsigned long)
    virtual int NLogFile::Seek(unsigned long)
    virtual int NLogFile::SetFileSize(unsigned long)
    virtual int NLogFile::Write(void *,unsigned long)
    virtual NLogFile::~NLogFile(void)
    virtual unsigned long NLogFile::GetSize(void)
    virtual void NLogFile::SyncEnd(void)
    virtual void NLogFile::SyncStart(void)
    wchar_t * NLogFile::GetFileNamePos(wchar_t *)
    ```

??? example "`NBinaryQueue` — 25 members"

    ```
    class NBinaryQueue & NBinaryQueue::operator=(class NBinaryQueue const &)
    int NBinaryQueue::GetFreeSize(void)
    int NBinaryQueue::GetSize(void)
    int NBinaryQueue::GetUsedSize(void)
    int NBinaryQueue::IsEmpty(void)
    int NBinaryQueue::IsFull(void)
    int NBinaryQueue::Pop(void *,int)
    int NBinaryQueue::PopBYTE(unsigned char *)
    int NBinaryQueue::PopDWORD(unsigned long *)
    int NBinaryQueue::PopString(class NString *)
    int NBinaryQueue::PopWORD(unsigned short *)
    int NBinaryQueue::Push(void const *,int)
    int NBinaryQueue::PushBYTE(unsigned char)
    int NBinaryQueue::PushDWORD(unsigned long)
    int NBinaryQueue::PushString(char const *)
    int NBinaryQueue::PushString(wchar_t const *)
    int NBinaryQueue::PushWORD(unsigned short)
    NBinaryQueue::NBinaryQueue(class NBinaryQueue const &)
    NBinaryQueue::NBinaryQueue(int)
    NBinaryQueue::NBinaryQueue(void)
    unsigned char NBinaryQueue::PopBYTE(void)
    unsigned long NBinaryQueue::PopDWORD(void)
    unsigned short NBinaryQueue::PopWORD(void)
    virtual NBinaryQueue::~NBinaryQueue(void)
    void NBinaryQueue::Clear(void)
    ```

??? example "`NAbstractFile` — 23 members"

    ```
    class NAbstractFile & NAbstractFile::operator=(class NAbstractFile const &)
    NAbstractFile::NAbstractFile(class NAbstractFile const &)
    NAbstractFile::NAbstractFile(void)
    virtual char * NAbstractFile::Gets(char *,int)
    virtual class NAbstractFile * NAbstractFile::Clone(void)
    virtual int NAbstractFile::CloseFile(void)
    virtual int NAbstractFile::CreateFileW(char const *,char *)
    virtual int NAbstractFile::CreateFileW(wchar_t const *,char *)
    virtual int NAbstractFile::Delete(char const *)
    virtual int NAbstractFile::Delete(wchar_t const *)
    virtual int NAbstractFile::Flush(void)
    virtual int NAbstractFile::IsOpen(void)
    virtual int NAbstractFile::OpenFile(char const *,char *)
    virtual int NAbstractFile::OpenFile(wchar_t const *,char *)
    virtual int NAbstractFile::Read(void *,long,long)
    virtual int NAbstractFile::Seek(long,long)
    virtual int NAbstractFile::Write(void *,long,long)
    virtual int NAbstractFile::WriteExt(void *,long,long,unsigned long)
    virtual long NAbstractFile::GetFileSize(char const *)
    virtual long NAbstractFile::GetFileSize(wchar_t const *)
    virtual NAbstractFile::~NAbstractFile(void)
    virtual unsigned long NAbstractFile::GetFileSize(void)
    virtual wchar_t * NAbstractFile::Gets(wchar_t *,int)
    ```

??? example "`NAstronomy` — 23 members"

    ```
    class NAstronomy & NAstronomy::operator=(class NAstronomy const &)
    double NAstronomy::CalcBeta(double)
    double NAstronomy::CalcBetaS(double)
    double NAstronomy::CalcEpsilon(double)
    double NAstronomy::CalcLambda(double)
    double NAstronomy::CalcLambdaS(double)
    double NAstronomy::Calcmjd(int,int,int)
    double NAstronomy::CalcMoonPhase(double)
    double NAstronomy::CalcPi(double)
    double NAstronomy::CalcRS(double)
    double NAstronomy::JD(double,double,double,double,double,double,int,double)
    int NAstronomy::GetPosition(unsigned long,class NHeavenly &)
    int NAstronomy::PositionCalculation(void)
    int NAstronomy::SetLonLat(class NLonLat const &)
    int NAstronomy::SetTime(class NTime const &)
    NAstronomy::NAstronomy(class NAstronomy const &)
    NAstronomy::NAstronomy(void)
    virtual NAstronomy::~NAstronomy(void)
    void NAstronomy::CalcRize(int,double,double,double,double)
    void NAstronomy::Calendar(double,int *,int *,int *,int *,int *,int *,int,double)
    void NAstronomy::DispRize(int,int,int,int,class NHeavenly *)
    void NAstronomy::Lambda2Alfa(double,double,double)
    void NAstronomy::Sun2Earth(double,double,double,double,double)
    ```

??? example "`NList` — 22 members"

    ```
    class NList & NList::operator=(class NList const &)
    int NList::Add(void const *,void const *)
    int NList::HasData(void)const
    int NList::Insert(void const *,void const *)
    int NList::InsertPos(void const *,unsigned long)
    int NList::Push(void const *)
    long NList::GetElementSize(void)const
    long NList::Length(void)const
    NList::NList(class NList const &)
    NList::NList(void)
    virtual class NListCell * NList::CreateCell(void)
    virtual NList::~NList(void)
    void * NList::GetLast(void)const
    void * NList::Nth(long)const
    void * NList::Pop(void)
    void * NList::RemoveLast(void)
    void NList::Clear(void)
    void NList::DeleteData(void)
    void NList::MoveToBottom(class NListCell *)
    void NList::MoveToTop(class NListCell *)
    void NList::Remove(class NListCell *)
    void NList::Remove(void const *)
    ```

??? example "`NThreadInfoAccess` — 22 members"

    ```
    int NThreadInfoAccess::CheckUpdatedAll(void)
    int NThreadInfoAccess::ClearAllUpdateFlag(void)
    int NThreadInfoAccess::GetAllThreadInfo(class NThreadInfoLimited *,unsigned long *,class NProcMemInfo *,unsigned long *)
    int NThreadInfoAccess::GetIdleThreadInfo(void * *,unsigned long)
    int NThreadInfoAccess::GetProcRegistNum(unsigned long)
    int NThreadInfoAccess::GetRegisteredThreadNum(void)
    int NThreadInfoAccess::GetThreadInfo(int,class NThreadInfo *)
    int NThreadInfoAccess::GetThreadInfo(int,unsigned long *,unsigned long *,unsigned long *)
    int NThreadInfoAccess::GetThreadInfoWithoutSync(int,unsigned long *,unsigned long *,unsigned long *)
    int NThreadInfoAccess::SetIdleThreadInfo(void *,unsigned long)
    int NThreadInfoAccess::SetProcMemInfo(unsigned long,wchar_t const *)
    int NThreadInfoAccess::SetThreadInfo(unsigned long,unsigned long,unsigned long,wchar_t const *)
    int NThreadInfoAccess::SynchronizeStart(void)
    int NThreadInfoAccess::UpdateProcMemInfo(int,class NProcMemInfo const &)
    int NThreadInfoAccess::UpdateThreadTime(int,unsigned long,unsigned long)
    int NThreadInfoAccess::UpdateThreadTimeWithoutSync(int,unsigned long,unsigned long)
    NThreadInfoAccess::NThreadInfoAccess(void)
    virtual NThreadInfoAccess::~NThreadInfoAccess(void)
    void NThreadInfoAccess::ClearAllProcRelatedInfo(unsigned long)
    void NThreadInfoAccess::ClearProcMemInfo(int)
    void NThreadInfoAccess::ClearThreadInfo(int)
    void NThreadInfoAccess::SynchronizeEnd(void)
    ```

??? example "`NTimeSpan` — 22 members"

    ```
    __int64 NTimeSpan::MakeCmsec(void)const
    class NTimeSpan & NTimeSpan::operator+=(class NTimeSpan const &)
    class NTimeSpan & NTimeSpan::operator-=(class NTimeSpan const &)
    class NTimeSpan & NTimeSpan::operator=(class NTimeSpan const &)
    int NTimeSpan::GetDay(void)const
    int NTimeSpan::GetHour(void)const
    int NTimeSpan::GetMilliSeconds(void)const
    int NTimeSpan::GetMinute(void)const
    int NTimeSpan::GetSecond(void)const
    int NTimeSpan::operator!=(class NTimeSpan const &)const
    int NTimeSpan::operator<(class NTimeSpan const &)const
    int NTimeSpan::operator<=(class NTimeSpan const &)const
    int NTimeSpan::operator==(class NTimeSpan const &)const
    int NTimeSpan::operator>(class NTimeSpan const &)const
    int NTimeSpan::operator>=(class NTimeSpan const &)const
    NTimeSpan::NTimeSpan(class NTimeSpan const &)
    NTimeSpan::NTimeSpan(int,int,int,int,int)
    NTimeSpan::NTimeSpan(void)
    NTimeSpan::~NTimeSpan(void)
    virtual int NTimeSpan::DecodeCsec(void)
    void NTimeSpan::MakeCsec(void)
    void NTimeSpan::Set(int,int,int,int,int)
    ```

??? example "`NThreadSystem` — 20 members"

    ```
    class NThreadSystem & NThreadSystem::operator=(class NThreadSystem const &)
    int NThreadSystem::GetThreadTableInfo(wchar_t const *,unsigned long *,unsigned long *)
    int NThreadSystem::RegisterThread(wchar_t const *,void *,unsigned long)
    NThreadSystem::NThreadSystem(class NThreadSystem const &)
    NThreadSystem::NThreadSystem(void)
    virtual NThreadSystem::~NThreadSystem(void)
    void NThreadSystem::CreateThreadInfoAccess(void)
    void NThreadSystem::RegisterSanityCheck(class NThread *,unsigned short)
    void NThreadSystem::ReplySanity(class NThread *)
    void NThreadSystem::ResumeSanityCheck(void)
    void NThreadSystem::SetLocalThreadTable(class NTHREAD_TBL const *)
    void NThreadSystem::SetMainThreadPriority(int)
    void NThreadSystem::StartSanityCheck(int)
    void NThreadSystem::StartSanityCheck(int,int)
    void NThreadSystem::StartThreadPerformanceCheck(void)
    void NThreadSystem::StopSanityCheck(void)
    void NThreadSystem::StopThreadPerformanceCheck(void)
    void NThreadSystem::SuspendSanityCheck(void)
    void NThreadSystem::UnregisterSanityCheck(class NThread *)
    void NThreadSystem::UnregisterThread(int)
    ```

??? example "`NProcessManager` — 19 members"

    ```
    class NProcessManager & NProcessManager::operator=(class NProcessManager const &)
    int NProcessManager::GetCurrentProcessName(char *,unsigned long)
    int NProcessManager::GetCurrentProcessName(wchar_t *,unsigned long)
    int NProcessManager::GetCurrentProcessNameInternal(wchar_t *,unsigned long)
    int NProcessManager::GetMainThreadIdByProcId(unsigned long,unsigned long *)
    int NProcessManager::GetProcessIDByName(wchar_t const *,unsigned long *)
    int NProcessManager::GetProcessNamebyID(unsigned long,wchar_t *,unsigned long)
    int NProcessManager::IsAlive(unsigned long)
    int NProcessManager::IsRegisteredProcess(unsigned long)
    int NProcessManager::IsRegisteredProcess(wchar_t const *)
    int NProcessManager::RegisterCurrentProcess(void)
    int NProcessManager::UnregisterCurrentProcess(void)
    int NProcessManager::UnregisterProcess(unsigned long)
    NProcessManager::NProcessManager(class NProcessManager const &)
    NProcessManager::NProcessManager(int)
    unsigned long NProcessManager::GetCurrentProcessID(void)
    unsigned long NProcessManager::GetCurrentThreadID(void)
    virtual NProcessManager::~NProcessManager(void)
    void NProcessManager::`default constructor closure'(void)
    ```

??? example "`NFList` — 18 members"

    ```
    class NFList & NFList::operator=(class NFList const &)
    class NFListCell * NFList::GetFirst(void)
    class NFListCell * NFList::GetLast(void)
    class NFListCell * NFList::Nth(int)
    class NFListCell * NFList::Pop(void)
    class NFListCell * NFList::RemoveLast(void)
    int NFList::Add(class NFListCell *,class NFListCell *)
    int NFList::GetElementSize(void)
    int NFList::Insert(class NFListCell *,class NFListCell *)
    int NFList::Push(class NFListCell *)
    NFList::NFList(class NFList const &)
    NFList::NFList(void)
    virtual NFList::~NFList(void)
    void NFList::Clear(void)
    void NFList::DeleteData(void)
    void NFList::MoveToBottom(class NFListCell *)
    void NFList::MoveToTop(class NFListCell *)
    void NFList::Remove(class NFListCell *)
    ```

??? example "`NTimeHoliday` — 18 members"

    ```
    class NTimeHoliday & NTimeHoliday::operator=(class NTimeHoliday const &)
    int NTimeHoliday::GetAutumnalEquinox(int)
    int NTimeHoliday::GetVernalEquinox(int)
    int NTimeHoliday::IsHoliday(void)
    int NTimeHoliday::MakeDenmarkHoliday(int)
    int NTimeHoliday::MakeGermanyHoliday(int)
    int NTimeHoliday::MakeHolidayList(int,unsigned long)
    int NTimeHoliday::MakeJapanHoliday(int)
    int NTimeHoliday::MakeSwedenHoliday(int)
    int NTimeHoliday::SelectHolidayList(unsigned long)
    NTimeHoliday::NTimeHoliday(class NTime const &,unsigned long)
    NTimeHoliday::NTimeHoliday(class NTimeHoliday const &)
    NTimeHoliday::NTimeHoliday(int,int,int,int,int,int,int,unsigned long)
    NTimeHoliday::NTimeHoliday(int,int,int,unsigned long)
    NTimeHoliday::NTimeHoliday(void)
    unsigned long NTimeHoliday::GetFestivalId(void)
    unsigned long NTimeHoliday::GetHolidayListKind(void)
    virtual NTimeHoliday::~NTimeHoliday(void)
    ```

??? example "`NCyclicLogFile` — 17 members"

    ```
    class NCyclicLogFile & NCyclicLogFile::operator=(class NCyclicLogFile const &)
    int NCyclicLogFile::SetRoundFlg(void)
    int NCyclicLogFile::SetWriteAddress(void)
    NCyclicLogFile::NCyclicLogFile(class NCyclicLogFile const &)
    NCyclicLogFile::NCyclicLogFile(void)
    virtual int NCyclicLogFile::Indent(unsigned char)
    virtual int NCyclicLogFile::Open(wchar_t *,unsigned long,unsigned long)
    virtual int NCyclicLogFile::Printf(char const *)
    virtual int NCyclicLogFile::Printf(wchar_t const *)
    virtual int NCyclicLogFile::ReadLog(void *,unsigned long,unsigned long *,unsigned long *,unsigned short *,int)
    virtual int NCyclicLogFile::ReadLogHeader(void)
    virtual int NCyclicLogFile::Reset(void)
    virtual int NCyclicLogFile::Seek(unsigned long)
    virtual int NCyclicLogFile::SetFileSize(unsigned long)
    virtual int NCyclicLogFile::Write(void *,unsigned long)
    virtual int NCyclicLogFile::Write(void *,unsigned short,unsigned long)
    virtual NCyclicLogFile::~NCyclicLogFile(void)
    ```

??? example "`NDevice` — 17 members"

    ```
    class NDevice & NDevice::operator=(class NDevice const &)
    NDevice::NDevice(class NDevice const &)
    NDevice::NDevice(void)
    virtual int NDevice::Close(void)
    virtual int NDevice::Flush(void)
    virtual int NDevice::IOControl(unsigned long,void *,unsigned long)
    virtual int NDevice::IOControl(unsigned long,void *,unsigned long,void *,unsigned long)
    virtual int NDevice::IOControl(unsigned long,void *,unsigned long,void *,unsigned long,unsigned long *)
    virtual int NDevice::IsOpen(void)
    virtual int NDevice::Open(wchar_t const *)
    virtual int NDevice::Read(unsigned char *,unsigned long)
    virtual int NDevice::Read(void *,unsigned long,unsigned long *)
    virtual int NDevice::SetPointer(long)
    virtual int NDevice::Write(unsigned char *,unsigned long)
    virtual int NDevice::Write(void const *,unsigned long,unsigned long *)
    virtual NDevice::~NDevice(void)
    virtual unsigned long NDevice::SetPointer(long,long *,unsigned long)
    ```

??? example "`NECCCode` — 17 members"

    ```
    class NECCCode & NECCCode::operator=(class NECCCode const &)
    int NECCCode::IsCheckSum(unsigned char const *,unsigned long,unsigned char)
    int NECCCode::IsCheckSum(unsigned long const *,unsigned long,unsigned long)
    int NECCCode::IsCheckSum(unsigned short const *,unsigned long,unsigned short)
    int NECCCode::IsInvCheckSum(unsigned char const *,unsigned long,unsigned char)
    int NECCCode::IsInvCheckSum(unsigned long const *,unsigned long,unsigned long)
    int NECCCode::IsInvCheckSum(unsigned short const *,unsigned long,unsigned short)
    NECCCode::NECCCode(class NECCCode const &)
    NECCCode::NECCCode(void)
    unsigned char NECCCode::MakeCheckSum(unsigned char const *,unsigned long)
    unsigned char NECCCode::MakeInvCheckSum(unsigned char const *,unsigned long)
    unsigned long NECCCode::MakeCheckSum(unsigned long const *,unsigned long)
    unsigned long NECCCode::MakeInvCheckSum(unsigned long const *,unsigned long)
    unsigned long NECCCode::MakeInvCheckSumForLoader(unsigned char const *,unsigned long)
    unsigned short NECCCode::MakeCheckSum(unsigned short const *,unsigned long)
    unsigned short NECCCode::MakeInvCheckSum(unsigned short const *,unsigned long)
    virtual NECCCode::~NECCCode(void)
    ```

??? example "`NLonLat` — 17 members"

    ```
    class NLonLat & NLonLat::operator=(class NLonLat const &)
    int NLonLat::IsValid(void)const
    long NLonLat::GetDegree(class NLonLat &)const
    long NLonLat::GetLat(void)const
    long NLonLat::GetLon(void)const
    NLonLat::NLonLat(class NLonLat const &)
    NLonLat::NLonLat(void)
    unsigned long NLonLat::CalcDistanceByMeter(class NLonLat &)const
    unsigned long NLonLat::GetLengthPerLat(void)const
    unsigned long NLonLat::GetLengthPerLon(void)const
    virtual NLonLat::~NLonLat(void)
    void NLonLat::Move(long,long)
    void NLonLat::MoveByMeter(long,long)
    void NLonLat::Set(class NLonLat const &)
    void NLonLat::Set(long,long)
    void NLonLat::SetLat(long)
    void NLonLat::SetLon(long)
    ```

??? example "`NStack` — 17 members"

    ```
    class NStack & NStack::operator=(class NStack const &)
    int NStack::Add(void const *)
    int NStack::empty(void)const
    int NStack::full(void)const
    int NStack::Push(void const *)
    long NStack::GetBufferSize(void)const
    long NStack::GetElementSize(void)const
    long NStack::Length(void)const
    NStack::NStack(class NStack const &)
    NStack::NStack(long)
    NStack::NStack(void)
    virtual NStack::~NStack(void)
    void * * NStack::GetBufferPointer(void)const
    void * NStack::Nth(long)const
    void * NStack::Pop(void)
    void NStack::Clear(void)
    void NStack::DeleteData(void)
    ```

??? example "`NBufferSerialize` — 16 members"

    ```
    class NBufferSerialize & NBufferSerialize::operator=(class NBufferSerialize const &)
    NBufferSerialize::NBufferSerialize(class NBufferSerialize const &)
    NBufferSerialize::NBufferSerialize(void *,unsigned long)
    unsigned char * NBufferSerialize::GetBuffer(void)const
    unsigned long NBufferSerialize::GetBufferSize(void)const
    unsigned long NBufferSerialize::GetRemainBufferSize(void)const
    virtual NBufferSerialize::~NBufferSerialize(void)
    void NBufferSerialize::Push(char)
    void NBufferSerialize::Push(int)
    void NBufferSerialize::Push(long)
    void NBufferSerialize::Push(short)
    void NBufferSerialize::Push(unsigned char)
    void NBufferSerialize::Push(unsigned int)
    void NBufferSerialize::Push(unsigned long)
    void NBufferSerialize::Push(unsigned short)
    void NBufferSerialize::Push(void const *,unsigned long)
    ```

??? example "`NLogInf` — 16 members"

    ```
    class NLogInf & NLogInf::operator=(class NLogInf const &)
    NLogInf::NLogInf(class NLogInf const &)
    NLogInf::NLogInf(void)
    virtual int NLogInf::initLogfileInfoShrMem(void)
    virtual int NLogInf::ReadLogFileInfo(wchar_t const *)
    virtual NLogInf::~NLogInf(void)
    virtual unsigned char NLogInf::GetNewFile(void)
    virtual unsigned char NLogInf::GetUpdIdx(void)
    virtual unsigned long NLogInf::GetNowPosition(void)
    virtual unsigned long NLogInf::GetTailAddr(void)
    virtual unsigned long NLogInf::GetWriteAddr(unsigned char)
    virtual void NLogInf::SetNewFile(unsigned char)
    virtual void NLogInf::SetNowPosition(unsigned long)
    virtual void NLogInf::SetTailAddr(unsigned long)
    virtual void NLogInf::SetUpdIdx(unsigned char)
    virtual void NLogInf::SetWriteAddr(unsigned char,unsigned long)
    ```

??? example "`NProcLogFileInf` — 16 members"

    ```
    class NProcLogFileInf & NProcLogFileInf::operator=(class NProcLogFileInf const &)
    NProcLogFileInf::NProcLogFileInf(class NProcLogFileInf const &)
    NProcLogFileInf::NProcLogFileInf(void)
    virtual int NProcLogFileInf::initLogfileInfoShrMem(void)
    virtual int NProcLogFileInf::ReadLogFileInfo(wchar_t const *)
    virtual NProcLogFileInf::~NProcLogFileInf(void)
    virtual unsigned char NProcLogFileInf::GetNewFile(void)
    virtual unsigned char NProcLogFileInf::GetUpdIdx(void)
    virtual unsigned long NProcLogFileInf::GetNowPosition(void)
    virtual unsigned long NProcLogFileInf::GetTailAddr(void)
    virtual unsigned long NProcLogFileInf::GetWriteAddr(unsigned char)
    virtual void NProcLogFileInf::SetNewFile(unsigned char)
    virtual void NProcLogFileInf::SetNowPosition(unsigned long)
    virtual void NProcLogFileInf::SetTailAddr(unsigned long)
    virtual void NProcLogFileInf::SetUpdIdx(unsigned char)
    virtual void NProcLogFileInf::SetWriteAddr(unsigned char,unsigned long)
    ```

??? example "`NProcSharedMemory` — 16 members"

    ```
    class NProcSharedMemory & NProcSharedMemory::operator=(class NProcSharedMemory const &)
    long NProcSharedMemory::GetSize(void)const
    NProcSharedMemory::NProcSharedMemory(class NProcSharedMemory const &)
    NProcSharedMemory::NProcSharedMemory(void)
    NProcSharedMemory::NProcSharedMemory(wchar_t const *,long,int)
    static unsigned long NProcSharedMemory::GetTotalSharedMemCount(void)
    static unsigned long NProcSharedMemory::GetTotalSharedMemSize(void)
    unsigned char * NProcSharedMemory::GetAddress(void)const
    virtual int NProcSharedMemory::AllocInternal(wchar_t const *,long)
    virtual NProcSharedMemory::~NProcSharedMemory(void)
    virtual unsigned char * NProcSharedMemory::Alloc(wchar_t const *,long)
    virtual unsigned char * NProcSharedMemory::CAlloc(wchar_t const *,long)
    virtual unsigned char * NProcSharedMemory::Open(wchar_t const *)
    virtual void NProcSharedMemory::Close(void)
    virtual void NProcSharedMemory::Free(void)
    void NProcSharedMemory::FreeMemory(void)
    ```

??? example "`NQueue` — 16 members"

    ```
    class NQueue & NQueue::operator=(class NQueue const &)
    int NQueue::empty(void)const
    int NQueue::full(void)const
    int NQueue::Push(void const *)
    long NQueue::GetBufferSize(void)const
    long NQueue::GetElementSize(void)const
    long NQueue::Length(void)const
    NQueue::NQueue(class NQueue const &)
    NQueue::NQueue(long)
    NQueue::NQueue(void)
    virtual NQueue::~NQueue(void)
    void * * NQueue::GetBufferPointer(void)const
    void * NQueue::Nth(long)const
    void * NQueue::Pop(void)
    void NQueue::Clear(void)
    void NQueue::DeleteData(void)
    ```

??? example "`NThreadSanityChecker` — 16 members"

    ```
    class NThreadSanityChecker & NThreadSanityChecker::operator=(class NThreadSanityChecker const &)
    NThreadSanityChecker::NThreadSanityChecker(class NThreadSanityChecker const &)
    NThreadSanityChecker::NThreadSanityChecker(void)
    static class NThreadSanityChecker * NThreadSanityChecker::Instance(void)
    static int NThreadSanityChecker::IsActive(void)
    static void NThreadSanityChecker::Destroy(void)
    virtual NThreadSanityChecker::~NThreadSanityChecker(void)
    virtual void NThreadSanityChecker::OnTimer(void)
    void NThreadSanityChecker::OutputThreadCallStack(void *)
    void NThreadSanityChecker::RegisterSanityCheck(class NThread *,unsigned short)
    void NThreadSanityChecker::ResumeSanityCheck(void)
    void NThreadSanityChecker::SanityReplied(class NThread *)
    void NThreadSanityChecker::StartSanityCheck(int,int)
    void NThreadSanityChecker::StopSanityCheck(void)
    void NThreadSanityChecker::SuspendSanityCheck(void)
    void NThreadSanityChecker::UnregisterSanityCheck(class NThread *)
    ```

??? example "`NThreadSanityInfoObjList` — 16 members"

    ```
    class NThreadSanityInfo * NThreadSanityInfoObjList::GetElement(long)const
    class NThreadSanityInfo * NThreadSanityInfoObjList::GetLast(void)const
    class NThreadSanityInfo * NThreadSanityInfoObjList::Nth(long)const
    class NThreadSanityInfo * NThreadSanityInfoObjList::Pop(void)
    class NThreadSanityInfo * NThreadSanityInfoObjList::RemoveLast(void)
    class NThreadSanityInfoObjList & NThreadSanityInfoObjList::operator=(class NThreadSanityInfoObjList const &)
    int NThreadSanityInfoObjList::Add(class NThreadSanityInfo const *,class NThreadSanityInfo const *)
    int NThreadSanityInfoObjList::Insert(class NThreadSanityInfo const *,class NThreadSanityInfo const *)
    int NThreadSanityInfoObjList::InsertPos(class NThreadSanityInfo const *,unsigned long)
    int NThreadSanityInfoObjList::Push(class NThreadSanityInfo const *)
    NThreadSanityInfoObjList::NThreadSanityInfoObjList(class NThreadSanityInfoObjList const &)
    NThreadSanityInfoObjList::NThreadSanityInfoObjList(void)
    virtual NThreadSanityInfoObjList::~NThreadSanityInfoObjList(void)
    void NThreadSanityInfoObjList::Clear(void)
    void NThreadSanityInfoObjList::DeleteData(void)
    void NThreadSanityInfoObjList::Remove(class NThreadSanityInfo const *)
    ```

??? example "`NBufferUnserialize` — 15 members"

    ```
    class NBufferUnserialize & NBufferUnserialize::operator=(class NBufferUnserialize const &)
    NBufferUnserialize::NBufferUnserialize(class NBufferUnserialize const &)
    NBufferUnserialize::NBufferUnserialize(void *,unsigned long)
    unsigned char * NBufferUnserialize::GetBuffer(void)const
    unsigned long NBufferUnserialize::GetBufferSize(void)const
    virtual NBufferUnserialize::~NBufferUnserialize(void)
    void NBufferUnserialize::Pop(char *)
    void NBufferUnserialize::Pop(int *)
    void NBufferUnserialize::Pop(long *)
    void NBufferUnserialize::Pop(short *)
    void NBufferUnserialize::Pop(unsigned char *)
    void NBufferUnserialize::Pop(unsigned int *)
    void NBufferUnserialize::Pop(unsigned long *)
    void NBufferUnserialize::Pop(unsigned short *)
    void NBufferUnserialize::Pop(void *,unsigned long)
    ```

??? example "`NTimerRequestList` — 15 members"

    ```
    class NTimerRequest * NTimerRequestList::GetElement(long)const
    class NTimerRequest * NTimerRequestList::GetLast(void)const
    class NTimerRequest * NTimerRequestList::Nth(long)const
    class NTimerRequest * NTimerRequestList::Pop(void)
    class NTimerRequest * NTimerRequestList::RemoveLast(void)
    class NTimerRequestList & NTimerRequestList::operator=(class NTimerRequestList const &)
    int NTimerRequestList::Add(class NTimerRequest const *,class NTimerRequest const *)
    int NTimerRequestList::Insert(class NTimerRequest const *,class NTimerRequest const *)
    int NTimerRequestList::InsertPos(class NTimerRequest const *,unsigned long)
    int NTimerRequestList::Push(class NTimerRequest const *)
    NTimerRequestList::NTimerRequestList(class NTimerRequestList const &)
    NTimerRequestList::NTimerRequestList(void)
    virtual NTimerRequestList::~NTimerRequestList(void)
    void NTimerRequestList::DeleteData(void)
    void NTimerRequestList::Remove(class NTimerRequest const *)
    ```

??? example "`NExtendedProcSharedMemory` — 14 members"

    ```
    class NExtendedProcSharedMemory & NExtendedProcSharedMemory::operator=(class NExtendedProcSharedMemory const &)
    NExtendedProcSharedMemory::NExtendedProcSharedMemory(class NExtendedProcSharedMemory const &)
    NExtendedProcSharedMemory::NExtendedProcSharedMemory(void)
    NExtendedProcSharedMemory::NExtendedProcSharedMemory(wchar_t const *,unsigned long,int)
    static int NExtendedProcSharedMemory::Initialize(void)
    static unsigned long NExtendedProcSharedMemory::GetTotalSharedMemCount(void)
    static unsigned long NExtendedProcSharedMemory::GetTotalSharedMemSize(void)
    unsigned char * NExtendedProcSharedMemory::Alloc(wchar_t const *,unsigned long,int)
    virtual NExtendedProcSharedMemory::~NExtendedProcSharedMemory(void)
    virtual unsigned char * NExtendedProcSharedMemory::Alloc(wchar_t const *,unsigned long)
    virtual unsigned char * NExtendedProcSharedMemory::CAlloc(wchar_t const *,unsigned long)
    virtual unsigned char * NExtendedProcSharedMemory::Open(wchar_t const *)
    virtual void NExtendedProcSharedMemory::Close(void)
    virtual void NExtendedProcSharedMemory::Free(void)
    ```

??? example "`NMemory` — 14 members"

    ```
    class NMemory & NMemory::operator=(class NMemory const &)
    NMemory::NMemory(class NMemory const &)
    NMemory::NMemory(unsigned long,int)
    NMemory::NMemory(void)
    static unsigned long NMemory::GetTotalLocalMemCount(void)
    static unsigned long NMemory::GetTotalLocalMemSize(void)
    static unsigned long NMemory::GetTotalSharedMemCount(void)
    static unsigned long NMemory::GetTotalSharedMemSize(void)
    unsigned char * NMemory::GetAddress(void)const
    unsigned long NMemory::GetSize(void)const
    virtual NMemory::~NMemory(void)
    virtual unsigned char * NMemory::Alloc(unsigned long)
    virtual unsigned char * NMemory::CAlloc(unsigned long)
    virtual void NMemory::Free(void)
    ```

??? example "`NProcCyclicLogFile` — 14 members"

    ```
    class NProcCyclicLogFile & NProcCyclicLogFile::operator=(class NProcCyclicLogFile const &)
    int NProcCyclicLogFile::RecoveryLogFile(wchar_t *,unsigned long)
    NProcCyclicLogFile::NProcCyclicLogFile(class NProcCyclicLogFile const &)
    NProcCyclicLogFile::NProcCyclicLogFile(void)
    virtual class NLogInf * NProcCyclicLogFile::SyncInit(wchar_t const *)
    virtual int NProcCyclicLogFile::Close(void)
    virtual int NProcCyclicLogFile::CreateLogFileHandle(wchar_t const *)
    virtual int NProcCyclicLogFile::Indent(unsigned char)
    virtual int NProcCyclicLogFile::Open(wchar_t *,unsigned long)
    virtual int NProcCyclicLogFile::Reset(void)
    virtual int NProcCyclicLogFile::Write(void *,unsigned short,unsigned long)
    virtual NProcCyclicLogFile::~NProcCyclicLogFile(void)
    virtual void NProcCyclicLogFile::SyncEnd(void)
    virtual void NProcCyclicLogFile::SyncStart(void)
    ```

??? example "`NProcFixedCyclicLogFile` — 13 members"

    ```
    class NProcFixedCyclicLogFile & NProcFixedCyclicLogFile::operator=(class NProcFixedCyclicLogFile const &)
    NProcFixedCyclicLogFile::NProcFixedCyclicLogFile(class NProcFixedCyclicLogFile const &)
    NProcFixedCyclicLogFile::NProcFixedCyclicLogFile(unsigned short)
    virtual class NLogInf * NProcFixedCyclicLogFile::SyncInit(wchar_t const *)
    virtual int NProcFixedCyclicLogFile::Close(void)
    virtual int NProcFixedCyclicLogFile::CreateLogFileHandle(wchar_t const *)
    virtual int NProcFixedCyclicLogFile::Indent(unsigned char)
    virtual int NProcFixedCyclicLogFile::Open(wchar_t *,unsigned long)
    virtual int NProcFixedCyclicLogFile::Reset(void)
    virtual int NProcFixedCyclicLogFile::Write(void *,unsigned long)
    virtual NProcFixedCyclicLogFile::~NProcFixedCyclicLogFile(void)
    virtual void NProcFixedCyclicLogFile::SyncEnd(void)
    virtual void NProcFixedCyclicLogFile::SyncStart(void)
    ```

??? example "`NTimer` — 13 members"

    ```
    class NTimer & NTimer::operator=(class NTimer const &)
    int NTimer::IsActive(void)const
    NTimer::NTimer(class NTimer const &)
    NTimer::NTimer(long,int)
    static int NTimer::IsValid(int)
    unsigned long NTimer::GetId(void)const
    virtual int NTimer::Restart(long)
    virtual int NTimer::Restart(void)
    virtual int NTimer::Start(void)
    virtual NTimer::~NTimer(void)
    virtual void NTimer::OnTimer(void)
    virtual void NTimer::Stop(void)
    void NTimer::DoAction(void)
    ```

??? example "`NTimerManager` — 13 members"

    ```
    class NTimerManager & NTimerManager::operator=(class NTimerManager const &)
    int NTimerManager::IsValid(int)
    int NTimerManager::RegisterTimer(class NTimer *)
    NTimerManager::NTimerManager(class NTimerManager const &)
    NTimerManager::NTimerManager(void)
    unsigned long NTimerManager::NextID(void)
    virtual int NTimerManager::RequestSanity(void)
    virtual NTimerManager::~NTimerManager(void)
    virtual void NTimerManager::Run(void)
    void NTimerManager::AddRequest(class NTimerRequest *)
    void NTimerManager::RemoveRequest(unsigned long)
    void NTimerManager::RemoveTimer(class NTimer *)
    void NTimerManager::SetInvalid(int)
    ```

??? example "`NTimeSystem` — 13 members"

    ```
    int NTimeSystem::GetBiasBorderDate(class NTime &,struct _TIME_ZONE_INFORMATION &,class NTime *,class NTime *)const
    int NTimeSystem::GetLocalTime(class NTime const &,class NTime *)const
    int NTimeSystem::IsDaylightTime(class NTime const &)const
    NTimeSystem::NTimeSystem(void)
    NTimeSystem::~NTimeSystem(void)
    void NTimeSystem::CheckAndSetDaylightTime(void)const
    void NTimeSystem::CheckAndSetDaylightTimeInternal(int,int)const
    void NTimeSystem::GetLocalTime(class NTime *)const
    void NTimeSystem::GetSystemTime(class NTime *)const
    void NTimeSystem::GetTimeZoneInfo(class NTimeZoneInfo *)const
    void NTimeSystem::SetLocalTime(class NTime const &)const
    void NTimeSystem::SetSystemTime(class NTime const &)const
    void NTimeSystem::SetTimeZoneInfo(class NTimeZoneInfo const &)const
    ```

??? example "`NFListIterator` — 12 members"

    ```
    class NFListCell * NFListIterator::Current(void)
    class NFListCell * NFListIterator::operator()(void)
    class NFListIterator & NFListIterator::operator=(class NFListIterator const &)
    NFListIterator::NFListIterator(class NFList const &,int)
    NFListIterator::NFListIterator(class NFListIterator const &)
    NFListIterator::NFListIterator(void)
    virtual NFListIterator::~NFListIterator(void)
    void NFListIterator::MoveCurrentToBottom(void)
    void NFListIterator::MoveCurrentToTop(void)
    void NFListIterator::RemoveCurrent(void)
    void NFListIterator::Reset(void)
    void NFListIterator::Set(class NFList const &,long)
    ```

??? example "`NListIterator` — 12 members"

    ```
    class NListIterator & NListIterator::operator=(class NListIterator const &)
    NListIterator::NListIterator(class NList const &,long)
    NListIterator::NListIterator(class NListIterator const &)
    NListIterator::NListIterator(void)
    virtual NListIterator::~NListIterator(void)
    void * NListIterator::Current(void)const
    void * NListIterator::operator()(void)
    void NListIterator::MoveCurrentToBottom(void)
    void NListIterator::MoveCurrentToTop(void)
    void NListIterator::RemoveCurrent(void)
    void NListIterator::Reset(void)
    void NListIterator::Set(class NList const &,long)
    ```

??? example "`NLogFileInf` — 12 members"

    ```
    class NLogFileInf & NLogFileInf::operator=(class NLogFileInf const &)
    NLogFileInf::NLogFileInf(class NLogFileInf const &)
    NLogFileInf::NLogFileInf(void)
    virtual NLogFileInf::~NLogFileInf(void)
    virtual unsigned char NLogFileInf::GetUpdIdx(void)
    virtual unsigned long NLogFileInf::GetNowPosition(void)
    virtual unsigned long NLogFileInf::GetTailAddr(void)
    virtual unsigned long NLogFileInf::GetWriteAddr(unsigned char)
    virtual void NLogFileInf::SetNowPosition(unsigned long)
    virtual void NLogFileInf::SetTailAddr(unsigned long)
    virtual void NLogFileInf::SetUpdIdx(unsigned char)
    virtual void NLogFileInf::SetWriteAddr(unsigned char,unsigned long)
    ```

??? example "`NProcMsgMemory` — 12 members"

    ```
    class NProcMsgMemory & NProcMsgMemory::operator=(class NProcMsgMemory const &)
    NProcMsgMemory::NProcMsgMemory(class NProcMsgMemory const &)
    NProcMsgMemory::NProcMsgMemory(void)
    unsigned char * NProcMsgMemory::Alloc(wchar_t const *,struct NProcMsgQueInfo *)
    unsigned long NProcMsgMemory::GetQueueSize(void)
    unsigned short NProcMsgMemory::GetQueueNum(void)
    virtual int NProcMsgMemory::AllocInternal(wchar_t const *,long)
    virtual NProcMsgMemory::~NProcMsgMemory(void)
    virtual unsigned char * NProcMsgMemory::Alloc(wchar_t const *,long)
    virtual void NProcMsgMemory::Close(void)
    void NProcMsgMemory::Close(int)
    void NProcMsgMemory::SetQueueNum(unsigned short)
    ```

??? example "`NProcUseCounter` — 12 members"

    ```
    class NProcUseCounter & NProcUseCounter::operator=(class NProcUseCounter const &)
    int NProcUseCounter::Create(wchar_t const *)
    int NProcUseCounter::IsUsed(void)
    int NProcUseCounter::Lock(long)
    NProcUseCounter::NProcUseCounter(class NProcUseCounter const &)
    NProcUseCounter::NProcUseCounter(void)
    NProcUseCounter::NProcUseCounter(wchar_t const *)
    virtual NProcUseCounter::~NProcUseCounter(void)
    void NProcUseCounter::Destroy(void)
    void NProcUseCounter::Unlock(void)
    void NProcUseCounter::Unuse(void)
    void NProcUseCounter::Use(void)
    ```

??? example "`NExtendedMemory` — 11 members"

    ```
    class NExtendedMemory & NExtendedMemory::operator=(class NExtendedMemory const &)
    NExtendedMemory::NExtendedMemory(class NExtendedMemory const &)
    NExtendedMemory::NExtendedMemory(unsigned long,int)
    NExtendedMemory::NExtendedMemory(void)
    static int NExtendedMemory::Initialize(void)
    static unsigned long NExtendedMemory::GetTotalSharedMemCount(void)
    static unsigned long NExtendedMemory::GetTotalSharedMemSize(void)
    virtual NExtendedMemory::~NExtendedMemory(void)
    virtual unsigned char * NExtendedMemory::Alloc(unsigned long)
    virtual unsigned char * NExtendedMemory::CAlloc(unsigned long)
    virtual void NExtendedMemory::Free(void)
    ```

??? example "`NProcess` — 11 members"

    ```
    class NProcess & NProcess::operator=(class NProcess const &)
    int NProcess::Close(void)
    int NProcess::Create(wchar_t const *,wchar_t *)
    int NProcess::Stop(void)
    int NProcess::Terminate(void)
    NProcess::NProcess(class NProcess const &)
    NProcess::NProcess(void)
    unsigned long NProcess::GetMainThreadId(void)const
    unsigned long NProcess::GetProcessId(void)const
    virtual NProcess::~NProcess(void)
    void * NProcess::GetProcessHandle(void)const
    ```

??? example "`NThreadInfoUpdater` — 11 members"

    ```
    class NThreadInfoUpdater & NThreadInfoUpdater::operator=(class NThreadInfoUpdater const &)
    NThreadInfoUpdater::NThreadInfoUpdater(class NThreadInfoUpdater const &)
    NThreadInfoUpdater::NThreadInfoUpdater(void)
    static class NThreadInfoUpdater * NThreadInfoUpdater::Instance(void)
    static void NThreadInfoUpdater::Destroy(void)
    virtual int NThreadInfoUpdater::RequestSanity(void)
    virtual NThreadInfoUpdater::~NThreadInfoUpdater(void)
    virtual void NThreadInfoUpdater::Run(void)
    void NThreadInfoUpdater::StartThreadInfoUpdate(void)
    void NThreadInfoUpdater::StopThreadInfoUpdate(void)
    void NThreadInfoUpdater::UpdateThreadInfo(int,unsigned long)
    ```

??? example "`NThreadMonitor` — 11 members"

    ```
    class NThreadMonitor & NThreadMonitor::operator=(class NThreadMonitor const &)
    int NThreadMonitor::UpdateIdleCpuTime(int *,int *,unsigned long)
    NThreadMonitor::NThreadMonitor(class NThreadMonitor const &)
    NThreadMonitor::NThreadMonitor(void)
    unsigned long NThreadMonitor::GetProcUpdateCheckRetryNum(int)
    virtual int NThreadMonitor::RequestSanity(void)
    virtual NThreadMonitor::~NThreadMonitor(void)
    virtual void NThreadMonitor::Run(void)
    void NThreadMonitor::Initialize(void)
    void NThreadMonitor::Start(unsigned long,unsigned long)
    void NThreadMonitor::Stop(void)
    ```

??? example "`NFixedMemoryManager` — 10 members"

    ```
    class NFixedMemoryManager & NFixedMemoryManager::operator=(class NFixedMemoryManager const &)
    int NFixedMemoryManager::GetMaxSize(void)const
    int NFixedMemoryManager::GetUsedSize(void)const
    NFixedMemoryManager::NFixedMemoryManager(class NFixedMemoryManager const &)
    NFixedMemoryManager::NFixedMemoryManager(int,int const *,int)
    static int NFixedMemoryManager::compare(void const *,void const *)
    virtual NFixedMemoryManager::~NFixedMemoryManager(void)
    void * NFixedMemoryManager::Alloc(long)
    void NFixedMemoryManager::DestroyOverCache(void)
    void NFixedMemoryManager::Free(void *)
    ```

??? example "`NProcBinaryQueue` — 10 members"

    ```
    class NProcBinaryQueue & NProcBinaryQueue::operator=(class NProcBinaryQueue const &)
    int NProcBinaryQueue::Create(wchar_t const *,int)
    int NProcBinaryQueue::IsValid(void)
    int NProcBinaryQueue::Open(wchar_t const *)
    NProcBinaryQueue::NProcBinaryQueue(class NProcBinaryQueue const &)
    NProcBinaryQueue::NProcBinaryQueue(void)
    virtual NProcBinaryQueue::~NProcBinaryQueue(void)
    void NProcBinaryQueue::Close(void)
    void NProcBinaryQueue::Free(void)
    void NProcBinaryQueue::FreeInternal(void)
    ```

??? example "`NProcSyncObject` — 10 members"

    ```
    class NProcSyncObject & NProcSyncObject::operator=(class NProcSyncObject const &)
    int NProcSyncObject::Create(wchar_t const *)
    int NProcSyncObject::SynchronizeStart(enum NSyncTryFlag)const
    int NProcSyncObject::SynchronizeStart(unsigned long)const
    NProcSyncObject::NProcSyncObject(class NProcSyncObject const &)
    NProcSyncObject::NProcSyncObject(void)
    NProcSyncObject::NProcSyncObject(wchar_t const *)
    virtual NProcSyncObject::~NProcSyncObject(void)
    void NProcSyncObject::Destroy(void)
    void NProcSyncObject::SynchronizeEnd(void)const
    ```

??? example "`NProcWaitObject` — 10 members"

    ```
    class NProcWaitObject & NProcWaitObject::operator=(class NProcWaitObject const &)
    int NProcWaitObject::Create(wchar_t const *,int)
    int NProcWaitObject::Wait(unsigned long)const
    NProcWaitObject::NProcWaitObject(class NProcWaitObject const &)
    NProcWaitObject::NProcWaitObject(void)
    NProcWaitObject::NProcWaitObject(wchar_t const *,int)
    virtual NProcWaitObject::~NProcWaitObject(void)
    void NProcWaitObject::Destroy(void)
    void NProcWaitObject::Notify(void)const
    void NProcWaitObject::Reset(void)const
    ```

??? example "`NSystemErrorAccess` — 10 members"

    ```
    int NSystemErrorAccess::DisablePush(void)
    int NSystemErrorAccess::EnablePush(void)
    int NSystemErrorAccess::IsEmpty(void)
    int NSystemErrorAccess::IsFull(void)
    int NSystemErrorAccess::Pop(class NSystemErrorData *)
    int NSystemErrorAccess::Push(class NSystemErrorData const *)
    NSystemErrorAccess::NSystemErrorAccess(void)
    static class NSystemErrorAccess * NSystemErrorAccess::Instance(void)
    static void NSystemErrorAccess::Destroy(void)
    virtual NSystemErrorAccess::~NSystemErrorAccess(void)
    ```

??? example "`NTimerRequest` — 10 members"

    ```
    class NTimerRequest & NTimerRequest::operator=(class NTimerRequest const &)
    int NTimerRequest::operator<(class NTimerRequest const &)const
    int NTimerRequest::operator<=(class NTimerRequest const &)const
    int NTimerRequest::operator==(class NTimerRequest const &)const
    int NTimerRequest::operator>(class NTimerRequest const &)const
    int NTimerRequest::operator>=(class NTimerRequest const &)const
    NTimerRequest::NTimerRequest(class NTimerRequest const &)
    NTimerRequest::NTimerRequest(unsigned long,unsigned long,class NTimer *)
    NTimerRequest::NTimerRequest(void)
    NTimerRequest::~NTimerRequest(void)
    ```

??? example "`NGeometric` — 9 members"

    ```
    class NGeometric & NGeometric::operator=(class NGeometric const &)
    int NGeometric::ChangeDatumITRFToTokyo(class NLonLat const *,class NLonLat *)const
    int NGeometric::ChangeDatumTokyoToITRF(class NLonLat const *,class NLonLat *)const
    int NGeometric::ChangeDatumTokyoToWGS84(class NLonLat const *,class NLonLat *)const
    int NGeometric::ChangeDatumWSG84ToTokyo(class NLonLat const *,class NLonLat *)const
    int NGeometric::DoChangeDatum(long,long,class NLonLat const *,class NLonLat *)const
    NGeometric::NGeometric(class NGeometric const &)
    NGeometric::NGeometric(void)
    virtual NGeometric::~NGeometric(void)
    ```

??? example "`NProcMsgForwarder` — 9 members"

    ```
    class NProcMsgForwarder & NProcMsgForwarder::operator=(class NProcMsgForwarder const &)
    enum NPROC_MSG_RESULT NProcMsgForwarder::SendMsg(unsigned char const *,unsigned long,unsigned short)
    int NProcMsgForwarder::Connect(wchar_t const *)
    int NProcMsgForwarder::Disconnect(int)
    int NProcMsgForwarder::Disconnect(void)
    int NProcMsgForwarder::IsConnected(void)
    NProcMsgForwarder::NProcMsgForwarder(class NProcMsgForwarder const &)
    NProcMsgForwarder::NProcMsgForwarder(void)
    virtual NProcMsgForwarder::~NProcMsgForwarder(void)
    ```

??? example "`NProcMsgQueue` — 9 members"

    ```
    class NProcMsgQueue & NProcMsgQueue::operator=(class NProcMsgQueue const &)
    enum NPROC_MSG_RESULT NProcMsgQueue::AddMsg(unsigned char const *,unsigned long)
    enum NPROC_MSG_RESULT NProcMsgQueue::GetMsg(unsigned char *,unsigned long,unsigned long *)
    int NProcMsgQueue::IsEmpty(void)
    NProcMsgQueue::NProcMsgQueue(class NProcMsgQueue const &)
    NProcMsgQueue::NProcMsgQueue(void)
    virtual NProcMsgQueue::~NProcMsgQueue(void)
    void NProcMsgQueue::Create(unsigned long *,unsigned long)
    void NProcMsgQueue::Open(unsigned long *)
    ```

??? example "`NProcMsgReceiver` — 9 members"

    ```
    class NProcMsgReceiver & NProcMsgReceiver::operator=(class NProcMsgReceiver const &)
    enum NPROC_MSG_RESULT NProcMsgReceiver::ReceiveMsg(unsigned char *,unsigned long,unsigned long *,unsigned long)
    int NProcMsgReceiver::CheckMsg(void)
    int NProcMsgReceiver::Create(wchar_t const *,unsigned long,unsigned short)
    int NProcMsgReceiver::Destroy(void)
    NProcMsgReceiver::NProcMsgReceiver(class NProcMsgReceiver const &)
    NProcMsgReceiver::NProcMsgReceiver(void)
    virtual NProcMsgReceiver::~NProcMsgReceiver(void)
    void NProcMsgReceiver::QuitReceive(void)
    ```

??? example "`NUseCounter` — 9 members"

    ```
    class NUseCounter & NUseCounter::operator=(class NUseCounter const &)
    int NUseCounter::IsUsed(void)const
    int NUseCounter::Lock(long)
    NUseCounter::NUseCounter(class NUseCounter const &)
    NUseCounter::NUseCounter(void)
    virtual NUseCounter::~NUseCounter(void)
    void NUseCounter::Unlock(void)
    void NUseCounter::Unuse(void)
    void NUseCounter::Use(void)
    ```

??? example "`NWaitObject` — 9 members"

    ```
    class NWaitObject & NWaitObject::operator=(class NWaitObject const &)
    int NWaitObject::GetInfo(void)const
    int NWaitObject::Wait(unsigned long)const
    NWaitObject::NWaitObject(class NWaitObject const &)
    NWaitObject::NWaitObject(int)
    virtual NWaitObject::~NWaitObject(void)
    void NWaitObject::`default constructor closure'(void)
    void NWaitObject::Notify(int)
    void NWaitObject::Reset(void)const
    ```

??? example "`NErrorLogFile` — 8 members"

    ```
    class NErrorLogFile & NErrorLogFile::operator=(class NErrorLogFile const &)
    NErrorLogFile::NErrorLogFile(class NErrorLogFile const &)
    NErrorLogFile::NErrorLogFile(void)
    static class NErrorLogFile * NErrorLogFile::Instance(void)
    virtual int NErrorLogFile::RecoveryLogFile(void)
    virtual int NErrorLogFile::Write(unsigned long,char const *,unsigned long,unsigned long,unsigned long,int)
    virtual int NErrorLogFile::WriteInternal(unsigned long,char const *,unsigned long,unsigned long,unsigned long,int)
    virtual NErrorLogFile::~NErrorLogFile(void)
    ```

??? example "`NFixedCyclicLogFile` — 8 members"

    ```
    class NFixedCyclicLogFile & NFixedCyclicLogFile::operator=(class NFixedCyclicLogFile const &)
    NFixedCyclicLogFile::NFixedCyclicLogFile(class NFixedCyclicLogFile const &)
    NFixedCyclicLogFile::NFixedCyclicLogFile(unsigned short)
    virtual int NFixedCyclicLogFile::Indent(unsigned char)
    virtual int NFixedCyclicLogFile::ReadLogHeader(void)
    virtual int NFixedCyclicLogFile::Reset(void)
    virtual int NFixedCyclicLogFile::Write(void *,unsigned long)
    virtual NFixedCyclicLogFile::~NFixedCyclicLogFile(void)
    ```

??? example "`NInOrderMemoryManager` — 8 members"

    ```
    class NInOrderMemoryManager & NInOrderMemoryManager::operator=(class NInOrderMemoryManager const &)
    NInOrderMemoryManager::NInOrderMemoryManager(class NInOrderMemoryManager const &)
    NInOrderMemoryManager::NInOrderMemoryManager(long)
    unsigned char * NInOrderMemoryManager::Alloc(long)
    virtual NInOrderMemoryManager::~NInOrderMemoryManager(void)
    void NInOrderMemoryManager::AddBlock(class NInOrderMemBlock *)
    void NInOrderMemoryManager::Free(void *)
    void NInOrderMemoryManager::RemoveBlock(class NInOrderMemBlock *)
    ```

??? example "`NQueueIterator` — 8 members"

    ```
    class NQueueIterator & NQueueIterator::operator=(class NQueueIterator const &)
    NQueueIterator::NQueueIterator(class NQueue const &,long)
    NQueueIterator::NQueueIterator(class NQueueIterator const &)
    NQueueIterator::NQueueIterator(void)
    virtual NQueueIterator::~NQueueIterator(void)
    void * NQueueIterator::operator()(void)
    void NQueueIterator::Reset(void)
    void NQueueIterator::Set(class NQueue const &,long)
    ```

??? example "`NStackIterator` — 8 members"

    ```
    class NStackIterator & NStackIterator::operator=(class NStackIterator const &)
    NStackIterator::NStackIterator(class NStack const &,long)
    NStackIterator::NStackIterator(class NStackIterator const &)
    NStackIterator::NStackIterator(void)
    virtual NStackIterator::~NStackIterator(void)
    void * NStackIterator::operator()(void)
    void NStackIterator::Reset(void)
    void NStackIterator::Set(class NStack const &,long)
    ```

??? example "`NThreadSanityInfo` — 8 members"

    ```
    class NThread * NThreadSanityInfo::GetThread(void)
    class NThreadSanityInfo & NThreadSanityInfo::operator=(class NThreadSanityInfo const &)
    enum NTHREAD_SANITYCHECK NThreadSanityInfo::Check(unsigned short)
    NThreadSanityInfo::NThreadSanityInfo(class NThread *,unsigned short)
    NThreadSanityInfo::NThreadSanityInfo(class NThreadSanityInfo const &)
    NThreadSanityInfo::~NThreadSanityInfo(void)
    unsigned short NThreadSanityInfo::GetInterval(void)
    void NThreadSanityInfo::SanityReplied(void)
    ```

??? example "`NSyncObject` — 7 members"

    ```
    class NSyncObject & NSyncObject::operator=(class NSyncObject const &)
    int NSyncObject::SynchronizeStart(int)
    NSyncObject::NSyncObject(class NSyncObject const &)
    NSyncObject::NSyncObject(void)
    virtual NSyncObject::~NSyncObject(void)
    void NSyncObject::SynchronizeEnd(void)
    void NSyncObject::SynchronizeStart(void)
    ```

??? example "`NThreadSanityInfoObjListIterator` — 7 members"

    ```
    class NThreadSanityInfo * NThreadSanityInfoObjListIterator::Current(void)const
    class NThreadSanityInfo * NThreadSanityInfoObjListIterator::operator()(void)
    class NThreadSanityInfoObjListIterator & NThreadSanityInfoObjListIterator::operator=(class NThreadSanityInfoObjListIterator const &)
    NThreadSanityInfoObjListIterator::NThreadSanityInfoObjListIterator(class NThreadSanityInfoObjList const &,long)
    NThreadSanityInfoObjListIterator::NThreadSanityInfoObjListIterator(class NThreadSanityInfoObjListIterator const &)
    NThreadSanityInfoObjListIterator::NThreadSanityInfoObjListIterator(void)
    virtual NThreadSanityInfoObjListIterator::~NThreadSanityInfoObjListIterator(void)
    ```

??? example "`NTimerRequestListIterator` — 7 members"

    ```
    class NTimerRequest * NTimerRequestListIterator::Current(void)const
    class NTimerRequest * NTimerRequestListIterator::operator()(void)
    class NTimerRequestListIterator & NTimerRequestListIterator::operator=(class NTimerRequestListIterator const &)
    NTimerRequestListIterator::NTimerRequestListIterator(class NTimerRequestList const &,long)
    NTimerRequestListIterator::NTimerRequestListIterator(class NTimerRequestListIterator const &)
    NTimerRequestListIterator::NTimerRequestListIterator(void)
    virtual NTimerRequestListIterator::~NTimerRequestListIterator(void)
    ```

??? example "`NLanguage` — 6 members"

    ```
    class NLanguage & NLanguage::operator=(class NLanguage const &)
    int NLanguage::operator!=(class NLanguage const &)
    int NLanguage::operator==(class NLanguage const &)
    NLanguage::NLanguage(unsigned short)
    NLanguage::NLanguage(void)
    NLanguage::~NLanguage(void)
    ```

??? example "`NListCell` — 6 members"

    ```
    class NListCell & NListCell::operator=(class NListCell const &)
    NListCell::NListCell(class NListCell const &)
    NListCell::NListCell(void)
    static void * NListCell::operator new(unsigned int)
    static void NListCell::operator delete(void *)
    virtual NListCell::~NListCell(void)
    ```

??? example "`NLocale` — 6 members"

    ```
    class NLocale & NLocale::operator=(class NLocale const &)
    static int NLocale::GetSortType(enum NLocaleSortLanguage,enum NLocaleSortType *)
    static int NLocale::SetSortType(enum NLocaleSortLanguage,enum NLocaleSortType)
    static unsigned long NLocale::GetCharacterCodeType(void)
    static unsigned long NLocale::GetCodePage(void)
    static unsigned long NLocale::SetCharacterCodeType(unsigned long)
    ```

??? example "`NLogFileInitializer` — 6 members"

    ```
    class NLogFileInitializer & NLogFileInitializer::operator=(class NLogFileInitializer const &)
    int NLogFileInitializer::Initialize(void)
    int NLogFileInitializer::InitializeForSsb(void)
    NLogFileInitializer::NLogFileInitializer(class NLogFileInitializer const &)
    NLogFileInitializer::NLogFileInitializer(void)
    NLogFileInitializer::~NLogFileInitializer(void)
    ```

??? example "`NStandardLibInitializer` — 6 members"

    ```
    class NStandardLibInitializer & NStandardLibInitializer::operator=(class NStandardLibInitializer const &)
    int NStandardLibInitializer::Initialize(void)
    int NStandardLibInitializer::InitializeForSsb(void)
    NStandardLibInitializer::NStandardLibInitializer(class NStandardLibInitializer const &)
    NStandardLibInitializer::NStandardLibInitializer(void)
    NStandardLibInitializer::~NStandardLibInitializer(void)
    ```

??? example "`NAppInstance` — 5 members"

    ```
    class NAppInstance & NAppInstance::operator=(class NAppInstance const &)
    NAppInstance::NAppInstance(void)
    NAppInstance::~NAppInstance(void)
    static struct HINSTANCE__ * NAppInstance::GetHandle(void)
    static void NAppInstance::SetHandle(struct HINSTANCE__ *)
    ```

??? example "`NObjectExt1` — 5 members"

    ```
    class NObjectExt1 & NObjectExt1::operator=(class NObjectExt1 const &)
    static void * NObjectExt1::operator new(unsigned int)
    static void * NObjectExt1::operator new[](unsigned int)
    static void NObjectExt1::operator delete(void *)
    static void NObjectExt1::operator delete[](void *)
    ```

??? example "`NObjectExt2` — 5 members"

    ```
    class NObjectExt2 & NObjectExt2::operator=(class NObjectExt2 const &)
    static void * NObjectExt2::operator new(unsigned int)
    static void * NObjectExt2::operator new[](unsigned int)
    static void NObjectExt2::operator delete(void *)
    static void NObjectExt2::operator delete[](void *)
    ```

??? example "`NThreadInitializer` — 5 members"

    ```
    class NThreadInitializer & NThreadInitializer::operator=(class NThreadInitializer const &)
    int NThreadInitializer::Initialize(void)
    NThreadInitializer::NThreadInitializer(class NThreadInitializer const &)
    NThreadInitializer::NThreadInitializer(void)
    virtual NThreadInitializer::~NThreadInitializer(void)
    ```

??? example "`NFListCell` — 4 members"

    ```
    class NFListCell & NFListCell::operator=(class NFListCell const &)
    NFListCell::NFListCell(class NFListCell const &)
    NFListCell::NFListCell(void)
    virtual NFListCell::~NFListCell(void)
    ```

??? example "`NHeavenly` — 4 members"

    ```
    class NHeavenly & NHeavenly::operator=(class NHeavenly const &)
    NHeavenly::NHeavenly(class NHeavenly const &)
    NHeavenly::NHeavenly(void)
    virtual NHeavenly::~NHeavenly(void)
    ```

??? example "`NSystemErrorData` — 4 members"

    ```
    class NSystemErrorData & NSystemErrorData::operator=(class NSystemErrorData const &)
    NSystemErrorData::NSystemErrorData(void)
    NSystemErrorData::~NSystemErrorData(void)
    void NSystemErrorData::Set(unsigned long,char const *,unsigned long,unsigned long,unsigned long,int)
    ```

??? example "`unsigned long volatile NMemory` — 4 members"

    ```
    static unsigned long volatile NMemory::total_localmem_count
    static unsigned long volatile NMemory::total_localmem_size
    static unsigned long volatile NMemory::total_sharedmem_count
    static unsigned long volatile NMemory::total_sharedmem_size
    ```

??? example "`NTimeInitializer` — 3 members"

    ```
    int NTimeInitializer::Initialize(void)
    NTimeInitializer::NTimeInitializer(void)
    NTimeInitializer::~NTimeInitializer(void)
    ```

??? example "`class NSyncObject NExtendedMemory` — 2 members"

    ```
    static class NSyncObject NExtendedMemory::nInitSync
    static class NSyncObject NExtendedMemory::nMeasureSync
    ```

??? example "`class NSyncObject NExtendedProcSharedMemory` — 2 members"

    ```
    static class NSyncObject NExtendedProcSharedMemory::nInitSync
    static class NSyncObject NExtendedProcSharedMemory::nMeasureSync
    ```

??? example "`NTimeBiasBorder` — 2 members"

    ```
    class NTimeBiasBorder & NTimeBiasBorder::operator=(class NTimeBiasBorder const &)
    NTimeBiasBorder::NTimeBiasBorder(void)
    ```

??? example "`NTimeZoneInfo` — 2 members"

    ```
    class NTimeZoneInfo & NTimeZoneInfo::operator=(class NTimeZoneInfo const &)
    NTimeZoneInfo::NTimeZoneInfo(void)
    ```

??? example "`unsigned long NLocale` — 2 members"

    ```
    static unsigned long NLocale::charcode_type
    static unsigned long NLocale::code_page
    ```

??? example "`unsigned long volatile NExtendedMemory` — 2 members"

    ```
    static unsigned long volatile NExtendedMemory::dwTotalSharedMemCount
    static unsigned long volatile NExtendedMemory::dwTotalSharedMemSize
    ```

??? example "`unsigned long volatile NExtendedProcSharedMemory` — 2 members"

    ```
    static unsigned long volatile NExtendedProcSharedMemory::dwTotalSharedMemCount
    static unsigned long volatile NExtendedProcSharedMemory::dwTotalSharedMemSize
    ```

??? example "`unsigned long volatile NProcSharedMemory` — 2 members"

    ```
    static unsigned long volatile NProcSharedMemory::total_sharedmem_count
    static unsigned long volatile NProcSharedMemory::total_sharedmem_size
    ```

??? example "`void * NString` — 2 members"

    ```
    static void * NString::hNStrHeap_mem
    static void * NString::hNStrWork_mem
    ```

??? example "`class NErrorLogFile * NErrorLogFile` — 1 members"

    ```
    static class NErrorLogFile * NErrorLogFile::_instance
    ```

??? example "`class NProcSharedMemory NExtendedMemory` — 1 members"

    ```
    static class NProcSharedMemory NExtendedMemory::nExMemoryInfo
    ```

??? example "`class NProcSharedMemory NExtendedProcSharedMemory` — 1 members"

    ```
    static class NProcSharedMemory NExtendedProcSharedMemory::nExMemoryTable
    ```

??? example "`class NProcSharedMemory NProcessManager` — 1 members"

    ```
    static class NProcSharedMemory NProcessManager::mem
    ```

??? example "`class NProcSyncObject NExtendedMemory` — 1 members"

    ```
    static class NProcSyncObject NExtendedMemory::nExMemoryInfoSync
    ```

??? example "`class NProcSyncObject NExtendedProcSharedMemory` — 1 members"

    ```
    static class NProcSyncObject NExtendedProcSharedMemory::nExMemoryTableSync
    ```

??? example "`class NProcSyncObject NProcSharedMemory` — 1 members"

    ```
    static class NProcSyncObject NProcSharedMemory::nProcMemMapViewFileSync
    ```

??? example "`class NProcSyncObject NSystemErrorAccess` — 1 members"

    ```
    static class NProcSyncObject NSystemErrorAccess::nInstSync
    ```

??? example "`class NSyncObject NErrorLogFile` — 1 members"

    ```
    static class NSyncObject NErrorLogFile::create_sync
    ```

??? example "`class NSyncObject NMemory` — 1 members"

    ```
    static class NSyncObject NMemory::measure_sync
    ```

??? example "`class NSyncObject NProcSharedMemory` — 1 members"

    ```
    static class NSyncObject NProcSharedMemory::measure_sync
    ```

??? example "`class NSyncObject NThreadInfoUpdater` — 1 members"

    ```
    static class NSyncObject NThreadInfoUpdater::create_sync
    ```

??? example "`class NSyncObject NThreadSanityChecker` — 1 members"

    ```
    static class NSyncObject NThreadSanityChecker::create_sync
    ```

??? example "`class NSystemErrorAccess * NSystemErrorAccess` — 1 members"

    ```
    static class NSystemErrorAccess * NSystemErrorAccess::_instance
    ```

??? example "`class NTHREAD_TBL const * const NThreadSystem` — 1 members"

    ```
    static class NTHREAD_TBL const * const NThreadSystem::local_thread_table
    ```

??? example "`class NThreadInfoUpdater * NThreadInfoUpdater` — 1 members"

    ```
    static class NThreadInfoUpdater * NThreadInfoUpdater::_instance
    ```

??? example "`class NThreadSanityChecker * NThreadSanityChecker` — 1 members"

    ```
    static class NThreadSanityChecker * NThreadSanityChecker::_instance
    ```

??? example "`const NAbstractFile` — 1 members"

    ```
    const NAbstractFile::`vftable'
    ```

??? example "`const NAstronomy` — 1 members"

    ```
    const NAstronomy::`vftable'
    ```

??? example "`const NBinaryQueue` — 1 members"

    ```
    const NBinaryQueue::`vftable'
    ```

??? example "`const NBufferSerialize` — 1 members"

    ```
    const NBufferSerialize::`vftable'
    ```

??? example "`const NBufferUnserialize` — 1 members"

    ```
    const NBufferUnserialize::`vftable'
    ```

??? example "`const NCyclicLogFile` — 1 members"

    ```
    const NCyclicLogFile::`vftable'
    ```

??? example "`const NDevice` — 1 members"

    ```
    const NDevice::`vftable'
    ```

??? example "`const NECCCode` — 1 members"

    ```
    const NECCCode::`vftable'
    ```

??? example "`const NErrorLogFile` — 1 members"

    ```
    const NErrorLogFile::`vftable'
    ```

??? example "`const NExtendedMemory` — 1 members"

    ```
    const NExtendedMemory::`vftable'
    ```

??? example "`const NExtendedProcSharedMemory` — 1 members"

    ```
    const NExtendedProcSharedMemory::`vftable'
    ```

??? example "`const NFixedCyclicLogFile` — 1 members"

    ```
    const NFixedCyclicLogFile::`vftable'
    ```

??? example "`const NFixedMemoryManager` — 1 members"

    ```
    const NFixedMemoryManager::`vftable'
    ```

??? example "`const NFList` — 1 members"

    ```
    const NFList::`vftable'
    ```

??? example "`const NFListCell` — 1 members"

    ```
    const NFListCell::`vftable'
    ```

??? example "`const NFListIterator` — 1 members"

    ```
    const NFListIterator::`vftable'
    ```

??? example "`const NGeometric` — 1 members"

    ```
    const NGeometric::`vftable'
    ```

??? example "`const NHeavenly` — 1 members"

    ```
    const NHeavenly::`vftable'
    ```

??? example "`const NInOrderMemoryManager` — 1 members"

    ```
    const NInOrderMemoryManager::`vftable'
    ```

??? example "`const NList` — 1 members"

    ```
    const NList::`vftable'
    ```

??? example "`const NListCell` — 1 members"

    ```
    const NListCell::`vftable'
    ```

??? example "`const NListIterator` — 1 members"

    ```
    const NListIterator::`vftable'
    ```

??? example "`const NLogFile` — 1 members"

    ```
    const NLogFile::`vftable'
    ```

??? example "`const NLogFileInf` — 1 members"

    ```
    const NLogFileInf::`vftable'
    ```

??? example "`const NLogInf` — 1 members"

    ```
    const NLogInf::`vftable'
    ```

??? example "`const NLonLat` — 1 members"

    ```
    const NLonLat::`vftable'
    ```

??? example "`const NMemory` — 1 members"

    ```
    const NMemory::`vftable'
    ```

??? example "`const NProcBinaryQueue` — 1 members"

    ```
    const NProcBinaryQueue::`vftable'
    ```

??? example "`const NProcCyclicLogFile` — 1 members"

    ```
    const NProcCyclicLogFile::`vftable'
    ```

??? example "`const NProcess` — 1 members"

    ```
    const NProcess::`vftable'
    ```

??? example "`const NProcessManager` — 1 members"

    ```
    const NProcessManager::`vftable'
    ```

??? example "`const NProcFixedCyclicLogFile` — 1 members"

    ```
    const NProcFixedCyclicLogFile::`vftable'
    ```

??? example "`const NProcLogFileInf` — 1 members"

    ```
    const NProcLogFileInf::`vftable'
    ```

??? example "`const NProcMsgForwarder` — 1 members"

    ```
    const NProcMsgForwarder::`vftable'
    ```

??? example "`const NProcMsgMemory` — 1 members"

    ```
    const NProcMsgMemory::`vftable'
    ```

??? example "`const NProcMsgQueue` — 1 members"

    ```
    const NProcMsgQueue::`vftable'
    ```

??? example "`const NProcMsgReceiver` — 1 members"

    ```
    const NProcMsgReceiver::`vftable'
    ```

??? example "`const NProcSharedMemory` — 1 members"

    ```
    const NProcSharedMemory::`vftable'
    ```

??? example "`const NProcSyncObject` — 1 members"

    ```
    const NProcSyncObject::`vftable'
    ```

??? example "`const NProcUseCounter` — 1 members"

    ```
    const NProcUseCounter::`vftable'
    ```

??? example "`const NProcWaitObject` — 1 members"

    ```
    const NProcWaitObject::`vftable'
    ```

??? example "`const NQueue` — 1 members"

    ```
    const NQueue::`vftable'
    ```

??? example "`const NQueueIterator` — 1 members"

    ```
    const NQueueIterator::`vftable'
    ```

??? example "`const NStack` — 1 members"

    ```
    const NStack::`vftable'
    ```

??? example "`const NStackIterator` — 1 members"

    ```
    const NStackIterator::`vftable'
    ```

??? example "`const NString` — 1 members"

    ```
    const NString::`vftable'
    ```

??? example "`const NSyncObject` — 1 members"

    ```
    const NSyncObject::`vftable'
    ```

??? example "`const NSystemErrorAccess` — 1 members"

    ```
    const NSystemErrorAccess::`vftable'
    ```

??? example "`const NThread` — 1 members"

    ```
    const NThread::`vftable'
    ```

??? example "`const NThreadInfoAccess` — 1 members"

    ```
    const NThreadInfoAccess::`vftable'
    ```

??? example "`const NThreadInfoUpdater` — 1 members"

    ```
    const NThreadInfoUpdater::`vftable'
    ```

??? example "`const NThreadInitializer` — 1 members"

    ```
    const NThreadInitializer::`vftable'
    ```

??? example "`const NThreadMonitor` — 1 members"

    ```
    const NThreadMonitor::`vftable'
    ```

??? example "`const NThreadSanityChecker` — 1 members"

    ```
    const NThreadSanityChecker::`vftable'
    ```

??? example "`const NThreadSanityInfoObjList` — 1 members"

    ```
    const NThreadSanityInfoObjList::`vftable'
    ```

??? example "`const NThreadSanityInfoObjListIterator` — 1 members"

    ```
    const NThreadSanityInfoObjListIterator::`vftable'
    ```

??? example "`const NThreadSystem` — 1 members"

    ```
    const NThreadSystem::`vftable'
    ```

??? example "`const NTime` — 1 members"

    ```
    const NTime::`vftable'
    ```

??? example "`const NTimeHoliday` — 1 members"

    ```
    const NTimeHoliday::`vftable'
    ```

??? example "`const NTimer` — 1 members"

    ```
    const NTimer::`vftable'
    ```

??? example "`const NTimerManager` — 1 members"

    ```
    const NTimerManager::`vftable'
    ```

??? example "`const NTimerRequestList` — 1 members"

    ```
    const NTimerRequestList::`vftable'
    ```

??? example "`const NTimerRequestListIterator` — 1 members"

    ```
    const NTimerRequestListIterator::`vftable'
    ```

??? example "`const NTimeSpan` — 1 members"

    ```
    const NTimeSpan::`vftable'
    ```

??? example "`const NUseCounter` — 1 members"

    ```
    const NUseCounter::`vftable'
    ```

??? example "`const NWaitObject` — 1 members"

    ```
    const NWaitObject::`vftable'
    ```

??? example "`enum NLocaleSortType * NLocale` — 1 members"

    ```
    static enum NLocaleSortType * NLocale::aeSortType
    ```

??? example "`int NExtendedMemory` — 1 members"

    ```
    static int NExtendedMemory::blInit
    ```

??? example "`int NExtendedProcSharedMemory` — 1 members"

    ```
    static int NExtendedProcSharedMemory::blInit
    ```

??? example "`NObject` — 1 members"

    ```
    class NObject & NObject::operator=(class NObject const &)
    ```

??? example "`NProcMemInfo` — 1 members"

    ```
    class NProcMemInfo & NProcMemInfo::operator=(class NProcMemInfo const &)
    ```

??? example "`NThreadInfo` — 1 members"

    ```
    class NThreadInfo & NThreadInfo::operator=(class NThreadInfo const &)
    ```

??? example "`NThreadInfoLimited` — 1 members"

    ```
    class NThreadInfoLimited & NThreadInfoLimited::operator=(class NThreadInfoLimited const &)
    ```

??? example "`struct HINSTANCE__ * NAppInstance` — 1 members"

    ```
    static struct HINSTANCE__ * NAppInstance::app_instance
    ```

??? example "`void * NListCell` — 1 members"

    ```
    static void * NListCell::heap_mem
    ```

??? example "`void * NObjectExt1` — 1 members"

    ```
    static void * NObjectExt1::heap_mem
    ```

??? example "`void * NObjectExt2` — 1 members"

    ```
    static void * NObjectExt2::heap_mem
    ```

