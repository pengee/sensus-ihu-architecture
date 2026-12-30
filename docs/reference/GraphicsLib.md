# System interface reference: `GraphicsLib`

??? warning "Generated file — do not edit by hand"
    Regenerate: `python tools/sdk_surface.py . <path-to-GraphicsLib.dll> --index docs/reference/index.md` (generated 2026-12-30T07:12:43Z).

Evidence base: IHU 3.2 export table of `GraphicsLib.dll` (`RAMIMAGE/modules`). C++ names demangled with `dbghelp!UndecorateSymbolNameW`; **signatures only — no code bodies** ([legal](../legal.md)). This is the framework surface (classes, methods, signatures, ordinals) — link-level, complementary to the module reports.

**2374 named exports** = 2362 decorated C++ + 12 undecorated C; **0 ordinal-only** (unnamed). Grouped into **295 classes**
 + 57 global C++ functions.

??? info "C exports (12)"

    ```
    CloseCyclicLog
    NGFX_BltPixmapSurface
    NGFX_BltSurface
    NGFX_Clip
    NGFX_CreatePixmapSurface
    NGFX_DeletePixmapSurface
    NGFX_GetSurfaceInfo
    NGFX_Hide
    NGFX_SetDisplayOffset
    NGFX_Show
    OpenCyclicLog
    WriteCyclicLog
    ```

??? info "Global C++ functions (57)"

    ```
    class N3DXMATRIX * N3DXMatrixAffineTransformation(class N3DXMATRIX *,float,struct N3DXVECTOR3 const *,struct N3DXQUATERNION const *,struct N3DXVECTOR3 const *)
    class N3DXMATRIX * N3DXMatrixInverse(class N3DXMATRIX *,float *,class N3DXMATRIX const *)
    class N3DXMATRIX * N3DXMatrixLookAtLH(class N3DXMATRIX *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *)
    class N3DXMATRIX * N3DXMatrixMultiply(class N3DXMATRIX *,class N3DXMATRIX const *,class N3DXMATRIX const *)
    class N3DXMATRIX * N3DXMatrixOrthoLH(class N3DXMATRIX *,float,float,float,float)
    class N3DXMATRIX * N3DXMatrixPerspectiveFovLH(class N3DXMATRIX *,float,float,float,float)
    class N3DXMATRIX * N3DXMatrixPerspectiveLH(class N3DXMATRIX *,float,float,float,float)
    class N3DXMATRIX * N3DXMatrixRotationAxis(class N3DXMATRIX *,struct N3DXVECTOR3 const *,float)
    class N3DXMATRIX * N3DXMatrixRotationQuaternion(class N3DXMATRIX *,struct N3DXQUATERNION const *)
    class N3DXMATRIX * N3DXMatrixRotationX(class N3DXMATRIX *,float)
    class N3DXMATRIX * N3DXMatrixRotationY(class N3DXMATRIX *,float)
    class N3DXMATRIX * N3DXMatrixRotationYawPitchRoll(class N3DXMATRIX *,float,float,float)
    class N3DXMATRIX * N3DXMatrixRotationZ(class N3DXMATRIX *,float)
    class N3DXMATRIX * N3DXMatrixScaling(class N3DXMATRIX *,float,float,float)
    class N3DXMATRIX * N3DXMatrixTranslation(class N3DXMATRIX *,float,float,float)
    class N3DXMATRIX * N3DXMatrixTranspose(class N3DXMATRIX *,class N3DXMATRIX const *)
    float N3DXMatrixfDeterminant(class N3DXMATRIX const *)
    long N3DXCreateTextureFromBitmap(class N3DDevice *,class NBitmap *,class N3DTexture * *)
    long N3DXCreateTextureFromData(class N3DDevice *,enum N3DTEX_FORMAT,unsigned char *,int,int,class N3DTexture * *)
    long N3DXCreateTextureFromPVRData(class N3DDevice *,unsigned char *,class N3DTexture * *)
    struct N3DXCOLOR * N3DXColorAdjustContrast(struct N3DXCOLOR *,struct N3DXCOLOR const *,float)
    struct N3DXCOLOR * N3DXColorAdjustSaturation(struct N3DXCOLOR *,struct N3DXCOLOR const *,float)
    struct N3DXPLANE * N3DXPlaneFromPointNormal(struct N3DXPLANE *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *)
    struct N3DXPLANE * N3DXPlaneFromPoints(struct N3DXPLANE *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *)
    struct N3DXPLANE * N3DXPlaneNormalize(struct N3DXPLANE *,struct N3DXPLANE const *)
    struct N3DXQUATERNION * N3DXQuaternionExp(struct N3DXQUATERNION *,struct N3DXQUATERNION const *)
    struct N3DXQUATERNION * N3DXQuaternionInverse(struct N3DXQUATERNION *,struct N3DXQUATERNION const *)
    struct N3DXQUATERNION * N3DXQuaternionMultiply(struct N3DXQUATERNION *,struct N3DXQUATERNION const *,struct N3DXQUATERNION const *)
    struct N3DXQUATERNION * N3DXQuaternionNormalize(struct N3DXQUATERNION *,struct N3DXQUATERNION const *)
    struct N3DXQUATERNION * N3DXQuaternionRotationAxis(struct N3DXQUATERNION *,struct N3DXVECTOR3 const *,float)
    struct N3DXQUATERNION * N3DXQuaternionRotationMatrix(struct N3DXQUATERNION *,class N3DXMATRIX const *)
    struct N3DXQUATERNION * N3DXQuaternionRotationYawPitchRoll(struct N3DXQUATERNION *,float,float,float)
    struct N3DXQUATERNION * N3DXQuaternionSlerp(struct N3DXQUATERNION *,struct N3DXQUATERNION const *,struct N3DXQUATERNION const *,float)
    struct N3DXQUATERNION * N3DXQuaternionSquad(struct N3DXQUATERNION *,struct N3DXQUATERNION const *,struct N3DXQUATERNION const *,struct N3DXQUATERNION const *,struct N3DXQUATERNION const *,float)
    struct N3DXVECTOR2 * N3DXVec2BaryCentric(struct N3DXVECTOR2 *,struct N3DXVECTOR2 const *,struct N3DXVECTOR2 const *,struct N3DXVECTOR2 *,float,float)
    struct N3DXVECTOR2 * N3DXVec2CatmullRom(struct N3DXVECTOR2 *,struct N3DXVECTOR2 const *,struct N3DXVECTOR2 const *,struct N3DXVECTOR2 const *,struct N3DXVECTOR2 const *,float)
    struct N3DXVECTOR2 * N3DXVec2Hermite(struct N3DXVECTOR2 *,struct N3DXVECTOR2 const *,struct N3DXVECTOR2 const *,struct N3DXVECTOR2 const *,struct N3DXVECTOR2 const *,float)
    struct N3DXVECTOR2 * N3DXVec2Normalize(struct N3DXVECTOR2 *,struct N3DXVECTOR2 const *)
    struct N3DXVECTOR2 * N3DXVec2TransformCoord(struct N3DXVECTOR2 *,struct N3DXVECTOR2 const *,class N3DXMATRIX const *)
    struct N3DXVECTOR2 * N3DXVec2TransformNormal(struct N3DXVECTOR2 *,struct N3DXVECTOR2 const *,class N3DXMATRIX const *)
    struct N3DXVECTOR3 * N3DXPlaneIntersectLine(struct N3DXVECTOR3 *,struct N3DXPLANE const *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *)
    struct N3DXVECTOR3 * N3DXVec3BaryCentric(struct N3DXVECTOR3 *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *,float,float)
    struct N3DXVECTOR3 * N3DXVec3CatmullRom(struct N3DXVECTOR3 *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *,float)
    struct N3DXVECTOR3 * N3DXVec3Hermite(struct N3DXVECTOR3 *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *,struct N3DXVECTOR3 const *,float)
    struct N3DXVECTOR3 * N3DXVec3Normalize(struct N3DXVECTOR3 *,struct N3DXVECTOR3 const *)
    struct N3DXVECTOR3 * N3DXVec3Project(struct N3DXVECTOR3 *,struct N3DXVECTOR3 const *,struct _N3DVIEWPORT8 const *,class N3DXMATRIX const *,class N3DXMATRIX const *,class N3DXMATRIX const *)
    struct N3DXVECTOR3 * N3DXVec3TransformCoord(struct N3DXVECTOR3 *,struct N3DXVECTOR3 const *,class N3DXMATRIX const *)
    struct N3DXVECTOR3 * N3DXVec3TransformNormal(struct N3DXVECTOR3 *,struct N3DXVECTOR3 const *,class N3DXMATRIX const *)
    struct N3DXVECTOR3 * N3DXVec3Unproject(struct N3DXVECTOR3 *,struct N3DXVECTOR3 const *,struct _N3DVIEWPORT8 const *,class N3DXMATRIX const *,class N3DXMATRIX const *,class N3DXMATRIX const *)
    struct N3DXVECTOR4 * N3DXVec2Transform(struct N3DXVECTOR4 *,struct N3DXVECTOR2 const *,class N3DXMATRIX const *)
    struct N3DXVECTOR4 * N3DXVec3Transform(struct N3DXVECTOR4 *,struct N3DXVECTOR3 const *,class N3DXMATRIX const *)
    struct N3DXVECTOR4 * N3DXVec4BaryCentric(struct N3DXVECTOR4 *,struct N3DXVECTOR4 const *,struct N3DXVECTOR4 const *,struct N3DXVECTOR4 const *,float,float)
    struct N3DXVECTOR4 * N3DXVec4CatmullRom(struct N3DXVECTOR4 *,struct N3DXVECTOR4 const *,struct N3DXVECTOR4 const *,struct N3DXVECTOR4 const *,struct N3DXVECTOR4 const *,float)
    struct N3DXVECTOR4 * N3DXVec4Hermite(struct N3DXVECTOR4 *,struct N3DXVECTOR4 const *,struct N3DXVECTOR4 const *,struct N3DXVECTOR4 const *,struct N3DXVECTOR4 const *,float)
    struct N3DXVECTOR4 * N3DXVec4Normalize(struct N3DXVECTOR4 *,struct N3DXVECTOR4 const *)
    struct N3DXVECTOR4 * N3DXVec4Transform(struct N3DXVECTOR4 *,struct N3DXVECTOR4 const *,class N3DXMATRIX const *)
    void N3DXQuaternionToAxisAngle(struct N3DXQUATERNION const *,struct N3DXVECTOR3 *,float *)
    ```

## Classes

??? example "`NCanvas` — 178 members"

    ```
    class NAbstractFontManager * NCanvas::GetActiveFontManager(void)
    class NAbstractFontManager * NCanvas::GetFontManager(void)
    class NAbstractFontManager * NCanvas::GetScalableFontManager(void)
    class NUGMBlock * NCanvas::GetSymbolUGMBlock(class NUGMBlockList *,long)
    class NUserClipInfo * NCanvas::StartUserClip(int,int,int,int,int)
    enum NGL_LANGMODEA NCanvas::CheckLangModeArabic(class NString const &,enum NGL_LANGMODEA_CHKMETHOD)
    int NCanvas::AnimateBitmap(class NBitmap &,class NColor const &,int,int,int,int,int,int,int)
    int NCanvas::AnimateBitmap(class NBitmap &,class NColor const &,int,int,int,int,int,int,int,int,int,int)
    int NCanvas::AnimateBitmap(class NBitmap &,int,int,int,int,int,int,int)
    int NCanvas::AnimateBitmap(class NBitmap &,int,int,int,int,int,int,int,int,int,int)
    int NCanvas::AnimateBitmapBlend(class NBitmap &,class NColor const &,int,int,int,int,int,int)
    int NCanvas::AnimateBitmapBlend(class NBitmap &,class NColor const &,int,int,int,int,int,int,int,int,int)
    int NCanvas::AnimateBitmapBlend(class NBitmap &,int,int,int,int,int,int)
    int NCanvas::AnimateBitmapBlend(class NBitmap &,int,int,int,int,int,int,int,int,int)
    int NCanvas::AnimateBitmapSub(class NBitmap &,class NColor const &,int,int,int,int,int,int,int,int,unsigned long,int,int,int)
    int NCanvas::BltSurfaceRGP2(int,int,int,int,unsigned long,int,int,int,int,unsigned char,enum NGL_BLEND_MODE)
    int NCanvas::BltSurfaceRGP2_3DTRI(int,int,int,int,unsigned long,int,int,int,int,int,int,unsigned char,enum NGL_BLEND_MODE)
    int NCanvas::CalcCharNextPoint(unsigned short,int *,int *,int *,int *)
    int NCanvas::CalcCharNextPointArabic(unsigned short,int *,int *,int *,int *)
    int NCanvas::CalcDrawTextLength(class NString const &,int,int)
    int NCanvas::CalcDrawTextLengthArabic(class NString const &,int,int,int,int)
    int NCanvas::CalcDrawTextSize(class NCalcDrawTextParam const &,class NCalcDrawTextResult *)
    int NCanvas::CalcDrawTextSize(class NString const &,int,int,int,int,int *,int *,int *)
    int NCanvas::CalcDrawTextSizeArabic(class NCalcDrawTextParam const &,class NCalcDrawTextResult *,int,int)
    int NCanvas::CheckCanvasCopy(class NCanvas *)
    int NCanvas::DoSupportPalette(void)
    int NCanvas::DrawSymbolSub(class NSymbol &,int,int,int,int,class NColor const *)
    int NCanvas::DrawSymbolSubUGM(class NSymbol &,int,int,int,int,class NColor const *)
    int NCanvas::EndUserClip(int,class NUserClipInfo *)
    int NCanvas::GetCharacterComposition(class NString const &)
    int NCanvas::GetCharacterLength(class NString const &)
    int NCanvas::GetDrawBitmapClipPrecision(void)
    int NCanvas::GetLigature(class NString const &,int *)
    int NCanvas::GetMaxLineWidth(void)
    int NCanvas::GetRenderState(enum NGL_2DRENDERSTATETYPE,unsigned long *)
    int NCanvas::IsArabicCharacter(class NString const &,int)
    int NCanvas::IsIndependentLayer(void)
    int NCanvas::IsSameCanvasChildren(class NCanvas *)
    int NCanvas::IsSurphaceAlpha(void)const
    int NCanvas::IsWinCopiedRootCanvas(void)
    int NCanvas::LineWidthToPolygon(short,struct tagNPOINT *,struct tagNPOINT *)
    long NCanvas::SymbolDrawSubUGMPrepareDL(int,int,long,long,class NSymbolDrawInfo *,class NSymbolDrawBuffer *,class NUGMBlockList *,int,unsigned char *,struct tagNRGBQUAD *,unsigned char *,unsigned short *,int)
    NCanvas::NCanvas(int,int,int,int,int,wchar_t const *)
    NCanvas::NCanvas(int,int,int,int,wchar_t const *)
    NCanvas::NCanvas(int,int,wchar_t const *)
    NCanvas::NCanvas(void)
    static int NCanvas::DrawTextComputeAndAddOffs(class NFontSurveyInfo const *,unsigned long,int *,int *)
    unsigned long NCanvas::CalcUnPremultiplied(unsigned long)
    unsigned long NCanvas::GetTransColor(void)
    unsigned long NCanvas::NoChange(unsigned long)
    unsigned long NCanvas::SetDLforCopy(int,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,unsigned long *,unsigned long *)
    unsigned long NCanvas::WprRCLR_SAU(long volatile *,unsigned long)
    virtual class NWindowCanvas * NCanvas::ToWindowCanvas(void)
    virtual enum NGL_WINDOW_TYPE NCanvas::GetWindowType(void)
    virtual int NCanvas::Blt_3DTRI(int,int,int,int,unsigned long,int,int,int,int,int,int,int,unsigned char,int,int,int,int,int)
    virtual int NCanvas::DrawMouseCursorSymbol(class NSymbol &,int,int,class NColor const *)
    virtual int NCanvas::DrawPreMultiAlphaSymbol(class NSymbol &,int,int)
    virtual int NCanvas::DrawSymbol(class NSymbol &,int,int)
    virtual int NCanvas::DrawSymbol(class NSymbol &,int,int,class NColor const &)
    virtual int NCanvas::DrawSymbol(class NSymbol &,int,int,int,int)
    virtual int NCanvas::DrawSymbol(class NSymbol &,int,int,int,int,class NColor const &)
    virtual int NCanvas::GetBufferMode(void)
    virtual int NCanvas::GetCanvasNum(void)
    virtual int NCanvas::GetCanvasType(void)
    virtual int NCanvas::GetHeight(void)
    virtual int NCanvas::GetOffsetX(void)
    virtual int NCanvas::GetOffsetY(void)
    virtual int NCanvas::GetWidth(void)
    virtual NCanvas::~NCanvas(void)
    virtual unsigned long NCanvas::GetWindowId(void)
    virtual void NCanvas::Arc(int,int,int,int,int,int,int,int)
    virtual void NCanvas::BltSurface(int,int,int,int,class NOffscreenSurface *,int,int,int,int)
    virtual void NCanvas::BltSurface(int,int,int,int,class NOffscreenSurface *,int,int,int,int,int,int)
    virtual void NCanvas::CanvasRemove(class NCanvas *)
    virtual void NCanvas::Chord(int,int,int,int,int,int,int,int)
    virtual void NCanvas::Clear(void)
    virtual void NCanvas::Copy(int,int,int,int,class NCanvas *,int,int)
    virtual void NCanvas::DrawBitmap(class NBitmap &,class NColor const &,int,int,int,int,int,int,int)
    virtual void NCanvas::DrawBitmap(class NBitmap &,class NColor const &,int,int,int,int,int,int,int,int,int,int)
    virtual void NCanvas::DrawBitmap(class NBitmap &,int,int,int,int,int,int,int)
    virtual void NCanvas::DrawBitmap(class NBitmap &,int,int,int,int,int,int,int,int,int,int)
    virtual void NCanvas::DrawBitmapBlend(class NBitmap &,class NColor const &,int,int,int,int,int,int)
    virtual void NCanvas::DrawBitmapBlend(class NBitmap &,class NColor const &,int,int,int,int,int,int,int,int,int)
    virtual void NCanvas::DrawBitmapBlend(class NBitmap &,int,int,int,int,int,int)
    virtual void NCanvas::DrawBitmapBlend(class NBitmap &,int,int,int,int,int,int,int,int,int)
    virtual void NCanvas::DrawTextArabic(class NString const &,int,int,class NColor const &)
    virtual void NCanvas::DrawTextArabic(class NString const &,int,int,class NColor const &,unsigned long,int,int)
    virtual void NCanvas::DrawTextArabic(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,int)
    virtual void NCanvas::DrawTextArabic(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *,int,int)
    virtual void NCanvas::DrawTextArabic(class NString const &,int,int,int,int,unsigned long,int,struct tagNPOINT const *,class NColor const *,int,int)
    virtual void NCanvas::DrawTextArabicC(class NString const &,int,int,class NColor const &)
    virtual void NCanvas::DrawTextArabicC(class NString const &,int,int,class NColor const &,unsigned long,int,int)
    virtual void NCanvas::DrawTextArabicC(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,int)
    virtual void NCanvas::DrawTextArabicC(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *,int,int)
    virtual void NCanvas::DrawTextArabicR(class NString const &,int,int,class NColor const &)
    virtual void NCanvas::DrawTextArabicR(class NString const &,int,int,class NColor const &,unsigned long,int,int)
    virtual void NCanvas::DrawTextArabicR(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,int)
    virtual void NCanvas::DrawTextArabicR(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *,int,int)
    virtual void NCanvas::DrawTextC(class NString const &,int,int,class NColor const &)
    virtual void NCanvas::DrawTextR(class NString const &,int,int,class NColor const &)
    virtual void NCanvas::DrawTextW(class NString const &,int,int,class NColor const &)
    virtual void NCanvas::DrawTextW(class NString const &,int,int,class NColor const &,unsigned long)
    virtual void NCanvas::DrawTextW(class NString const &,int,int,int,int,class NColor const &,unsigned long)
    virtual void NCanvas::DrawTextW(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *)
    virtual void NCanvas::DrawTextW(class NString const &,int,int,int,int,unsigned long,int,struct tagNPOINT const *,class NColor const *)
    virtual void NCanvas::Flush(void)
    virtual void NCanvas::IncCanvasNum(void)
    virtual void NCanvas::Polyline(struct tagNPOINT *,int)
    virtual void NCanvas::Polyline(struct tagNPOINT *,int,int,int)
    virtual void NCanvas::RoundRect(int,int,int,int,int,int)
    virtual void NCanvas::SetPixel(int,int,class NColor const &)
    virtual void NCanvas::Spline(struct tagNPOINT *,int,int)
    virtual wchar_t * NCanvas::GetCanvasName(void)
    void NCanvas::AddAlphaInfo(long volatile *,enum NGT_ALPHAINFO_TYPE)
    void NCanvas::ArcChordSub(int,int,int,int,int,int,int,int,int)
    void NCanvas::BlendBltSurface(int,int,int,int,class NOffscreenSurface *,int,int,int,int,unsigned char,enum NGL_BLEND_MODE)
    void NCanvas::CalcDrawTextSize(class NString const &,int *,int *,int *,int *,int *,int *)
    void NCanvas::CalcDrawTextSizeArabic(class NString const &,int *,int *,int,int)
    void NCanvas::CaptureSurface(int,unsigned long,class NOffscreenSurface const &,int,int)
    void NCanvas::ChangeArabicCharacter(class NString const &,class NString *,int)
    void NCanvas::ChangeModeCalcDrawTextSize(enum NGL_MODE_CALCDRAWTEXT)
    void NCanvas::ChangeUmlautCharacter(class NString const &,class NString *)
    void NCanvas::DrawBitmapSub(class NBitmap &,class NColor const &,int,int,int,int,int,int,int,int,int,int,int)
    void NCanvas::DrawBitmapSub2(class NBitmap &,class NColor const &,int,int,int,int,int,int,int,int,int,int,int)
    void NCanvas::DrawBitmapSubWithTemp(class NBitmap &,class NColor const &,int,int,int,int,int,int,int,int,int,int)
    void NCanvas::DrawBitmapSubWithUGM(class NBitmap &,class NColor const &,int,int,int,int,int,int,int,int,int,int,int)
    void NCanvas::DrawTextStrikeOutLine(int,int,int,int,class NColor const &,unsigned long,class NFontSurveyInfo)
    void NCanvas::DrawTextSub(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *,class NColor const *,enum NGL_DRAW_TEXT_KIND,int,int)
    void NCanvas::DrawTextSubUGM(int,int,int,struct tagNPOINT const *,int,int,int,int,class NColor const *)
    void NCanvas::DrawTextSubUGM_A(int,int,int,struct tagNPOINT const *,int,struct tagNPOINT const *)
    void NCanvas::DrawTextUnderLine(int,int,int,int,class NColor const &,unsigned long,class NFontSurveyInfo)
    void NCanvas::Ellipse(int,int,int,int)
    void NCanvas::GetRoundPoint(int,int,int,struct NGT_ELLIPSE_PARAM *)
    void NCanvas::Initialize(int,int,int,int,int,wchar_t const *)
    void NCanvas::PatBlt(int,int,int,int)
    void NCanvas::PatBltBlend(int,int,int,int)
    void NCanvas::Polygon(struct tagNPOINT *,int)
    void NCanvas::Polygon(struct tagNPOINT *,int,int,int,int,int)
    void NCanvas::Polygon(struct tagNPOINT *,int,int,int,int,int,int,int)
    void NCanvas::Polygon4(struct tagNPOINT *)
    void NCanvas::PolygonSub(struct tagNPOINT *,int,int)
    void NCanvas::PolygonSubPen(struct tagNPOINT *,int,int,long volatile *)
    void NCanvas::PolygonSubPolygon(int,int,int,int,int)
    void NCanvas::Rectangle(int,int,int,int)
    void NCanvas::RectangleBlend(int,int,int,int)
    void NCanvas::Resize(int,int)
    void NCanvas::RoundRectSub(int,int,int,int,int,int,int)
    void NCanvas::SelectMapSymbolPalette(class NPalette *)
    void NCanvas::SelectObject(class NBrush *)
    void NCanvas::SelectObject(class NFont *)
    void NCanvas::SelectObject(class NPen *)
    void NCanvas::SelectPalette(class NPalette *)
    void NCanvas::SetAValue8R(long volatile *,int)
    void NCanvas::SetDrawBitmapClipPrecision(int)
    void NCanvas::SetJumpToHead(void)
    void NCanvas::SetPatternMode(int)
    void NCanvas::SetRenderState(enum NGL_2DRENDERSTATETYPE,unsigned long)
    void NCanvas::SetReplaceCharacter(unsigned short,unsigned char)
    void NCanvas::SetSymbolMask(int,int,int,int)
    void NCanvas::SetTextAngle(int)
    void NCanvas::SetTextSpacing(char)
    void NCanvas::SortArabicCharacter(class NString const &,class NString *,int,int)
    void NCanvas::SwapPoint(struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::UpdateAlphaData(int,unsigned char)
    void NCanvas::UpdateClipingRange(void)
    void NCanvas::UpdateUserClip(void)
    void NCanvas::WToPDown(short,struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::WToPLeft(short,struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::WToPLeftDown(short,struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::WToPLeftDownXY(short,struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::WToPLeftUp(short,struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::WToPLeftUpXY(short,struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::WToPRight(short,struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::WToPRightDown(short,struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::WToPRightDownXY(short,struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::WToPRightUp(short,struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::WToPRightUpXY(short,struct tagNPOINT *,struct tagNPOINT *)
    void NCanvas::WToPUp(short,struct tagNPOINT *,struct tagNPOINT *)
    ```

??? example "`NGLESObject` — 151 members"

    ```
    class OGLTexParameter * NGLESObject::GetCurrentTexParam(void)
    class OGLTexture * NGLESObject::GetCurrentTexture(void)
    int NGLESObject::InitFirst(void)
    int NGLESObject::Render(void)
    int NGLESObject::UpdateBindTextureCommand(unsigned int)
    NGLESObject::NGLESObject(class NSurface *)
    NGLESObject::~NGLESObject(void)
    unsigned char const * NGLESObject::glGetString(unsigned int)
    unsigned int NGLESObject::glGetError(void)
    void NGLESObject::BeginDraw(int)
    void NGLESObject::EndDraw(void)
    void NGLESObject::GetTextureSize(class NCanvasRenderInfo *,int,int *,int *)
    void NGLESObject::glActiveTexture(unsigned int)
    void NGLESObject::glAlphaFunc(unsigned int,float)
    void NGLESObject::glAlphaFuncx(unsigned int,int)
    void NGLESObject::glBindBuffer(unsigned int,unsigned int)
    void NGLESObject::glBindTexture(unsigned int,unsigned int)
    void NGLESObject::glBlendFunc(unsigned int,unsigned int)
    void NGLESObject::glBufferData(unsigned int,long,void const *,unsigned int)
    void NGLESObject::glBufferSubData(unsigned int,long,long,void const *)
    void NGLESObject::glClear(unsigned int)
    void NGLESObject::glClearColor(float,float,float,float)
    void NGLESObject::glClearColorx(int,int,int,int)
    void NGLESObject::glClearDepthf(float)
    void NGLESObject::glClearDepthx(int)
    void NGLESObject::glClearStencil(int)
    void NGLESObject::glClientActiveTexture(unsigned int)
    void NGLESObject::glClipPlanef(unsigned int,float const *)
    void NGLESObject::glClipPlanex(unsigned int,int const *)
    void NGLESObject::glColor4f(float,float,float,float)
    void NGLESObject::glColor4ub(unsigned char,unsigned char,unsigned char,unsigned char)
    void NGLESObject::glColor4x(int,int,int,int)
    void NGLESObject::glColorMask(unsigned char,unsigned char,unsigned char,unsigned char)
    void NGLESObject::glColorPointer(int,unsigned int,int,void const *)
    void NGLESObject::glCompressedTexImage2D(unsigned int,int,unsigned int,int,int,int,int,void const *)
    void NGLESObject::glCompressedTexSubImage2D(unsigned int,int,int,int,int,int,unsigned int,int,void const *)
    void NGLESObject::glCullFace(unsigned int)
    void NGLESObject::glDeleteBuffers(int,unsigned int const *)
    void NGLESObject::glDeleteTextures(int,unsigned int const *)
    void NGLESObject::glDepthFunc(unsigned int)
    void NGLESObject::glDepthMask(unsigned char)
    void NGLESObject::glDepthRangef(float,float)
    void NGLESObject::glDepthRangex(int,int)
    void NGLESObject::glDisable(unsigned int)
    void NGLESObject::glDisableClientState(unsigned int)
    void NGLESObject::glDrawArrays(unsigned int,int,int)
    void NGLESObject::glDrawElements(unsigned int,int,unsigned int,void const *)
    void NGLESObject::glEnable(unsigned int)
    void NGLESObject::glEnableClientState(unsigned int)
    void NGLESObject::glFinish(void)
    void NGLESObject::glFlush(void)
    void NGLESObject::glFogf(unsigned int,float)
    void NGLESObject::glFogfv(unsigned int,float const *)
    void NGLESObject::glFogx(unsigned int,int)
    void NGLESObject::glFogxv(unsigned int,int const *)
    void NGLESObject::glFrontFace(unsigned int)
    void NGLESObject::glFrustumf(float,float,float,float,float,float)
    void NGLESObject::glFrustumx(int,int,int,int,int,int)
    void NGLESObject::glGenBuffers(int,unsigned int *)
    void NGLESObject::glGenTextures(int,unsigned int *)
    void NGLESObject::glGetBooleanv(unsigned int,unsigned char *)
    void NGLESObject::glGetBufferParameteriv(unsigned int,unsigned int,int *)
    void NGLESObject::glGetClipPlanef(unsigned int,float * const)
    void NGLESObject::glGetClipPlanex(unsigned int,int * const)
    void NGLESObject::glGetFixedv(unsigned int,int *)
    void NGLESObject::glGetFloatv(unsigned int,float *)
    void NGLESObject::glGetIntegerv(unsigned int,int *)
    void NGLESObject::glGetLightfv(unsigned int,unsigned int,float *)
    void NGLESObject::glGetLightxv(unsigned int,unsigned int,int *)
    void NGLESObject::glGetMaterialfv(unsigned int,unsigned int,float *)
    void NGLESObject::glGetMaterialxv(unsigned int,unsigned int,int *)
    void NGLESObject::glGetPointerv(unsigned int,void * *)
    void NGLESObject::glGetTexEnvfv(unsigned int,unsigned int,float *)
    void NGLESObject::glGetTexEnviv(unsigned int,unsigned int,int *)
    void NGLESObject::glGetTexEnvxv(unsigned int,unsigned int,int *)
    void NGLESObject::glGetTexParameterfv(unsigned int,unsigned int,float *)
    void NGLESObject::glGetTexParameteriv(unsigned int,unsigned int,int *)
    void NGLESObject::glGetTexParameterxv(unsigned int,unsigned int,int *)
    void NGLESObject::glHint(unsigned int,unsigned int)
    void NGLESObject::glLightf(unsigned int,unsigned int,float)
    void NGLESObject::glLightfv(unsigned int,unsigned int,float const *)
    void NGLESObject::glLightModelfv(unsigned int,float const *)
    void NGLESObject::glLightModelxv(unsigned int,int const *)
    void NGLESObject::glLightx(unsigned int,unsigned int,int)
    void NGLESObject::glLightxv(unsigned int,unsigned int,int const *)
    void NGLESObject::glLineWidth(float)
    void NGLESObject::glLineWidthx(int)
    void NGLESObject::glLoadIdentity(void)
    void NGLESObject::glLoadMatrixf(float const *)
    void NGLESObject::glLoadMatrixx(int const *)
    void NGLESObject::glLogicOp(unsigned int)
    void NGLESObject::glMaterialf(unsigned int,unsigned int,float)
    void NGLESObject::glMaterialfv(unsigned int,unsigned int,float const *)
    void NGLESObject::glMaterialx(unsigned int,unsigned int,int)
    void NGLESObject::glMaterialxv(unsigned int,unsigned int,int const *)
    void NGLESObject::glMatrixMode(unsigned int)
    void NGLESObject::glMultiTexCoord4f(unsigned int,float,float,float,float)
    void NGLESObject::glMultiTexCoord4x(unsigned int,int,int,int,int)
    void NGLESObject::glMultMatrixf(float const *)
    void NGLESObject::glMultMatrixx(int const *)
    void NGLESObject::glNormal3f(float,float,float)
    void NGLESObject::glNormal3x(int,int,int)
    void NGLESObject::glNormalPointer(unsigned int,int,void const *)
    void NGLESObject::glOrthof(float,float,float,float,float,float)
    void NGLESObject::glOrthox(int,int,int,int,int,int)
    void NGLESObject::glPixelStorei(unsigned int,int)
    void NGLESObject::glPointParameterf(unsigned int,float)
    void NGLESObject::glPointParameterfv(unsigned int,float const *)
    void NGLESObject::glPointParameterx(unsigned int,int)
    void NGLESObject::glPointParameterxv(unsigned int,int const *)
    void NGLESObject::glPointSizePointerOES(unsigned int,int,void const *)
    void NGLESObject::glPolygonOffset(float,float)
    void NGLESObject::glPolygonOffsetx(int,int)
    void NGLESObject::glPopMatrix(void)
    void NGLESObject::glPushMatrix(void)
    void NGLESObject::glRotatef(float,float,float,float)
    void NGLESObject::glRotatex(int,int,int,int)
    void NGLESObject::glSampleCoverage(float,unsigned char)
    void NGLESObject::glSampleCoveragex(int,unsigned char)
    void NGLESObject::glScalef(float,float,float)
    void NGLESObject::glScalex(int,int,int)
    void NGLESObject::glScissor(int,int,int,int)
    void NGLESObject::glShadeModel(unsigned int)
    void NGLESObject::glStencilFunc(unsigned int,int,unsigned int)
    void NGLESObject::glStencilMask(unsigned int)
    void NGLESObject::glStencilOp(unsigned int,unsigned int,unsigned int)
    void NGLESObject::glTexCoordPointer(int,unsigned int,int,void const *)
    void NGLESObject::glTexEnvf(unsigned int,unsigned int,float)
    void NGLESObject::glTexEnvfv(unsigned int,unsigned int,float const *)
    void NGLESObject::glTexEnvi(unsigned int,unsigned int,int)
    void NGLESObject::glTexEnviv(unsigned int,unsigned int,int const *)
    void NGLESObject::glTexEnvx(unsigned int,unsigned int,int)
    void NGLESObject::glTexEnvxv(unsigned int,unsigned int,int const *)
    void NGLESObject::glTexImage2D(unsigned int,int,class NBitmap *)
    void NGLESObject::glTexImage2D(unsigned int,int,class NCanvas *)
    void NGLESObject::glTexImage2D(unsigned int,int,class NCanvasRenderInfo *,int)
    void NGLESObject::glTexImage2D(unsigned int,int,class NOffscreenSurface *)
    void NGLESObject::glTexImage2D(unsigned int,int,enum NGLES_TEXTURE_PIXEL_FORMAT,int,int,int,unsigned int,enum NGLES_TEXTURE_PIXEL_TYPE,void const *)
    void NGLESObject::glTexParameterf(unsigned int,unsigned int,float)
    void NGLESObject::glTexParameterfv(unsigned int,unsigned int,float const *)
    void NGLESObject::glTexParameteri(unsigned int,unsigned int,int)
    void NGLESObject::glTexParameteriv(unsigned int,unsigned int,int const *)
    void NGLESObject::glTexParameterx(unsigned int,unsigned int,int)
    void NGLESObject::glTexParameterxv(unsigned int,unsigned int,int const *)
    void NGLESObject::glTexSubImage2D(unsigned int,int,int,int,int,int,class NCanvas *,int,int)
    void NGLESObject::glTexSubImage2D(unsigned int,int,int,int,int,int,class NCanvasRenderInfo *,int)
    void NGLESObject::glTexSubImage2D(unsigned int,int,int,int,int,int,enum NGLES_TEXTURE_PIXEL_FORMAT,enum NGLES_TEXTURE_PIXEL_TYPE,void const *)
    void NGLESObject::glTranslatef(float,float,float)
    void NGLESObject::glTranslatex(int,int,int)
    void NGLESObject::glVertexPointer(int,unsigned int,int,void const *)
    void NGLESObject::glViewport(int,int,int,int)
    ```

??? example "`NBitmap` — 74 members"

    ```
    class NBitmap & NBitmap::operator=(class NBitmap const &)
    double NBitmap::ResizeImageCubicFunc(double)
    double NBitmap::ResizeImageNaisekiForBicubic(double *,double *)
    enum NGL_BMP_INTERPOLATION_MODE NBitmap::GetInterpolationMode(void)
    enum NGL_BMP_PIXELFORMAT NBitmap::GetPixelFormat(void)
    int NBitmap::Animate(class NBitmapDrawParam *,class NBitmapDrawResult *)
    int NBitmap::Copy(class NBitmapCopyInfo &,int,int,int,int)
    int NBitmap::Draw(class NBitmapDrawParam *,class NBitmapDrawResult *)
    int NBitmap::DrawMain(class NBitmapDrawParam *,class NBitmapDrawResult *)
    int NBitmap::DrawMainBlend(class NBitmapDrawParam *,class NBitmapDrawResult *,class NBitmapBlockInfo *,int,int,int,unsigned long,int,int,unsigned long,unsigned long,int,enum NGL_BMP_INTERPOLATION_MODE,int)
    int NBitmap::FillTransparentPixel(int,int,int,int)
    int NBitmap::GetBitmapColor(struct tagNRGBQUAD *)
    int NBitmap::GetFileImage(class NBitmapGetFileImageParam *,unsigned char *)
    int NBitmap::GetFileImage(enum NGL_BMP_PIXELFORMAT,unsigned char *)
    int NBitmap::GetFileImageSize(class NBitmapGetFileImageParam *)
    int NBitmap::GetFileImageSize(enum NGL_BMP_PIXELFORMAT)
    int NBitmap::GetFileImageSub(struct tagNGL_IMG *,enum NGL_BMP_PIXELFORMAT,int,unsigned char *)
    int NBitmap::GetPaletteDataNum(struct tagBITMAPINFOHEADER &)
    int NBitmap::GetUGMContinuousDomain(void)
    int NBitmap::IsCacheAnimate(int,class NBitmapBlockInfo *,class NBitmapBlockInfo *)
    int NBitmap::IsCacheBitmap(int,class NBitmapBlockInfo *,class NBitmapBlockInfo *)
    int NBitmap::IsInterpolate(int,int,int,int,int,int,int,int)
    int NBitmap::IsNewUGMGetCheck(class NBitmapBlockInfoObjList const &,int,int,int,int,long,long *)
    int NBitmap::IsScale(int,int,int,int)
    int NBitmap::IsUgmLoad(void)const
    int NBitmap::Load(unsigned char const *,int,int,long,long)
    int NBitmap::LoadDIB(class NInputStream *,int,int,long,long)
    int NBitmap::LoadDIB(unsigned char const *,int,int,long,long)
    int NBitmap::LoadFile(class NAbstractFile &,class NString const &,int,int,int,long,long)
    int NBitmap::LoadFile(class NInputStream *,int,int,long,long)
    int NBitmap::LoadFile(unsigned char const *,int,int,long,long)
    int NBitmap::ResizeImageBiCubic(double,double,int *)
    int NBitmap::ResizeImageComCorrectValue(int,int)
    int NBitmap::ResizeImageLinarPolForBilinear(int,int,int,int,double,double)
    int NBitmap::Rotate(enum NGL_ROTATE_ANGLE)
    int NBitmap::SetBitmapColor(int,struct tagNRGBQUAD *,int)
    long NBitmap::GetHeight(void)
    long NBitmap::GetWidth(void)
    NBitmap::NBitmap(int)
    struct tagNGL_IMG * NBitmap::CreateImage(int,int,enum NGL_BMP_CREATEIMAGE_MODE)
    struct tagNGL_IMG * NBitmap::CreateImageMain(int,int,int,enum NGL_BMP_CREATEIMAGE_MODE)
    unsigned char const * NBitmap::GetImage(void)
    unsigned long * NBitmap::Aafa(unsigned long *,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long)
    unsigned long * NBitmap::BitBltA(unsigned long *,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long)
    unsigned long * NBitmap::BitBltA(unsigned long *,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long)
    unsigned long * NBitmap::GetAlphaUgmBuffer(class NBitmapDrawParam *,class NBitmapDrawResult *,int)
    unsigned long * NBitmap::GetCanvasUgmBuffer(class NCanvasBase *,unsigned long *,long,int)
    unsigned long * NBitmap::GetUgmBuffer(class NBitmapDrawParam *,class NBitmapDrawResult *,int)
    unsigned long * NBitmap::Polygon4A(unsigned long *,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long)
    virtual NBitmap::~NBitmap(void)
    virtual void NBitmap::LockUGM(void)
    virtual void NBitmap::UnlockUGM(void)
    void NBitmap::`default constructor closure'(void)
    void NBitmap::Dither(void)
    void NBitmap::Free(void)
    void NBitmap::LoadFromOffscreen32(class NOffscreenSurface const &,int,int,int,int,int,unsigned char)
    void NBitmap::MakeReduceImage(int,unsigned long *,unsigned long *,unsigned char const *,struct tagBITMAPINFOHEADER const *,long &,long &,long,long,unsigned char *)
    void NBitmap::MakeReduceImagePalette(unsigned char *,short,unsigned long *,unsigned char const *,struct tagBITMAPINFOHEADER const *,long &,long &,long,long)
    void NBitmap::ResizeImageBicubicMain(double,double,class NResizeImageParam const &,struct NGL_BMP_Pixel *)
    void NBitmap::ResizeImageBilinearMain(double,double,class NResizeImageParam const &,struct NGL_BMP_Pixel *)
    void NBitmap::ResizeImageComSetPixel(int,int,struct NGL_BMP_Pixel *,unsigned long *,unsigned char *)
    void NBitmap::ResizeImageGetPixelForBicubic(int,int,class NResizeImageParam const &,struct NGL_BMP_Pixel * * const)
    void NBitmap::ResizeImageGetPixelForBilinear(int,int,class NResizeImageParam const &,struct NGL_BMP_Pixel * * const)
    void NBitmap::ResizeImageGetPixelForNearestNeighbor(int,int,class NResizeImageParam const &,struct NGL_BMP_Pixel *)
    void NBitmap::ResizeImageMain(class NResizeImageParam const &,class NResizeImageResult *)
    void NBitmap::ResizeImageNearestNeighborMain(double,double,class NResizeImageParam const &,struct NGL_BMP_Pixel *)
    void NBitmap::Rotate(void *,long,long,long,enum NGL_ROTATE_ANGLE,void *,long,long)
    void NBitmap::SetImagePointer(struct tagNGL_IMG *)
    void NBitmap::SetInterpolationMode(enum NGL_BMP_INTERPOLATION_MODE)
    void NBitmap::SetUGMContinuousDomain(int)
    void NBitmap::UpdateAlphaUgmPtr(class NBitmapDrawParam *,class NBitmapDrawResult *,int)
    void NBitmap::UpdateCanvasUgmPtr(class NCanvasBase *,long *,int)
    void NBitmap::UpdateImage(void)
    void NBitmap::UpdateUgmPtr(class NBitmapDrawParam *,class NBitmapDrawResult *,int)
    ```

??? example "`NGraphicDevice` — 73 members"

    ```
    class NSurfaceFlipManager * NGraphicDevice::GetSurfFlipMng(void)
    class NUGMBlock * NGraphicDevice::GetUGMBlock(class NUGMBlockList *,long,long *,int)
    class NUGMBlock * NGraphicDevice::GetUGMFullBlock(class NUGMBlockList *,long,long *)
    class NUGMCanvasHead * NGraphicDevice::GetUGMCanvasHead(void)
    int NGraphicDevice::ConvertSymbolRecord(int,int *)
    int NGraphicDevice::CreateAndSetUserSymbols(int,int,unsigned char const *,int,class NPalette *)
    int NGraphicDevice::CreateMapSymbols(int,int,int,int const * const,class NPalette *)
    int NGraphicDevice::CreateUserSymbols(int,int,class NPalette *)
    int NGraphicDevice::CreateUserSymbols(int,int,int,int const * const,class NPalette *)
    int NGraphicDevice::GetAlphaSurfNoToAlphaPlainNo(int)
    int NGraphicDevice::GetDriverVersion(unsigned long,wchar_t *,unsigned long)
    int NGraphicDevice::GetMapSymbolDrawData(unsigned short,class NSymbolDrawBuffer &,class NColor const *,class NPalette *,int,int *)
    int NGraphicDevice::GetMapSymbolDrawInfo(unsigned short,class NSymbolDrawInfo &,int,int *)
    int NGraphicDevice::GetMapSymbolGroupID(unsigned short,int,int *,unsigned long *)
    int NGraphicDevice::GetMapSymbolOffset(unsigned short,int,int *,char *,char *)
    int NGraphicDevice::GetMapSymbolWidthHeight(unsigned short,int,int *,int *,int *)
    int NGraphicDevice::GetSurfnoFromWinType(enum NGL_WINDOW_TYPE)
    int NGraphicDevice::GetSurfNoToPlainNo(int)
    int NGraphicDevice::GetSystemMetrics(int)
    int NGraphicDevice::GetUserSymbolColorData(int,unsigned short,struct tagNRGBQUAD *)
    int NGraphicDevice::GetUserSymbolDrawData(int,unsigned short,class NSymbolDrawBuffer &,class NColor const *)
    int NGraphicDevice::GetUserSymbolDrawInfo(int,unsigned short,class NSymbolDrawInfo &)
    int NGraphicDevice::GetUserSymbolDrawMouseCursorData(int,unsigned short,unsigned char *)
    int NGraphicDevice::GetUserSymbolGroupID(int,unsigned long *)
    int NGraphicDevice::GetUserSymbolOffset(int,unsigned short,char *,char *)
    int NGraphicDevice::GetUserSymbolWidthHeight(int,unsigned short,int *,int *)
    int NGraphicDevice::HideLoaderPlain(void)
    int NGraphicDevice::InitializeMapSymbols(int)
    int NGraphicDevice::Is32bitDataFormat(int)
    int NGraphicDevice::IsStopRendering(void)
    int NGraphicDevice::SearchSymbolRecord(int,unsigned short,int *,int *,int *,int *)
    int NGraphicDevice::SetMapSymbol(int,unsigned short,class NDPMarkPtn *)
    int NGraphicDevice::SetRenderingMode(int,enum NGL_FLIP_TYPE)
    int NGraphicDevice::SetUserBrushPattern(unsigned char,unsigned char,unsigned char *,int)
    int NGraphicDevice::SetUserBrushPattern(unsigned char,unsigned char,unsigned char *,int,int,int const * const,class NPalette *)
    int NGraphicDevice::SetUserDRCSSymbol(int,unsigned short,int,int,unsigned char *,char,char)
    int NGraphicDevice::SetUserPenPattern(unsigned char,unsigned char *)
    int NGraphicDevice::SetUserSymbol(int,unsigned short,unsigned char *,char,char)
    int NGraphicDevice::StartTVVSyncStopEvent(void)
    int NGraphicDevice::WriteLogFile(unsigned short,unsigned short,int,unsigned char *)
    int NGraphicDevice::WriteLogFile(unsigned short,unsigned short,int,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long)
    int NGraphicDevice::WriteLogFile(unsigned short,unsigned short,unsigned long,unsigned long,unsigned long,wchar_t *)
    NGraphicDevice::NGraphicDevice(void)
    static class NGraphicDevice * NGraphicDevice::Instance(void)
    struct NGT_PATTERN_INFO * NGraphicDevice::GetUserBrushPattern(unsigned char,unsigned char)
    struct NGT_PATTERN_INFO * NGraphicDevice::GetUserPenPattern(unsigned char)
    struct NGT_PATTERN_INFO volatile * NGraphicDevice::GetSystemBrushPattern(unsigned char)
    struct NGT_PATTERN_INFO volatile * NGraphicDevice::GetSystemPenPattern(unsigned char)
    struct tagNGT_MAP_SYMB_INFO * NGraphicDevice::AllocMapSymbolInfo(void)
    struct tagNGT_MAP_SYMB_INFO * NGraphicDevice::OpenMapSymbolInfo(void)
    unsigned long NGraphicDevice::GetWindowId(void)
    unsigned long NGraphicDevice::UpdateWorkArea(int,int)
    virtual NGraphicDevice::~NGraphicDevice(void)
    void NGraphicDevice::AdjustDisplayPosition(int,int,int)
    void NGraphicDevice::ClearMapSymbols(int)
    void NGraphicDevice::ClearMapSymbols(void)
    void NGraphicDevice::ClearUserSymbols(int)
    void NGraphicDevice::ClearUserSymbolsImmediately(int)
    void NGraphicDevice::DumpUgmUsageInfo(void)
    void NGraphicDevice::DumpUgmUsageInfoSub(void)
    void NGraphicDevice::FreeMapSymbolInfo(void)
    void NGraphicDevice::FreeUGMBlocks(class NUGMBlockList *)
    void NGraphicDevice::FreeUGMCanvasHead(class NUGMCanvasHead *)
    void NGraphicDevice::GetMapSymbolInfo(unsigned short,int,int *,int *)
    void NGraphicDevice::InitializeUGMBlocks(void)
    void NGraphicDevice::LockMapSymbol(void)
    void NGraphicDevice::NotifyChangePaletteUserSymbol(int)
    void NGraphicDevice::SetDisplayOffset(int,int,int)
    void NGraphicDevice::SetDispShow(struct NGT_SURFACE_DATA volatile *,struct tagNGT_WINDOW_FLIP_INFO *)
    void NGraphicDevice::SetPatternOffset(int,int)
    void NGraphicDevice::SurfaceClip(int,int,int,int,int)
    void NGraphicDevice::UnlockMapSymbol(void)
    void NGraphicDevice::WaitForVSYNC(void)
    ```

??? example "`NJpeg` — 72 members"

    ```
    class NJpegHuffmanTree * NJpeg::jpeg_create_huffman_tree(void)
    enum NImage::Status NJpeg::MakeBitmap(class NBitmap *,long,long)
    int NJpeg::can_decode_HW(void)
    int NJpeg::GetSOFNumber(void)
    int NJpeg::IncrementBuffPointer(void)
    int NJpeg::make_line_rgb_image_progressive(void)
    int NJpeg::make_rgb_image_progressive(struct tagNGL_IMG *)
    int NJpeg::make_rgb_image_progressive_reduced(struct tagNGL_IMG *)
    int NJpeg::SkipAddr(int)
    long NJpeg::decode_8x8_block(int,short *)
    long NJpeg::decode_a_MCU(short * * const)
    long NJpeg::decode_AC_refine(int,short *)
    long NJpeg::decode_DC_refine(int,short *)
    long NJpeg::decode_huffman_tree(class NJpegHuffmanTree *)
    long NJpeg::decode_image_progressive(void)
    long NJpeg::decode_line_image_progressive(void)
    long NJpeg::decode_progressive(struct tagNGL_IMG *)
    long NJpeg::decode_progressive_reduced(struct tagNGL_IMG *)
    long NJpeg::dispatch_method_decodes_8x8_block(int,short *)
    long NJpeg::find_component_index(int)
    long NJpeg::jpeg_alloc_temp_memory(void)
    long NJpeg::jpeg_analysis_dht(long)
    long NJpeg::jpeg_analysis_dqt(long)
    long NJpeg::jpeg_analysis_frame(void)
    long NJpeg::jpeg_analysis_marker(void)
    long NJpeg::jpeg_analysis_scan(void)
    long NJpeg::jpeg_decode_1huffman_code(long,long)
    long NJpeg::jpeg_decode_huffman_block(long)
    long NJpeg::jpeg_decode_mcu(void)
    long NJpeg::jpeg_do_analysis(void)
    long NJpeg::jpeg_do_analysis_for_decode(void)
    long NJpeg::jpeg_do_decode_image(struct tagNGL_IMG *)
    long NJpeg::jpeg_do_decode_image_HW(struct tagNGL_IMG *)
    long NJpeg::jpeg_do_decode_reduced_image(struct tagNGL_IMG *)
    long NJpeg::jpeg_do_decode_reduced_image_HW(struct tagNGL_IMG *)
    long NJpeg::jpeg_get_1bit(void)
    long NJpeg::jpeg_get_bits(long)
    long NJpeg::process_restart_marker(void)
    long NJpeg::process_segments(void)
    long NJpeg::segment_startOfFrame2(void)
    long NJpeg::segment_startOfFrame2_work(void)
    long NJpeg::segment_startOfFrame_sub(void)
    long NJpeg::segment_startOfScan(void)
    NJpeg::NJpeg(class NAbstractFile &,class NString const &,int)
    NJpeg::NJpeg(unsigned char *,long)
    short NJpeg::read_coeff(int)
    unsigned char * NJpeg::GetCurrentAddr(void)
    unsigned char NJpeg::jpeg_get_byte(void)
    unsigned char NJpeg::jpeg_get_marker(void)
    unsigned long NJpeg::AvoidTransChromakey(unsigned long)
    unsigned short NJpeg::jpeg_get_word(void)
    virtual enum NImage::Status NJpeg::GetLogicalSize(int *,int *)
    virtual enum NImage::Status NJpeg::MakeBitmap(class NBitmap *)
    virtual NJpeg::~NJpeg(void)
    void NJpeg::CancelMakeBitmap(void)
    void NJpeg::construct_image(void)
    void NJpeg::dequantize(int,short *)
    void NJpeg::jpeg_average_rgb_image(struct tagNGL_IMG *,long)
    void NJpeg::jpeg_chen_wangs_idct(void)
    void NJpeg::jpeg_chen_wangs_idct_progressive(short *)
    void NJpeg::jpeg_chen_wangs_idctcol(short *)
    void NJpeg::jpeg_chen_wangs_idctrow(short *)
    void NJpeg::jpeg_delete_all_huffman_trees(void)
    void NJpeg::jpeg_delete_huffman_trees(class NJpegHuffmanTree *)
    void NJpeg::jpeg_delete_temp_memory(void)
    void NJpeg::jpeg_free_huffman_tree(class NJpegHuffmanTree *)
    void NJpeg::jpeg_init(void)
    void NJpeg::jpeg_make_lines_rgb_image(struct tagNGL_IMG *,long,long)
    void NJpeg::jpeg_make_rgb_image(struct tagNGL_IMG *,long,long)
    void NJpeg::jpeg_reduce_rgb_image(struct tagNGL_IMG *,long,long,long *)
    void NJpeg::segment_defineRestartInterval(void)
    void NJpeg::SetCurrentAddr(int)
    ```

??? example "`NGif` — 49 members"

    ```
    enum NImage::Status NGif::FirstImage(void)
    enum NImage::Status NGif::GetCurrentImageStatus(short *,short *)const
    enum NImage::Status NGif::GetDisposalMethod(short *)
    enum NImage::Status NGif::GetInterval(int *)
    enum NImage::Status NGif::GetLoopCount(int *)
    enum NImage::Status NGif::GetPixelAspectRatio(short *)
    enum NImage::Status NGif::GetPosition(int *,int *,int *,int *)
    enum NImage::Status NGif::IncompleteDataStatus(void)
    enum NImage::Status NGif::MakeBitmap(class NBitmap *,int)
    enum NImage::Status NGif::NextImage(void)
    enum NImage::Status NGif::ReadApplication(void)
    enum NImage::Status NGif::ReadBlock(unsigned char *,unsigned char *,class NBitmap *,int)
    enum NImage::Status NGif::ReadComment(void)
    enum NImage::Status NGif::ReadGraphicControl(void)
    enum NImage::Status NGif::ReadHead(void)
    enum NImage::Status NGif::ReadImage(class NBitmap *,int)
    enum NImage::Status NGif::ReadLZW(class NBitmap *)
    enum NImage::Status NGif::ReadPlainText(void)
    enum NImage::Status NGif::ReadTableBasedImage(class NBitmap *,int)
    enum NImage::Status NGif::UpdateBaseBitmap(class NBitmap *)
    enum NImage::Status NGif::UserInputFlag(int *)
    int NGif::CopyBitmap(class NBitmap *,class NBitmap *)
    int NGif::CreateNLZW(unsigned char,unsigned char *,long)
    int NGif::GetArrayData(unsigned char *,int)
    int NGif::GetInterlaceScanlineOffset(int)const
    int NGif::GetInterlaceScanlineSkip(int)const
    int NGif::GetMemoryStatus(void)
    int NGif::GetUcharData(unsigned char &)
    int NGif::OverwriteBitmap(class NBitmap *,class NBitmap *)
    int NGif::SkipAddr(int,int)
    int NGif::UnderwriteBitmap(class NBitmap *,class NBitmap *)
    NGif::NGif(class NAbstractFile &,class NString const &,int)
    NGif::NGif(unsigned char *,long)
    static bool NGif::InitializeGlobalColorTableDefault(void)
    unsigned long * NGif::GetLine(struct tagNGL_IMG *,int,int)
    unsigned long NGif::ConvNotTransChromakey(unsigned char *)
    unsigned long NGif::GetRGB(struct tagNGL_IMG *,long,long)
    virtual enum NImage::Status NGif::GetLogicalSize(int *,int *)
    virtual enum NImage::Status NGif::GetMemorySize(long *)
    virtual enum NImage::Status NGif::MakeBitmap(class NBitmap *)
    virtual NGif::~NGif(void)
    void NGif::CancelMakeBitmap(void)
    void NGif::DestroyNLZW(void)
    void NGif::Initialize(void)
    void NGif::InitializeImage(void)
    void NGif::PrintGlobalColorTable(void)
    void NGif::PrintInformation(void)
    void NGif::PrintLocalColorTable(void)
    void NGif::SetRGB(struct tagNGL_IMG *,long,long,unsigned long)
    ```

??? example "`NFontDraw` — 45 members"

    ```
    int NFontDraw::CalcDrawTextSize(class NCalcDrawTextParam const &,class NCalcDrawTextResult *)
    int NFontDraw::CalcDrawTextSize(class NString const &,int,int,int,int,int *,int *,int *)
    int NFontDraw::CalcDrawTextSizeArabic(class NCalcDrawTextParam const &,class NCalcDrawTextResult *,int,int)
    int NFontDraw::CheckArabicCharacterIncluded(class NString const &)
    int NFontDraw::CreateAlphaMap(unsigned char *,int,int,class NString const &,int,int,int,enum NGL_DRAW_TEXT_KIND,int,int)
    int NFontDraw::DrawTextComputeAndAddOffs(class NFontSurveyInfo const *,unsigned long,int *,int *)
    int NFontDraw::IsFirstCharacterArabic(class NString const &)
    NFontDraw::NFontDraw(void *,unsigned long,unsigned long)
    NFontDraw::NFontDraw(void)
    virtual int NFontDraw::CalcDrawTextLength(class NString const &,int,int)
    virtual int NFontDraw::CalcDrawTextLengthArabic(class NString const &,int,int,int,int)
    virtual NFontDraw::~NFontDraw(void)
    virtual void NFontDraw::DrawTextArabic(class NString const &,int,int,class NColor const &)
    virtual void NFontDraw::DrawTextArabic(class NString const &,int,int,class NColor const &,unsigned long,int,int)
    virtual void NFontDraw::DrawTextArabic(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,int)
    virtual void NFontDraw::DrawTextArabic(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *,int,int)
    virtual void NFontDraw::DrawTextArabicC(class NString const &,int,int,class NColor const &)
    virtual void NFontDraw::DrawTextArabicC(class NString const &,int,int,class NColor const &,unsigned long,int,int)
    virtual void NFontDraw::DrawTextArabicC(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,int)
    virtual void NFontDraw::DrawTextArabicC(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *,int,int)
    virtual void NFontDraw::DrawTextArabicR(class NString const &,int,int,class NColor const &)
    virtual void NFontDraw::DrawTextArabicR(class NString const &,int,int,class NColor const &,unsigned long,int,int)
    virtual void NFontDraw::DrawTextArabicR(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,int)
    virtual void NFontDraw::DrawTextArabicR(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *,int,int)
    virtual void NFontDraw::DrawTextC(class NString const &,int,int,class NColor const &)
    virtual void NFontDraw::DrawTextR(class NString const &,int,int,class NColor const &)
    virtual void NFontDraw::DrawTextW(class NString const &,int,int,class NColor const &)
    virtual void NFontDraw::DrawTextW(class NString const &,int,int,class NColor const &,unsigned long)
    virtual void NFontDraw::DrawTextW(class NString const &,int,int,int,int,class NColor const &,unsigned long)
    virtual void NFontDraw::DrawTextW(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *)
    virtual void NFontDraw::SelectObject(class NFont *)
    virtual void NFontDraw::SetAlpha(unsigned char)
    virtual void NFontDraw::SetReplaceCharacter(unsigned short,unsigned char)
    virtual void NFontDraw::SetTextAngle(int)
    virtual void NFontDraw::SetTextSpacing(char)
    void NFontDraw::CalcDrawTextSize(class NString const &,int *,int *,int *,int *,int *,int *)
    void NFontDraw::CalcDrawTextSizeArabic(class NString const &,int *,int *,int,int)
    void NFontDraw::ChangeModeCalcDrawTextSize(enum NGL_MODE_CALCDRAWTEXT)
    void NFontDraw::ClearClip(void)
    void NFontDraw::DrawTextSub(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *,enum NGL_DRAW_TEXT_KIND,int,int)
    void NFontDraw::DrawTextToBuffer(int,int,int,struct tagNPOINT const *,class NColor const &)
    void NFontDraw::GetArabicCharacter(class NString const &,class NString *,int)
    void NFontDraw::SetAlphaToBuffer(void *,int,int,void *,int,int,int,int)
    void NFontDraw::SetClip(int,int,int,int)
    void NFontDraw::SetData(void *,int,int,void *,int,int,int,int,class NColor const &)
    ```

??? example "`NTransformCanvas` — 44 members"

    ```
    int NTransformCanvas::AnimateBitmap(class NBitmap &,class NColor const &,int,int,int,int,int,int)
    int NTransformCanvas::AnimateBitmap(class NBitmap &,class NColor const &,int,int,int,int,int,int,int,int,int)
    int NTransformCanvas::AnimateBitmap(class NBitmap &,int,int,int,int,int,int)
    int NTransformCanvas::AnimateBitmap(class NBitmap &,int,int,int,int,int,int,int,int,int)
    int NTransformCanvas::DrawSymbolSub(class NSymbol &,int,int,int,int,class NColor const *)
    int NTransformCanvas::SetTransform(class NTransformParam const &)
    NTransformCanvas::NTransformCanvas(int,int,int,wchar_t const *)
    NTransformCanvas::NTransformCanvas(int,int,wchar_t const *)
    virtual int NTransformCanvas::DrawPreMultiAlphaSymbol(class NSymbol &,int,int)
    virtual int NTransformCanvas::DrawSymbol(class NSymbol &,int,int)
    virtual int NTransformCanvas::DrawSymbol(class NSymbol &,int,int,class NColor const &)
    virtual int NTransformCanvas::DrawSymbol(class NSymbol &,int,int,int,int)
    virtual int NTransformCanvas::DrawSymbol(class NSymbol &,int,int,int,int,class NColor const &)
    virtual int NTransformCanvas::GetCanvasNum(void)
    virtual int NTransformCanvas::GetCanvasType(void)
    virtual NTransformCanvas::~NTransformCanvas(void)
    virtual void NTransformCanvas::Arc(int,int,int,int,int,int,int,int)
    virtual void NTransformCanvas::BltSurface(int,int,int,int,class NOffscreenSurface *,int,int,int,int)
    virtual void NTransformCanvas::BltSurface(int,int,int,int,class NOffscreenSurface *,int,int,int,int,int,int)
    virtual void NTransformCanvas::Chord(int,int,int,int,int,int,int,int)
    virtual void NTransformCanvas::Clear(void)
    virtual void NTransformCanvas::DrawTextC(class NString const &,int,int,class NColor const &)
    virtual void NTransformCanvas::DrawTextR(class NString const &,int,int,class NColor const &)
    virtual void NTransformCanvas::DrawTextW(class NString const &,int,int,class NColor const &)
    virtual void NTransformCanvas::DrawTextW(class NString const &,int,int,class NColor const &,unsigned long)
    virtual void NTransformCanvas::DrawTextW(class NString const &,int,int,int,int,class NColor const &,unsigned long)
    virtual void NTransformCanvas::DrawTextW(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *)
    virtual void NTransformCanvas::DrawTextW(class NString const &,int,int,int,int,unsigned long,int,struct tagNPOINT const *,class NColor const *)
    virtual void NTransformCanvas::IncCanvasNum(void)
    virtual void NTransformCanvas::Polyline(struct tagNPOINT *,int)
    virtual void NTransformCanvas::Polyline(struct tagNPOINT *,int,int,int)
    virtual void NTransformCanvas::RoundRect(int,int,int,int,int,int)
    virtual void NTransformCanvas::SetPixel(int,int,class NColor const &)
    virtual wchar_t * NTransformCanvas::GetCanvasName(void)
    void NTransformCanvas::ChangeTransform(int,class NTransformParam const &)
    void NTransformCanvas::ChangeTransformForRef(int,class NTransformParam const &)
    void NTransformCanvas::DisableTransform(void)
    void NTransformCanvas::DrawBitmap(class NBitmap &,class NColor const &,int,int,int,int,int,int)
    void NTransformCanvas::DrawBitmap(class NBitmap &,class NColor const &,int,int,int,int,int,int,int,int,int)
    void NTransformCanvas::DrawBitmap(class NBitmap &,int,int,int,int,int,int)
    void NTransformCanvas::DrawBitmap(class NBitmap &,int,int,int,int,int,int,int,int,int)
    void NTransformCanvas::DrawTextSub(class NString const &,int,int,int,int,class NColor const &,unsigned long,int,struct tagNPOINT const *,class NColor const *,enum NGL_DRAW_TEXT_KIND,int,int)
    void NTransformCanvas::Initialize(int,int,int,wchar_t const *)
    void NTransformCanvas::SetGTROFSR(int,int)
    ```

??? example "`NUGM` — 39 members"

    ```
    class NUGMBlock * NUGM::GetBlock(unsigned long,int)
    class NUGMCanvasHead * NUGM::GetCanvas(int)
    class NUGMCanvasHead * NUGM::GetEmptyCanvas(void)
    int NUGM::GetCanvasHeadCnt(void)
    int NUGM::GetLog(struct RGXLogMem *,unsigned long)
    int NUGM::GetLogSize(void)
    int NUGM::GetMaxCanvasHeadCnt(void)
    int NUGM::GetUsedCanvasHeadCnt(void)
    int NUGM::SetUGMLogCmd(unsigned long,unsigned long)
    NUGM::NUGM(void)
    NUGM::~NUGM(void)
    static class NUGM & NUGM::getInstance(void)
    static void NUGM::deleteInstance(void)
    struct RGX_Memory NUGM::Alloc(unsigned long,int)
    unsigned long NUGM::GetCanvasHeadSize(void)
    unsigned long NUGM::GetDLAreaSize(void)
    unsigned long NUGM::GetPhyAdr(void)
    unsigned long NUGM::GetPhyCanvasHeadAdr(int)
    unsigned long NUGM::GetPhyRenderingStartAdr(void)
    unsigned long NUGM::GetPhySystemBrushPatternAdr(void)
    unsigned long NUGM::GetPhySystemPenPatternAdr(void)
    unsigned long NUGM::GetPhyTRAPAdr(void)
    unsigned long NUGM::GetPhyWorkAreaAdr(void)
    unsigned long NUGM::GetRenderingStartAdr(void)
    unsigned long NUGM::GetSize(void)
    unsigned long NUGM::GetSystemBrushPatternAdr(void)
    unsigned long NUGM::GetSystemPenPatternAdr(void)
    unsigned long NUGM::GetTRAPAdr(void)
    unsigned long NUGM::GetTrapSize(void)
    unsigned long NUGM::GetUsedDLSize(void)
    unsigned long NUGM::GetWorkAreaSize(void)
    void NUGM::Free(class NUGMBlock *)
    void NUGM::Initialize(unsigned long,unsigned long)
    void NUGM::Lock(void)
    void NUGM::OpenFixed(void)
    void NUGM::ReleaseCanvas(class NUGMCanvasHead *)
    void NUGM::Reserve(unsigned long,unsigned long)
    void NUGM::Unlock(void)
    void NUGM::UpdateWorkArea(unsigned long)
    ```

??? example "`NPng` — 35 members"

    ```
    enum NImage::Status NPng::FilterRow(void)
    enum NImage::Status NPng::GetCurrentImageStatus(short *,short *)
    enum NImage::Status NPng::GetPixelAspectRatio(short *)
    enum NImage::Status NPng::InterlaceInflate(class NBitmap *,struct tagNGL_IMG *,class NPngReduce *)
    enum NImage::Status NPng::MakeBitmap(class NBitmap *,long,long)
    enum NImage::Status NPng::MakeBitmapInternal(class NBitmap *,long,long)
    enum NImage::Status NPng::SetInterlacePath(int)
    enum NPng::FormatChkStatus NPng::GetArrayData(unsigned char *,int)
    enum NPng::FormatChkStatus NPng::GetUcharData(unsigned char &)
    enum NPng::FormatChkStatus NPng::GetUintData(unsigned int &)
    enum NPng::FormatChkStatus NPng::GetUshortData(unsigned short &)
    enum NPng::FormatChkStatus NPng::PngFormatChk(void)
    enum NPng::FormatChkStatus NPng::SkipAddr(int)
    int NPng::CreateNZlib(unsigned char *,long)
    int NPng::IsInterlace(void)
    int NPng::IsTrans(void)
    int NPng::IstRNS(void)
    int NPng::PngIDATinfoGet(void)
    int NPng::PngPLTEinfoGet(void)
    int NPng::PngTRNSinfoGet(void)
    NPng::NPng(class NAbstractFile &,class NString const &,int)
    NPng::NPng(unsigned char *,long)
    static unsigned long NPng::GetTrans(void)
    unsigned char * NPng::ExpandBlockForAlphaMap(unsigned char *)
    unsigned long * NPng::ExpandBlock(unsigned long *)
    unsigned long NPng::ConvNotTransChroma(unsigned long)
    virtual enum NImage::Status NPng::GetLogicalSize(int *,int *)
    virtual enum NImage::Status NPng::MakeBitmap(class NBitmap *)
    virtual NPng::~NPng(void)
    void NPng::CancelMakeBitmap(void)
    void NPng::CopyRow(unsigned char *,unsigned long *,unsigned char *)
    void NPng::DestroyNZlib(void)
    void NPng::FillRect(unsigned long,struct tagNGL_IMG *)
    void NPng::Initialize(void)
    void NPng::InitializeImage(void)
    ```

??? example "`NGraphicSystem` — 34 members"

    ```
    class NGraphicSystem & NGraphicSystem::operator=(class NGraphicSystem const &)
    int NGraphicSystem::CreateAndSetUserSymbols(int,int,unsigned char const *,int,class NPalette *)
    int NGraphicSystem::CreateMapSymbols(int,int,int,int const * const,class NPalette *)
    int NGraphicSystem::CreateUserSymbols(int,int,class NPalette *)
    int NGraphicSystem::CreateUserSymbols(int,int,int,int const * const,class NPalette *)
    int NGraphicSystem::GetDriverVersion(unsigned long,wchar_t *,unsigned long)
    int NGraphicSystem::GetSystemMetrics(int)
    int NGraphicSystem::HideLoaderPlain(void)
    int NGraphicSystem::InitializeMapSymbols(int)
    int NGraphicSystem::IsStopRendering(void)
    int NGraphicSystem::RestartRendering(void)
    int NGraphicSystem::SetBrushPattern(unsigned char,unsigned char,unsigned char *,int)
    int NGraphicSystem::SetBrushPattern(unsigned char,unsigned char,unsigned char *,int,int,int const * const,class NPalette *)
    int NGraphicSystem::SetImodeFontColor(struct tagNRGBQUAD *)
    int NGraphicSystem::SetMapSymbol(int,unsigned short,class NDPMarkPtn *)
    int NGraphicSystem::SetNcmContrastBlackLevel(int,int,int)
    int NGraphicSystem::SetNcmHueSat(int,int,int)
    int NGraphicSystem::SetPenPattern(unsigned char,unsigned char *)
    int NGraphicSystem::SetUserDRCSSymbol(int,unsigned short,int,int,unsigned char *,char,char)
    int NGraphicSystem::SetUserSymbol(int,unsigned short,unsigned char *,char,char)
    int NGraphicSystem::StartTVVSyncStopEvent(void)
    int NGraphicSystem::StopRendering(enum NGL_FLIP_TYPE)
    NGraphicSystem::NGraphicSystem(class NGraphicSystem const &)
    NGraphicSystem::NGraphicSystem(void)
    virtual NGraphicSystem::~NGraphicSystem(void)
    void NGraphicSystem::AdjustDisplayPosition(int,int,int)
    void NGraphicSystem::ClearMapSymbols(int)
    void NGraphicSystem::ClearMapSymbols(void)
    void NGraphicSystem::ClearUserSymbols(int)
    void NGraphicSystem::ClearUserSymbolsImmediately(int)
    void NGraphicSystem::NotifyChangePaletteUserSymbol(int)
    void NGraphicSystem::SetPatternOffset(int,int)
    void NGraphicSystem::SetUGMLogParam(unsigned long)
    void NGraphicSystem::WaitForVSYNC(void)
    ```

??? example "`NProcWindowCanvas` — 29 members"

    ```
    int NProcWindowCanvas::CaptureGdiSurface(unsigned long,int)
    int NProcWindowCanvas::CapturePrimarySurface(unsigned long,int,enum NGT_CAPTURE_KIND,int,unsigned long)
    int NProcWindowCanvas::CaptureSub(unsigned long,enum NGT_CAPTURE_KIND,unsigned long)
    int NProcWindowCanvas::CaptureVideoSurface(unsigned long,unsigned long,int,unsigned long)
    int NProcWindowCanvas::CheckDisplayForCapture(enum NGraphicsSurfaceKind,int)
    int NProcWindowCanvas::GetStrideX(void)
    int NProcWindowCanvas::GetStrideY(void)
    int NProcWindowCanvas::GetSurfNo(void)
    int NProcWindowCanvas::MakeAlphaMap(unsigned long,unsigned long,unsigned long,unsigned long)
    int NProcWindowCanvas::MakeUgmCommandForCapture(int,int,int,int,int,int,int,int,int,int,unsigned long *)
    int NProcWindowCanvas::RenderingStartForCapture(unsigned long)
    NProcWindowCanvas::NProcWindowCanvas(int,class NOffscreenSurface *)
    virtual int NProcWindowCanvas::GetCanvasNum(void)
    virtual int NProcWindowCanvas::GetCanvasType(void)
    virtual NProcWindowCanvas::~NProcWindowCanvas(void)
    virtual void NProcWindowCanvas::Clear(void)
    virtual void NProcWindowCanvas::IncCanvasNum(void)
    virtual wchar_t * NProcWindowCanvas::GetCanvasName(void)
    void NProcWindowCanvas::BltDispImage(int,int,int,int,int,int)
    void NProcWindowCanvas::Capture(unsigned long,unsigned long)
    void NProcWindowCanvas::Copy(struct NGT_WINDOW_DATA *)
    void NProcWindowCanvas::Flip(struct tagNGT_WINDOW_FLIP_INFO &)
    void NProcWindowCanvas::Flush(struct tagNGT_WINDOW_FLIP_INFO &)
    void NProcWindowCanvas::Initialize(int,class NOffscreenSurface *)
    void NProcWindowCanvas::Render(class NCanvasRenderInfo * const,int,class NDirectRenderInfo *)
    void NProcWindowCanvas::SetRendering(struct tagNGT_WINDOW_FLIP_INFO *,struct STioctl_dtd_rendering_in *)
    void NProcWindowCanvas::SetRenderingDisp(int,int volatile *,int *)
    void NProcWindowCanvas::StopRendering(void)
    void NProcWindowCanvas::WaitFor2DRenderingDone(void)
    ```

??? example "`NCanvasBase` — 28 members"

    ```
    int NCanvasBase::GetLocalClip(class NRect &)
    int NCanvasBase::GetLocalClip(int,class NRect &)
    int NCanvasBase::GetLocalClipSetNum(void)
    int NCanvasBase::GetNewUGMBlock(long,long,long *)
    int NCanvasBase::GetNewUGMFullBlock(long,long,long *)
    int NCanvasBase::RemoveCopyJump(void)
    int NCanvasBase::UpdateUGMBlockHeaderFix(int,int)
    long * NCanvasBase::GetUGM(long,long)
    NCanvasBase::NCanvasBase(int,int,int,int,int,wchar_t const *)
    NCanvasBase::NCanvasBase(int,int,int,int,wchar_t const *)
    NCanvasBase::NCanvasBase(int,int,wchar_t const *)
    NCanvasBase::NCanvasBase(void)
    unsigned long NCanvasBase::RegisterOnUGM(unsigned char *,unsigned long,unsigned long *)
    unsigned long NCanvasBase::SetDLforCopy(int,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,unsigned long,unsigned long *,unsigned long *)
    virtual int NCanvasBase::Blt_3DTRI(int,int,int,int,unsigned long,int,int,int,int,int,int,int,unsigned char,int,int,int,int,int)
    virtual NCanvasBase::~NCanvasBase(void)
    virtual void NCanvasBase::Clear(void)
    virtual void NCanvasBase::Flush(void)
    void NCanvasBase::AddLocalOffset(class NRect *,class NRect const &)
    void NCanvasBase::ClearSub(void)
    void NCanvasBase::EndLocalClip(void)
    void NCanvasBase::Initialize(int,int,int,int,int,wchar_t const *)
    void NCanvasBase::SetCanvasName(wchar_t const *)
    void NCanvasBase::SetCopyRet(void)
    void NCanvasBase::SetJumpToHead(void)
    void NCanvasBase::SetLCOFS(long,long)
    void NCanvasBase::StartLocalClip(int,int,int,int)
    void NCanvasBase::UpdateDLforCopy(struct tagNPOINT const &,class NRect &)
    ```

??? example "`NAlphaCanvas` — 26 members"

    ```
    int NAlphaCanvas::CheckCanvasCopy(class NAlphaCanvas *)
    int NAlphaCanvas::IsSameCanvasChildren(class NAlphaCanvas *)
    int NAlphaCanvas::IsWinCopiedRootCanvas(void)
    NAlphaCanvas::NAlphaCanvas(class NCanvas *)
    NAlphaCanvas::NAlphaCanvas(void)
    unsigned long NAlphaCanvas::SetDLforCopy(int,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,long,unsigned long *,unsigned long *)
    virtual class NAlphaWindowCanvas * NAlphaCanvas::ToAlphaWindowCanvas(void)
    virtual int NAlphaCanvas::GetBufferMode(void)
    virtual int NAlphaCanvas::GetCanvasNum(void)
    virtual int NAlphaCanvas::GetCanvasType(void)
    virtual int NAlphaCanvas::GetHeight(void)
    virtual int NAlphaCanvas::GetOffsetX(void)
    virtual int NAlphaCanvas::GetOffsetY(void)
    virtual int NAlphaCanvas::GetWidth(void)
    virtual NAlphaCanvas::~NAlphaCanvas(void)
    virtual void NAlphaCanvas::CanvasRemove(class NAlphaCanvas *)
    virtual void NAlphaCanvas::Clear(void)
    virtual void NAlphaCanvas::Copy(int,int,int,int,class NAlphaCanvas *,int,int)
    virtual void NAlphaCanvas::Flush(void)
    virtual void NAlphaCanvas::IncCanvasNum(void)
    virtual wchar_t * NAlphaCanvas::GetCanvasName(void)
    void NAlphaCanvas::DrawTextStrikeOutLine(int,int,int,int,unsigned long,class NFontSurveyInfo)
    void NAlphaCanvas::DrawTextSubUGM(int,int,int,struct tagNPOINT const *,int,int,int,int)
    void NAlphaCanvas::DrawTextUnderLine(int,int,int,int,unsigned long,class NFontSurveyInfo)
    void NAlphaCanvas::Initialize(int,int,int,int,int,wchar_t const *)
    void NAlphaCanvas::UpdateClipingRange(void)
    ```

??? example "`NSurface` — 25 members"

    ```
    class N3DDevice * NSurface::Get3DDevice(void)
    class NGLESObject * NSurface::GetGLESObject(void)
    int NSurface::GetHeight(void)
    int NSurface::GetStride(void)
    int NSurface::GetStrideX(void)
    int NSurface::GetStrideY(void)
    int NSurface::GetWidth(void)
    int NSurface::MakeCurrent(void)
    NSurface::NSurface(void)
    unsigned long NSurface::GetCurrent3DRenderAddress(void)
    unsigned long NSurface::GetCurrentDisplayingAddress(void)
    virtual NSurface::~NSurface(void)
    void * NSurface::GetDisplay(void)
    void NSurface::DrawBitmap(class NBitmap &,int,int,int,int,int,int)
    void NSurface::FlipLock(void)
    void NSurface::FlipUnLock(void)
    void NSurface::Release3DDevice(void)
    void NSurface::ReleaseGLESObject(class NGLESObject *)
    void NSurface::Render2DCanvas(class NCanvasRenderInfo * const,int)
    void NSurface::Render2DCanvas(int,int,int,int,class NCanvas *,int,int)
    void NSurface::RenderGLESObject(class NGLESObject *)
    void NSurface::RenderGLESObjects(int,class NGLESObject * *)
    void NSurface::UnBindContext(void)
    void NSurface::WaitFor2DRenderingDone(void)
    void NSurface::WaitFor3DRenderingDone(void)
    ```

??? example "`NColor` — 24 members"

    ```
    class NColor & NColor::operator=(class NColor const &)
    int NColor::IsSameColor(int,int,int,int,int,int)const
    int NColor::IsSameColor(unsigned long)const
    int NColor::IsSameColor16(int,int,int)const
    int NColor::IsSameColor16(unsigned long)const
    int NColor::IsSameDefault(void)const
    long NColor::GetDistance(int,int,int)const
    NColor::NColor(class NColor const &)
    NColor::NColor(int,int,int)
    NColor::NColor(void)
    NColor::operator struct tagRGBQUAD(void)
    NColor::operator unsigned long(void)
    NColor::operator unsigned short(void)
    static unsigned long NColor::GetDefault(void)
    unsigned char NColor::GetB(void)const
    unsigned char NColor::GetG(void)const
    unsigned char NColor::GetR(void)const
    unsigned long NColor::GetRGBDWord(void)const
    virtual NColor::~NColor(void)
    void NColor::Copy(class NColor &)
    void NColor::GetRGB(int *,int *,int *)const
    void NColor::Set(int,int,int)
    void NColor::Set(unsigned long)
    void NColor::SetDefault(void)
    ```

??? example "`N3DXMATRIX` — 23 members"

    ```
    class N3DXMATRIX & N3DXMATRIX::operator*=(class N3DXMATRIX const &)
    class N3DXMATRIX & N3DXMATRIX::operator*=(float)
    class N3DXMATRIX & N3DXMATRIX::operator+=(class N3DXMATRIX const &)
    class N3DXMATRIX & N3DXMATRIX::operator-=(class N3DXMATRIX const &)
    class N3DXMATRIX & N3DXMATRIX::operator/=(float)
    class N3DXMATRIX & N3DXMATRIX::operator=(class N3DXMATRIX const &)
    class N3DXMATRIX N3DXMATRIX::operator*(class N3DXMATRIX const &)const
    class N3DXMATRIX N3DXMATRIX::operator*(float)const
    class N3DXMATRIX N3DXMATRIX::operator+(class N3DXMATRIX const &)const
    class N3DXMATRIX N3DXMATRIX::operator+(void)const
    class N3DXMATRIX N3DXMATRIX::operator-(class N3DXMATRIX const &)const
    class N3DXMATRIX N3DXMATRIX::operator-(void)const
    class N3DXMATRIX N3DXMATRIX::operator/(float)const
    float & N3DXMATRIX::operator()(unsigned int,unsigned int)
    float N3DXMATRIX::operator()(unsigned int,unsigned int)const
    int N3DXMATRIX::operator!=(class N3DXMATRIX const &)const
    int N3DXMATRIX::operator==(class N3DXMATRIX const &)const
    N3DXMATRIX::N3DXMATRIX(float const *)
    N3DXMATRIX::N3DXMATRIX(float,float,float,float,float,float,float,float,float,float,float,float,float,float,float,float)
    N3DXMATRIX::N3DXMATRIX(struct _N3DMATRIX const &)
    N3DXMATRIX::N3DXMATRIX(void)
    N3DXMATRIX::operator float *(void)
    N3DXMATRIX::operator float const *(void)const
    ```

??? example "`NWindowCanvas` — 23 members"

    ```
    int NWindowCanvas::SetCopyOffset(int,int,class NCanvas *,int,int)
    NWindowCanvas::NWindowCanvas(int,int,int,int,enum NGL_WINDOW_TYPE)
    virtual class NWindowCanvas * NWindowCanvas::ToWindowCanvas(void)
    virtual enum NGL_WINDOW_TYPE NWindowCanvas::GetWindowType(void)
    virtual int NWindowCanvas::GetCanvasNum(void)
    virtual int NWindowCanvas::GetCanvasType(void)
    virtual NWindowCanvas::~NWindowCanvas(void)
    virtual unsigned long NWindowCanvas::GetWindowId(void)
    virtual void NWindowCanvas::Clear(void)
    virtual void NWindowCanvas::Copy(int,int,int,int,class NCanvas *,int,int)
    virtual void NWindowCanvas::IncCanvasNum(void)
    virtual wchar_t * NWindowCanvas::GetCanvasName(void)
    void NWindowCanvas::DisablePaletteChange(void)
    void NWindowCanvas::EnablePaletteChange(void)
    void NWindowCanvas::Flush(int,int)
    void NWindowCanvas::Initialize(int,int,int,int,int,enum NGL_WINDOW_TYPE)
    void NWindowCanvas::Lock(void)
    void NWindowCanvas::RealizePalette(void)
    void NWindowCanvas::SetShowMode(int)
    void NWindowCanvas::SetShowStatus(struct NGT_SURFACE_DATA volatile *,struct tagNGT_WINDOW_FLIP_INFO *)
    void NWindowCanvas::SetWindowId(unsigned long)
    void NWindowCanvas::SetWindowType(enum NGL_WINDOW_TYPE)
    void NWindowCanvas::Unlock(void)
    ```

??? example "`NNaviWindow` — 22 members"

    ```
    class NNaviWindow & NNaviWindow::operator=(class NNaviWindow const &)
    class NWindowCanvas * NNaviWindow::GetCanvas(void)
    enum NGL_WINDOW_TYPE NNaviWindow::GetLayer(void)
    int NNaviWindow::Create(int)
    int NNaviWindow::Destroy(void)
    int NNaviWindow::GetSurfNo(void)
    int NNaviWindow::Hide(void)
    int NNaviWindow::IsShown(void)
    int NNaviWindow::Move(int,int,int,int)
    int NNaviWindow::Show(void)
    NNaviWindow::NNaviWindow(class NNaviWindow const &)
    NNaviWindow::NNaviWindow(enum NGL_WINDOW_TYPE)
    virtual NNaviWindow::~NNaviWindow(void)
    void NNaviWindow::ChangeLayer(enum NGL_WINDOW_TYPE)
    void NNaviWindow::DisableRendering(void)
    void NNaviWindow::EnableRendering(int)
    void NNaviWindow::SelectPalette(class NPalette *)
    void NNaviWindow::SetDispShowGDI(struct NGT_SURFACE_DATA volatile *,struct tagNGT_WINDOW_FLIP_INFO *)
    void NNaviWindow::SetDispShowVIDEO(struct NGT_SURFACE_DATA volatile *,struct tagNGT_WINDOW_FLIP_INFO *)
    void NNaviWindow::SetInitialSize(int,int,int,int)
    void NNaviWindow::SetSurfNo(int)
    void NNaviWindow::SharedMemoryWriteLogFile(unsigned short,unsigned short)
    ```

??? example "`NRect` — 22 members"

    ```
    class NRect & NRect::operator=(class NRect const &)
    long NRect::GetBottom(void)
    long NRect::GetCenterX(void)
    long NRect::GetCenterY(void)
    long NRect::GetHeight(void)
    long NRect::GetLeft(void)
    long NRect::GetRight(void)
    long NRect::GetTop(void)
    long NRect::GetWidth(void)
    long NRect::GetX(void)
    long NRect::GetY(void)
    NRect::NRect(class NRect const &)
    NRect::NRect(int,int,int,int)
    NRect::NRect(struct tagRECT &)
    NRect::NRect(void)
    virtual NRect::~NRect(void)
    void NRect::Add(struct tagNPOINT const &)
    void NRect::And(class NRect const &)
    void NRect::And(class NRect const &,class NRect const &)
    void NRect::Get(struct tagRECT *)
    void NRect::Set(int,int,int,int)
    void NRect::Set(struct tagRECT &)
    ```

??? example "`NGraphicsInitializer` — 21 members"

    ```
    int NGraphicsInitializer::GetSystemMetrics(int)
    int NGraphicsInitializer::Initialize(void)
    int NGraphicsInitializer::InitializeGP(void)
    int NGraphicsInitializer::InitializeGPReg2DG(void)
    int NGraphicsInitializer::InitializeGPRegDU(void)
    int NGraphicsInitializer::InitializeGPRegTcon(void)
    int NGraphicsInitializer::InitializeUGMBlockData(void)
    int NGraphicsInitializer::InstallFonts(unsigned long *)
    int NGraphicsInitializer::PrintRegisterDU(void)
    int NGraphicsInitializer::PrintSharedMemory(enum NGT_SHAREDMEMORY_KIND)
    int NGraphicsInitializer::SetMapSymbolInfo(void)
    int NGraphicsInitializer::SetSurfaceInfo(void)
    int NGraphicsInitializer::SetSystemPenBrushPattern(void)
    NGraphicsInitializer::NGraphicsInitializer(void)
    unsigned long NGraphicsInitializer::AllocUGM(unsigned long)
    unsigned long NGraphicsInitializer::GetGDIPlaneAddress(class NGraphicsScreenInfo const *,int)
    virtual int NGraphicsInitializer::GetRegisterInfo(int)
    virtual NGraphicsInitializer::~NGraphicsInitializer(void)
    void NGraphicsInitializer::GetSurfaceSize(int,unsigned long *,unsigned long *,unsigned long *,unsigned long *)
    void NGraphicsInitializer::NotifySGX(void)
    void NGraphicsInitializer::ReserveUGM(unsigned long,unsigned long)
    ```

??? example "`NMapSymbol` — 21 members"

    ```
    class NMapSymbol & NMapSymbol::operator=(class NMapSymbol const &)
    NMapSymbol::NMapSymbol(class NMapSymbol const &)
    NMapSymbol::NMapSymbol(unsigned short)
    NMapSymbol::NMapSymbol(void)
    virtual char NMapSymbol::GetOffsetX(void)
    virtual char NMapSymbol::GetOffsetY(void)
    virtual class NSymbol * NMapSymbol::GetClone(void)
    virtual class NSymbol * NMapSymbol::GetCloneSub(void)
    virtual enum _NGL_SYMBOL_TYPE NMapSymbol::GetType(void)
    virtual int NMapSymbol::CompareData(class NSymbol *)
    virtual int NMapSymbol::CompareSub(class NSymbol *)
    virtual int NMapSymbol::GetColorData(unsigned short,struct tagNRGBQUAD *)
    virtual int NMapSymbol::GetDrawData(class NSymbolDrawBuffer &,class NColor const *,class NPalette *)
    virtual int NMapSymbol::GetDrawInfo(class NSymbolDrawInfo &)
    virtual int NMapSymbol::GetHeight(void)
    virtual int NMapSymbol::GetWidth(void)
    virtual NMapSymbol::~NMapSymbol(void)
    virtual unsigned long NMapSymbol::GetGroupID(void)
    virtual unsigned short NMapSymbol::GetCode(void)
    virtual void NMapSymbol::GetSymbolInfo(int *,int *,unsigned short *)
    virtual void NMapSymbol::Set(unsigned short)
    ```

??? example "`NSymbol` — 21 members"

    ```
    class NSymbol & NSymbol::operator=(class NSymbol const &)
    int NSymbol::Compare(class NSymbol *)
    int NSymbol::IsOffsetEffective(void)
    NSymbol::NSymbol(class NSymbol const &)
    NSymbol::NSymbol(void)
    virtual char NSymbol::GetOffsetX(void)
    virtual char NSymbol::GetOffsetY(void)
    virtual class NSymbol * NSymbol::GetClone(void)
    virtual enum _NGL_SYMBOL_TYPE NSymbol::GetType(void)
    virtual int NSymbol::CompareSub(class NSymbol *)
    virtual int NSymbol::GetColorData(unsigned short,struct tagNRGBQUAD *)
    virtual int NSymbol::GetDrawData(class NSymbolDrawBuffer &,class NColor const *,class NPalette *)
    virtual int NSymbol::GetDrawInfo(class NSymbolDrawInfo &)
    virtual int NSymbol::GetDrawMouseCursorData(unsigned char *)
    virtual int NSymbol::GetHeight(void)
    virtual int NSymbol::GetWidth(void)
    virtual NSymbol::~NSymbol(void)
    virtual unsigned long NSymbol::GetGroupID(void)
    virtual unsigned short NSymbol::GetCode(void)
    virtual void NSymbol::GetSymbolInfo(int *,int *,unsigned short *)
    void NSymbol::SetOffsetEffectivity(int)
    ```

??? example "`NNcm` — 20 members"

    ```
    NNcm::NNcm(void)
    unsigned long NNcm::Conv7Bit(int)
    virtual NNcm::~NNcm(void)
    void NNcm::Add(unsigned long,unsigned long,unsigned long)
    void NNcm::DCM1Start(int,int)
    void NNcm::DCM2Start(int,int)
    void NNcm::Exec(void)
    void NNcm::Init(void)
    void NNcm::SetContrastBlackLevel(int,int)
    void NNcm::SetDCMCNT(unsigned long,int)
    void NNcm::SetDCMHKPR(unsigned long,int,int,int,int,int,int)
    void NNcm::SetDCMHKQR(unsigned long,int,int,int,int,int,int)
    void NNcm::SetDCMK1R(unsigned long,int,int,int)
    void NNcm::SetDCMK2R(unsigned long,int,int,int)
    void NNcm::SetDCMKCMYR(unsigned long,int,int,int,int)
    void NNcm::SetDCMKRGBR(unsigned long,int,int,int)
    void NNcm::SetDCMSEL(unsigned long,int,int,int,int,int,int)
    void NNcm::SetDCMTVR(unsigned long,unsigned char,unsigned char,unsigned char,unsigned char,unsigned char)
    void NNcm::SetDCMTVSEL(unsigned long,int)
    void NNcm::SetHueSat(int,int,int)
    ```

??? example "`N3DDevice` — 19 members"

    ```
    class N3DDevice & N3DDevice::operator=(class N3DDevice const &)
    long N3DDevice::BeginScene(void)
    long N3DDevice::Clear(unsigned long,struct _N3DRECT const *,unsigned long,unsigned long,float,unsigned long)
    long N3DDevice::DrawIndexedPrimitiveUP(enum _N3DPRIMITIVETYPE,unsigned int,unsigned int,unsigned int,void const *,int,void const *,unsigned int)
    long N3DDevice::DrawPrimitive(int,unsigned int,unsigned int)
    long N3DDevice::DrawPrimitiveUP(enum _N3DPRIMITIVETYPE,unsigned int,void const *,unsigned int)
    long N3DDevice::EndScene(void)
    long N3DDevice::LightEnable(unsigned long,int)
    long N3DDevice::SetLight(unsigned long,struct _N3DLIGHT8 const *)
    long N3DDevice::SetMaterial(struct _N3DMATERIAL8 const *)
    long N3DDevice::SetRenderState(enum _N3DRENDERSTATETYPE,unsigned long)
    long N3DDevice::SetStreamSource(unsigned int,class N3DVertexBuffer *,unsigned int)
    long N3DDevice::SetTexture(unsigned long,class N3DTexture *)
    long N3DDevice::SetTextureStageState(unsigned long,enum _N3DTEXTURESTAGESTATETYPE,unsigned short)
    long N3DDevice::SetTransform(enum _N3DTRANSFORMSTATETYPE,struct _N3DMATRIX const *)
    long N3DDevice::SetVertexShader(unsigned long)
    long N3DDevice::SetViewport(struct _N3DVIEWPORT8 const *)
    N3DDevice::N3DDevice(class NSurface *)
    N3DDevice::~N3DDevice(void)
    ```

??? example "`NAlphaProcWindowCanvas` — 19 members"

    ```
    int NAlphaProcWindowCanvas::GetAlphaPlainNo(void)
    int NAlphaProcWindowCanvas::GetAlphaSurfNo(void)
    int NAlphaProcWindowCanvas::GetStrideX(void)
    int NAlphaProcWindowCanvas::GetStrideY(void)
    int NAlphaProcWindowCanvas::GetSurfNo(void)
    NAlphaProcWindowCanvas::NAlphaProcWindowCanvas(class NProcWindowCanvas *)
    virtual int NAlphaProcWindowCanvas::GetCanvasNum(void)
    virtual int NAlphaProcWindowCanvas::GetCanvasType(void)
    virtual NAlphaProcWindowCanvas::~NAlphaProcWindowCanvas(void)
    virtual void NAlphaProcWindowCanvas::Clear(void)
    virtual void NAlphaProcWindowCanvas::Flush(void)
    virtual void NAlphaProcWindowCanvas::IncCanvasNum(void)
    virtual wchar_t * NAlphaProcWindowCanvas::GetCanvasName(void)
    void NAlphaProcWindowCanvas::BltDispImage(int,int,int,int,int,int)
    void NAlphaProcWindowCanvas::Copy(struct NGT_WINDOW_DATA *)
    void NAlphaProcWindowCanvas::Initialize(void)
    void NAlphaProcWindowCanvas::Render(class NCanvasRenderInfo * const,int,class NDirectRenderInfo *)
    void NAlphaProcWindowCanvas::SetRendering(struct STioctl_dtd_rendering_alpha_in *,unsigned long)
    void NAlphaProcWindowCanvas::WaitFor2DRenderingDone(void)
    ```

??? example "`NPrimarySurface` — 19 members"

    ```
    int NPrimarySurface::GetPlainHeight(void)
    int NPrimarySurface::GetPlainWidth(void)
    int NPrimarySurface::GetPriSurfNo(void)
    int NPrimarySurface::Open(int,int)
    int NPrimarySurface::RequestDisplayOffset(int,int,int,int)
    NPrimarySurface::NPrimarySurface(int,int)
    NPrimarySurface::NPrimarySurface(void)
    virtual NPrimarySurface::~NPrimarySurface(void)
    void NPrimarySurface::BltDispImage(int,int,int,int)
    void NPrimarySurface::BltDispImage(int,int,int,int,int,int)
    void NPrimarySurface::Flip(int,int)
    void NPrimarySurface::Hide(int)
    void NPrimarySurface::Hide(void)
    void NPrimarySurface::ReqDisplayOffset(int,int,int,int,int,int,int,int)
    void NPrimarySurface::SetDisplayOffset(int,int,int)
    void NPrimarySurface::SetSurfaceAlpha(unsigned char)
    void NPrimarySurface::Show(int)
    void NPrimarySurface::Show(void)
    void NPrimarySurface::WaitForFlipDone(void)
    ```

??? example "`NTextureBrush` — 19 members"

    ```
    class NTextureBrush & NTextureBrush::operator=(class NTextureBrush const &)
    NTextureBrush::NTextureBrush(char,unsigned short,char)
    NTextureBrush::NTextureBrush(class NBitmap const &,char)
    NTextureBrush::NTextureBrush(class NBitmap const &,class NColor const &,char)
    NTextureBrush::NTextureBrush(class NBitmap const &,class NColor const &,int,int,int,int,char)
    NTextureBrush::NTextureBrush(class NBitmap const &,int,int,int,int,char)
    NTextureBrush::NTextureBrush(class NTextureBrush const &)
    NTextureBrush::NTextureBrush(class NUserSymbol const &,char)
    NTextureBrush::NTextureBrush(void)
    virtual NTextureBrush::~NTextureBrush(void)
    virtual void NTextureBrush::Create(char,unsigned short,char)
    virtual void NTextureBrush::Create(class NBitmap const &,char)
    virtual void NTextureBrush::Create(class NBitmap const &,class NColor const &,char)
    virtual void NTextureBrush::Create(class NBitmap const &,class NColor const &,int,int,int,int,char)
    virtual void NTextureBrush::Create(class NBitmap const &,int,int,int,int,char)
    virtual void NTextureBrush::Create(class NUserSymbol const &,char)
    virtual void NTextureBrush::MakeTextureData(int)
    void NTextureBrush::CreateBitmapSub(class NBitmap const &,class NColor const &,int,int,int,int,char)
    void NTextureBrush::CreateSymbolSub(char,unsigned short,char)
    ```

??? example "`NUserSymbol` — 19 members"

    ```
    class NUserSymbol & NUserSymbol::operator=(class NUserSymbol const &)
    NUserSymbol::NUserSymbol(char)
    NUserSymbol::NUserSymbol(char,unsigned short)
    NUserSymbol::NUserSymbol(class NUserSymbol const &)
    virtual char NUserSymbol::GetOffsetX(void)
    virtual char NUserSymbol::GetOffsetY(void)
    virtual class NSymbol * NUserSymbol::GetCloneSub(void)
    virtual enum _NGL_SYMBOL_TYPE NUserSymbol::GetType(void)
    virtual int NUserSymbol::CompareData(class NSymbol *)
    virtual int NUserSymbol::GetColorData(unsigned short,struct tagNRGBQUAD *)
    virtual int NUserSymbol::GetDrawData(class NSymbolDrawBuffer &,class NColor const *,class NPalette *)
    virtual int NUserSymbol::GetDrawInfo(class NSymbolDrawInfo &)
    virtual int NUserSymbol::GetDrawMouseCursorData(unsigned char *)
    virtual int NUserSymbol::GetHeight(void)
    virtual int NUserSymbol::GetWidth(void)
    virtual NUserSymbol::~NUserSymbol(void)
    virtual unsigned long NUserSymbol::GetGroupID(void)
    virtual void NUserSymbol::GetSymbolInfo(int *,int *,unsigned short *)
    virtual void NUserSymbol::Set(char,unsigned short)
    ```

??? example "`NMapPrioritizeSymbol` — 18 members"

    ```
    class NMapPrioritizeSymbol & NMapPrioritizeSymbol::operator=(class NMapPrioritizeSymbol const &)
    NMapPrioritizeSymbol::NMapPrioritizeSymbol(class NMapPrioritizeSymbol const &)
    NMapPrioritizeSymbol::NMapPrioritizeSymbol(unsigned short,int,int,int,int)
    NMapPrioritizeSymbol::NMapPrioritizeSymbol(void)
    virtual char NMapPrioritizeSymbol::GetOffsetX(void)
    virtual char NMapPrioritizeSymbol::GetOffsetY(void)
    virtual class NSymbol * NMapPrioritizeSymbol::GetCloneSub(void)
    virtual enum _NGL_SYMBOL_TYPE NMapPrioritizeSymbol::GetType(void)
    virtual int NMapPrioritizeSymbol::CompareData(class NSymbol *)
    virtual int NMapPrioritizeSymbol::GetDrawData(class NSymbolDrawBuffer &,class NColor const *,class NPalette *)
    virtual int NMapPrioritizeSymbol::GetDrawInfo(class NSymbolDrawInfo &)
    virtual int NMapPrioritizeSymbol::GetHeight(void)
    virtual int NMapPrioritizeSymbol::GetWidth(void)
    virtual NMapPrioritizeSymbol::~NMapPrioritizeSymbol(void)
    virtual unsigned long NMapPrioritizeSymbol::GetGroupID(void)
    virtual void NMapPrioritizeSymbol::GetSymbolInfo(int *,int *,unsigned short *)
    virtual void NMapPrioritizeSymbol::Set(unsigned short)
    virtual void NMapPrioritizeSymbol::Set(unsigned short,int,int,int,int)
    ```

??? example "`NBrush` — 17 members"

    ```
    class NBrush & NBrush::operator=(class NBrush const &)
    NBrush::NBrush(class NBrush const &)
    NBrush::NBrush(class NColor const &)
    NBrush::NBrush(void)
    virtual int NBrush::GetTextureHeight(void)
    virtual int NBrush::GetTextureLayerCnt(void)
    virtual int NBrush::GetTextureSize(void)
    virtual int NBrush::GetTextureWidth(void)
    virtual int NBrush::IsPattern(void)
    virtual NBrush::~NBrush(void)
    virtual unsigned char * NBrush::GetTextureData(int)
    virtual void NBrush::Create(class NColor const &)
    virtual void NBrush::GetTextureData(int,void *,int,unsigned char)
    virtual void NBrush::MakeTextureData(int)
    virtual void NBrush::SetTextureData(int,void *,int,int,int)
    void NBrush::SetPattern(unsigned char *,int)
    void NBrush::SetPatternConvert(unsigned char *,int,int,int)
    ```

??? example "`NAlphaInfoObjList` — 16 members"

    ```
    class NAlphaInfo * NAlphaInfoObjList::GetElement(long)const
    class NAlphaInfo * NAlphaInfoObjList::GetLast(void)const
    class NAlphaInfo * NAlphaInfoObjList::Nth(long)const
    class NAlphaInfo * NAlphaInfoObjList::Pop(void)
    class NAlphaInfo * NAlphaInfoObjList::RemoveLast(void)
    class NAlphaInfoObjList & NAlphaInfoObjList::operator=(class NAlphaInfoObjList const &)
    int NAlphaInfoObjList::Add(class NAlphaInfo const *,class NAlphaInfo const *)
    int NAlphaInfoObjList::Insert(class NAlphaInfo const *,class NAlphaInfo const *)
    int NAlphaInfoObjList::InsertPos(class NAlphaInfo const *,unsigned long)
    int NAlphaInfoObjList::Push(class NAlphaInfo const *)
    NAlphaInfoObjList::NAlphaInfoObjList(class NAlphaInfoObjList const &)
    NAlphaInfoObjList::NAlphaInfoObjList(void)
    virtual NAlphaInfoObjList::~NAlphaInfoObjList(void)
    void NAlphaInfoObjList::Clear(void)
    void NAlphaInfoObjList::DeleteData(void)
    void NAlphaInfoObjList::Remove(class NAlphaInfo const *)
    ```

??? example "`NBitmapBlockInfoObjList` — 16 members"

    ```
    class NBitmapBlockInfo * NBitmapBlockInfoObjList::GetElement(long)const
    class NBitmapBlockInfo * NBitmapBlockInfoObjList::GetLast(void)const
    class NBitmapBlockInfo * NBitmapBlockInfoObjList::Nth(long)const
    class NBitmapBlockInfo * NBitmapBlockInfoObjList::Pop(void)
    class NBitmapBlockInfo * NBitmapBlockInfoObjList::RemoveLast(void)
    class NBitmapBlockInfoObjList & NBitmapBlockInfoObjList::operator=(class NBitmapBlockInfoObjList const &)
    int NBitmapBlockInfoObjList::Add(class NBitmapBlockInfo const *,class NBitmapBlockInfo const *)
    int NBitmapBlockInfoObjList::Insert(class NBitmapBlockInfo const *,class NBitmapBlockInfo const *)
    int NBitmapBlockInfoObjList::InsertPos(class NBitmapBlockInfo const *,unsigned long)
    int NBitmapBlockInfoObjList::Push(class NBitmapBlockInfo const *)
    NBitmapBlockInfoObjList::NBitmapBlockInfoObjList(class NBitmapBlockInfoObjList const &)
    NBitmapBlockInfoObjList::NBitmapBlockInfoObjList(void)
    virtual NBitmapBlockInfoObjList::~NBitmapBlockInfoObjList(void)
    void NBitmapBlockInfoObjList::Clear(void)
    void NBitmapBlockInfoObjList::DeleteData(void)
    void NBitmapBlockInfoObjList::Remove(class NBitmapBlockInfo const *)
    ```

??? example "`NInlineSymbol` — 16 members"

    ```
    class NInlineSymbol & NInlineSymbol::operator=(class NInlineSymbol const &)
    NInlineSymbol::NInlineSymbol(class NInlineSymbol const &)
    NInlineSymbol::NInlineSymbol(int,int const * const,class NPalette *)
    virtual enum _NGL_SYMBOL_TYPE NInlineSymbol::GetType(void)
    virtual int NInlineSymbol::GetDrawData(class NSymbolDrawBuffer &,class NColor const *,class NPalette *)
    virtual int NInlineSymbol::GetDrawInfo(class NSymbolDrawInfo &)
    virtual int NInlineSymbol::GetHeight(void)
    virtual int NInlineSymbol::GetWidth(void)
    virtual NInlineSymbol::~NInlineSymbol(void)
    virtual void NInlineSymbol::Free(void)
    virtual void NInlineSymbol::Set(int,int,unsigned char *,char,char)
    virtual void NInlineSymbol::SetMapColor(int,int,class NDPMarkPtn *)
    virtual void NInlineSymbol::SetMapColor16bit(int,int,class NDPMarkPtn *)
    virtual void NInlineSymbol::SetMapColor32bit(int,int,class NDPMarkPtn *)
    virtual void NInlineSymbol::SetMapColor8bit(int,int,class NDPMarkPtn *)
    virtual void NInlineSymbol::SetMapColorIndex32bit(int,int,class NDPMarkPtn *)
    ```

??? example "`NMapSymbolCacheObjList` — 16 members"

    ```
    class NMapSymbolCache * NMapSymbolCacheObjList::GetElement(long)const
    class NMapSymbolCache * NMapSymbolCacheObjList::GetLast(void)const
    class NMapSymbolCache * NMapSymbolCacheObjList::Nth(long)const
    class NMapSymbolCache * NMapSymbolCacheObjList::Pop(void)
    class NMapSymbolCache * NMapSymbolCacheObjList::RemoveLast(void)
    class NMapSymbolCacheObjList & NMapSymbolCacheObjList::operator=(class NMapSymbolCacheObjList const &)
    int NMapSymbolCacheObjList::Add(class NMapSymbolCache const *,class NMapSymbolCache const *)
    int NMapSymbolCacheObjList::Insert(class NMapSymbolCache const *,class NMapSymbolCache const *)
    int NMapSymbolCacheObjList::InsertPos(class NMapSymbolCache const *,unsigned long)
    int NMapSymbolCacheObjList::Push(class NMapSymbolCache const *)
    NMapSymbolCacheObjList::NMapSymbolCacheObjList(class NMapSymbolCacheObjList const &)
    NMapSymbolCacheObjList::NMapSymbolCacheObjList(void)
    virtual NMapSymbolCacheObjList::~NMapSymbolCacheObjList(void)
    void NMapSymbolCacheObjList::Clear(void)
    void NMapSymbolCacheObjList::DeleteData(void)
    void NMapSymbolCacheObjList::Remove(class NMapSymbolCache const *)
    ```

??? example "`NUserClipInfoObjList` — 16 members"

    ```
    class NUserClipInfo * NUserClipInfoObjList::GetElement(long)const
    class NUserClipInfo * NUserClipInfoObjList::GetLast(void)const
    class NUserClipInfo * NUserClipInfoObjList::Nth(long)const
    class NUserClipInfo * NUserClipInfoObjList::Pop(void)
    class NUserClipInfo * NUserClipInfoObjList::RemoveLast(void)
    class NUserClipInfoObjList & NUserClipInfoObjList::operator=(class NUserClipInfoObjList const &)
    int NUserClipInfoObjList::Add(class NUserClipInfo const *,class NUserClipInfo const *)
    int NUserClipInfoObjList::Insert(class NUserClipInfo const *,class NUserClipInfo const *)
    int NUserClipInfoObjList::InsertPos(class NUserClipInfo const *,unsigned long)
    int NUserClipInfoObjList::Push(class NUserClipInfo const *)
    NUserClipInfoObjList::NUserClipInfoObjList(class NUserClipInfoObjList const &)
    NUserClipInfoObjList::NUserClipInfoObjList(void)
    virtual NUserClipInfoObjList::~NUserClipInfoObjList(void)
    void NUserClipInfoObjList::Clear(void)
    void NUserClipInfoObjList::DeleteData(void)
    void NUserClipInfoObjList::Remove(class NUserClipInfo const *)
    ```

??? example "`NUserSymbolCacheObjList` — 16 members"

    ```
    class NUserSymbolCache * NUserSymbolCacheObjList::GetElement(long)const
    class NUserSymbolCache * NUserSymbolCacheObjList::GetLast(void)const
    class NUserSymbolCache * NUserSymbolCacheObjList::Nth(long)const
    class NUserSymbolCache * NUserSymbolCacheObjList::Pop(void)
    class NUserSymbolCache * NUserSymbolCacheObjList::RemoveLast(void)
    class NUserSymbolCacheObjList & NUserSymbolCacheObjList::operator=(class NUserSymbolCacheObjList const &)
    int NUserSymbolCacheObjList::Add(class NUserSymbolCache const *,class NUserSymbolCache const *)
    int NUserSymbolCacheObjList::Insert(class NUserSymbolCache const *,class NUserSymbolCache const *)
    int NUserSymbolCacheObjList::InsertPos(class NUserSymbolCache const *,unsigned long)
    int NUserSymbolCacheObjList::Push(class NUserSymbolCache const *)
    NUserSymbolCacheObjList::NUserSymbolCacheObjList(class NUserSymbolCacheObjList const &)
    NUserSymbolCacheObjList::NUserSymbolCacheObjList(void)
    virtual NUserSymbolCacheObjList::~NUserSymbolCacheObjList(void)
    void NUserSymbolCacheObjList::Clear(void)
    void NUserSymbolCacheObjList::DeleteData(void)
    void NUserSymbolCacheObjList::Remove(class NUserSymbolCache const *)
    ```

??? example "`N3DXModelEx` — 15 members"

    ```
    class N3DXModelEx & N3DXModelEx::operator=(class N3DXModelEx const &)
    int N3DXModelEx::Draw(class N3DDevice *)
    int N3DXModelEx::GetNumPrimitives(void)
    int N3DXModelEx::Load(unsigned char *,int)
    int N3DXModelEx::Load(unsigned char *,int,class N3DDevice *)
    int N3DXModelEx::StartAction(unsigned long)
    int N3DXModelEx::UpdateAction(float)
    N3DXModelEx::N3DXModelEx(void)
    N3DXModelEx::~N3DXModelEx(void)
    static void N3DXModelEx::SetTexMgr(class N3DXAbstractTexMgr *)
    void N3DXModelEx::Free(void)
    void N3DXModelEx::FreeTexture(void)
    void N3DXModelEx::RegisterTexture(class N3DDevice *)
    void N3DXModelEx::SetTextureTransparent(int)
    void N3DXModelEx::SetWorldTransform(class N3DXMATRIX const *)
    ```

??? example "`NBitmapDrawParam` — 15 members"

    ```
    class NBitmapDrawParam & NBitmapDrawParam::operator=(class NBitmapDrawParam const &)
    int NBitmapDrawParam::IsOriginalDraw(int)const
    NBitmapDrawParam::NBitmapDrawParam(class NBitmapDrawParam const &)
    NBitmapDrawParam::NBitmapDrawParam(unsigned long *,int,int,int,int,int,int,int,int,class NUGMBlockList *,class NBitmapBlockInfoObjList *,int)
    virtual NBitmapDrawParam::~NBitmapDrawParam(void)
    void NBitmapDrawParam::SetAlpha(unsigned long)
    void NBitmapDrawParam::SetAlphaMapDrawPlainType(enum NGT_ALPHAMAP_DRAWPLAIN_TYPE)
    void NBitmapDrawParam::SetAlphaUgmBuff(unsigned long *)
    void NBitmapDrawParam::SetAnimate(int)
    void NBitmapDrawParam::SetBlend3DTRI(int)
    void NBitmapDrawParam::SetCanvas(class NCanvasBase *,class NCanvasBase *)
    void NBitmapDrawParam::SetClipMode(int)
    void NBitmapDrawParam::SetColor(class NColor const &)
    void NBitmapDrawParam::SetReverseX(int)
    void NBitmapDrawParam::SetReverseY(int)
    ```

??? example "`NBitmapMemory` — 15 members"

    ```
    class NBitmapBlockInfo * NBitmapMemory::GetBitmapBlockInfo(void)
    class NBitmapMemory & NBitmapMemory::operator=(class NBitmapMemory const &)
    int NBitmapMemory::Alloc(unsigned long,unsigned long,int,int)
    int NBitmapMemory::AllocHeap(unsigned long,unsigned long)
    int NBitmapMemory::AllocUGM(unsigned long,unsigned long)
    int NBitmapMemory::IsUgm(void)const
    NBitmapMemory::NBitmapMemory(int)
    unsigned long NBitmapMemory::GetAllSize(void)
    unsigned long NBitmapMemory::GetAlphaAddress(void)
    unsigned long NBitmapMemory::GetAlphaPhysicalAddress(void)
    unsigned long NBitmapMemory::GetPixelAddress(void)
    unsigned long NBitmapMemory::GetPixelPhysicalAddress(void)
    unsigned long NBitmapMemory::Regular16(unsigned long)
    virtual NBitmapMemory::~NBitmapMemory(void)
    void NBitmapMemory::Free(void)
    ```

??? example "`NGraphicsInfoAccessor` — 15 members"

    ```
    class NGraphics3DInfo const * NGraphicsInfoAccessor::Get3DInfo(void)
    class NGraphicsCommonInfo const * NGraphicsInfoAccessor::GetCommonInfo(void)
    class NGraphicsFontBlendInfo const * NGraphicsInfoAccessor::GetFontBlendInfo(void)
    class NGraphicsFontCacheInfo const * NGraphicsInfoAccessor::GetFontCacheInfo(int)
    class NGraphicsFontInfo const * NGraphicsInfoAccessor::GetFontInfo(int)
    class NGraphicsInfoAccessor & NGraphicsInfoAccessor::operator=(class NGraphicsInfoAccessor const &)
    class NGraphicsManageInfo const * NGraphicsInfoAccessor::GetManageInfo(void)
    class NGraphicsMapSymbolInfo const * NGraphicsInfoAccessor::GetMapSymbolInfo(int)
    class NGraphicsMapSymbolSearchInfo const * NGraphicsInfoAccessor::GetMapSymbolSearchInfo(int)
    class NGraphicsOffscreenInfo const * NGraphicsInfoAccessor::GetOffscreenInfo(int)
    class NGraphicsScreenInfo const * NGraphicsInfoAccessor::GetScreenInfo(int)
    class NGraphicsTestInfo const * NGraphicsInfoAccessor::GetTestInfo(void)
    NGraphicsInfoAccessor::NGraphicsInfoAccessor(void)
    NGraphicsInfoAccessor::~NGraphicsInfoAccessor(void)
    void const * NGraphicsInfoAccessor::GetInfo(int)
    ```

??? example "`NMapLargeSymbol` — 15 members"

    ```
    class NMapLargeSymbol & NMapLargeSymbol::operator=(class NMapLargeSymbol const &)
    NMapLargeSymbol::NMapLargeSymbol(class NMapLargeSymbol const &)
    NMapLargeSymbol::NMapLargeSymbol(unsigned short)
    NMapLargeSymbol::NMapLargeSymbol(void)
    virtual char NMapLargeSymbol::GetOffsetX(void)
    virtual char NMapLargeSymbol::GetOffsetY(void)
    virtual class NSymbol * NMapLargeSymbol::GetCloneSub(void)
    virtual enum _NGL_SYMBOL_TYPE NMapLargeSymbol::GetType(void)
    virtual int NMapLargeSymbol::GetDrawData(class NSymbolDrawBuffer &,class NColor const *,class NPalette *)
    virtual int NMapLargeSymbol::GetDrawInfo(class NSymbolDrawInfo &)
    virtual int NMapLargeSymbol::GetHeight(void)
    virtual int NMapLargeSymbol::GetWidth(void)
    virtual NMapLargeSymbol::~NMapLargeSymbol(void)
    virtual unsigned long NMapLargeSymbol::GetGroupID(void)
    virtual void NMapLargeSymbol::GetSymbolInfo(int *,int *,unsigned short *)
    ```

??? example "`NMapMediumSymbol` — 15 members"

    ```
    class NMapMediumSymbol & NMapMediumSymbol::operator=(class NMapMediumSymbol const &)
    NMapMediumSymbol::NMapMediumSymbol(class NMapMediumSymbol const &)
    NMapMediumSymbol::NMapMediumSymbol(unsigned short)
    NMapMediumSymbol::NMapMediumSymbol(void)
    virtual char NMapMediumSymbol::GetOffsetX(void)
    virtual char NMapMediumSymbol::GetOffsetY(void)
    virtual class NSymbol * NMapMediumSymbol::GetCloneSub(void)
    virtual enum _NGL_SYMBOL_TYPE NMapMediumSymbol::GetType(void)
    virtual int NMapMediumSymbol::GetDrawData(class NSymbolDrawBuffer &,class NColor const *,class NPalette *)
    virtual int NMapMediumSymbol::GetDrawInfo(class NSymbolDrawInfo &)
    virtual int NMapMediumSymbol::GetHeight(void)
    virtual int NMapMediumSymbol::GetWidth(void)
    virtual NMapMediumSymbol::~NMapMediumSymbol(void)
    virtual unsigned long NMapMediumSymbol::GetGroupID(void)
    virtual void NMapMediumSymbol::GetSymbolInfo(int *,int *,unsigned short *)
    ```

??? example "`NMapSmallSymbol` — 15 members"

    ```
    class NMapSmallSymbol & NMapSmallSymbol::operator=(class NMapSmallSymbol const &)
    NMapSmallSymbol::NMapSmallSymbol(class NMapSmallSymbol const &)
    NMapSmallSymbol::NMapSmallSymbol(unsigned short)
    NMapSmallSymbol::NMapSmallSymbol(void)
    virtual char NMapSmallSymbol::GetOffsetX(void)
    virtual char NMapSmallSymbol::GetOffsetY(void)
    virtual class NSymbol * NMapSmallSymbol::GetCloneSub(void)
    virtual enum _NGL_SYMBOL_TYPE NMapSmallSymbol::GetType(void)
    virtual int NMapSmallSymbol::GetDrawData(class NSymbolDrawBuffer &,class NColor const *,class NPalette *)
    virtual int NMapSmallSymbol::GetDrawInfo(class NSymbolDrawInfo &)
    virtual int NMapSmallSymbol::GetHeight(void)
    virtual int NMapSmallSymbol::GetWidth(void)
    virtual NMapSmallSymbol::~NMapSmallSymbol(void)
    virtual unsigned long NMapSmallSymbol::GetGroupID(void)
    virtual void NMapSmallSymbol::GetSymbolInfo(int *,int *,unsigned short *)
    ```

??? example "`NMapXLargeSymbol` — 15 members"

    ```
    class NMapXLargeSymbol & NMapXLargeSymbol::operator=(class NMapXLargeSymbol const &)
    NMapXLargeSymbol::NMapXLargeSymbol(class NMapXLargeSymbol const &)
    NMapXLargeSymbol::NMapXLargeSymbol(unsigned short)
    NMapXLargeSymbol::NMapXLargeSymbol(void)
    virtual char NMapXLargeSymbol::GetOffsetX(void)
    virtual char NMapXLargeSymbol::GetOffsetY(void)
    virtual class NSymbol * NMapXLargeSymbol::GetCloneSub(void)
    virtual enum _NGL_SYMBOL_TYPE NMapXLargeSymbol::GetType(void)
    virtual int NMapXLargeSymbol::GetDrawData(class NSymbolDrawBuffer &,class NColor const *,class NPalette *)
    virtual int NMapXLargeSymbol::GetDrawInfo(class NSymbolDrawInfo &)
    virtual int NMapXLargeSymbol::GetHeight(void)
    virtual int NMapXLargeSymbol::GetWidth(void)
    virtual NMapXLargeSymbol::~NMapXLargeSymbol(void)
    virtual unsigned long NMapXLargeSymbol::GetGroupID(void)
    virtual void NMapXLargeSymbol::GetSymbolInfo(int *,int *,unsigned short *)
    ```

??? example "`NUGMBlockList` — 15 members"

    ```
    class NUGMBlock * NUGMBlockList::GetElement(long)const
    class NUGMBlock * NUGMBlockList::GetLast(void)const
    class NUGMBlock * NUGMBlockList::Nth(long)const
    class NUGMBlock * NUGMBlockList::Pop(void)
    class NUGMBlock * NUGMBlockList::RemoveLast(void)
    class NUGMBlockList & NUGMBlockList::operator=(class NUGMBlockList const &)
    int NUGMBlockList::Add(class NUGMBlock const *,class NUGMBlock const *)
    int NUGMBlockList::Insert(class NUGMBlock const *,class NUGMBlock const *)
    int NUGMBlockList::InsertPos(class NUGMBlock const *,unsigned long)
    int NUGMBlockList::Push(class NUGMBlock const *)
    NUGMBlockList::NUGMBlockList(class NUGMBlockList const &)
    NUGMBlockList::NUGMBlockList(void)
    virtual NUGMBlockList::~NUGMBlockList(void)
    void NUGMBlockList::DeleteData(void)
    void NUGMBlockList::Remove(class NUGMBlock const *)
    ```

??? example "`NAlphaCanvasList` — 14 members"

    ```
    class NAlphaCanvas * NAlphaCanvasList::GetElement(long)const
    class NAlphaCanvas * NAlphaCanvasList::GetLast(void)const
    class NAlphaCanvas * NAlphaCanvasList::Nth(long)const
    class NAlphaCanvas * NAlphaCanvasList::Pop(void)
    class NAlphaCanvas * NAlphaCanvasList::RemoveLast(void)
    class NAlphaCanvasList & NAlphaCanvasList::operator=(class NAlphaCanvasList const &)
    int NAlphaCanvasList::Add(class NAlphaCanvas const *,class NAlphaCanvas const *)
    int NAlphaCanvasList::Insert(class NAlphaCanvas const *,class NAlphaCanvas const *)
    int NAlphaCanvasList::InsertPos(class NAlphaCanvas const *,unsigned long)
    int NAlphaCanvasList::Push(class NAlphaCanvas const *)
    NAlphaCanvasList::NAlphaCanvasList(class NAlphaCanvasList const &)
    NAlphaCanvasList::NAlphaCanvasList(void)
    virtual NAlphaCanvasList::~NAlphaCanvasList(void)
    void NAlphaCanvasList::Remove(class NAlphaCanvas const *)
    ```

??? example "`NAlphaWindowCanvas` — 14 members"

    ```
    enum NGL_WINDOW_TYPE NAlphaWindowCanvas::GetWindowType(void)
    int NAlphaWindowCanvas::SetCopyOffset(int,int,class NAlphaCanvas *,int,int)
    NAlphaWindowCanvas::NAlphaWindowCanvas(class NWindowCanvas *)
    unsigned long NAlphaWindowCanvas::GetWindowId(void)
    virtual class NAlphaWindowCanvas * NAlphaWindowCanvas::ToAlphaWindowCanvas(void)
    virtual int NAlphaWindowCanvas::GetCanvasNum(void)
    virtual int NAlphaWindowCanvas::GetCanvasType(void)
    virtual NAlphaWindowCanvas::~NAlphaWindowCanvas(void)
    virtual void NAlphaWindowCanvas::Clear(void)
    virtual void NAlphaWindowCanvas::Copy(int,int,int,int,class NAlphaCanvas *,int,int)
    virtual void NAlphaWindowCanvas::Flush(void)
    virtual void NAlphaWindowCanvas::IncCanvasNum(void)
    virtual wchar_t * NAlphaWindowCanvas::GetCanvasName(void)
    void NAlphaWindowCanvas::Initialize(int,int,int,int,int)
    ```

??? example "`NCanvasList` — 14 members"

    ```
    class NCanvas * NCanvasList::GetElement(long)const
    class NCanvas * NCanvasList::GetLast(void)const
    class NCanvas * NCanvasList::Nth(long)const
    class NCanvas * NCanvasList::Pop(void)
    class NCanvas * NCanvasList::RemoveLast(void)
    class NCanvasList & NCanvasList::operator=(class NCanvasList const &)
    int NCanvasList::Add(class NCanvas const *,class NCanvas const *)
    int NCanvasList::Insert(class NCanvas const *,class NCanvas const *)
    int NCanvasList::InsertPos(class NCanvas const *,unsigned long)
    int NCanvasList::Push(class NCanvas const *)
    NCanvasList::NCanvasList(class NCanvasList const &)
    NCanvasList::NCanvasList(void)
    virtual NCanvasList::~NCanvasList(void)
    void NCanvasList::Remove(class NCanvas const *)
    ```

??? example "`N3DXModel` — 13 members"

    ```
    class N3DXModel & N3DXModel::operator=(class N3DXModel const &)
    int N3DXModel::Draw(class N3DDevice *,float)
    int N3DXModel::GetNumPrimitives(void)
    int N3DXModel::Load(unsigned char *,int)
    int N3DXModel::Load(unsigned char *,int,class N3DDevice *)
    N3DXModel::N3DXModel(void)
    N3DXModel::~N3DXModel(void)
    static void N3DXModel::SetTexMgr(class N3DXAbstractTexMgr *)
    void N3DXModel::Free(void)
    void N3DXModel::FreeTexture(void)
    void N3DXModel::RegisterTexture(class N3DDevice *)
    void N3DXModel::SetTextureTransparent(int)
    void N3DXModel::SetWorldTransform(class N3DXMATRIX const *)
    ```

??? example "`NGraphicDriver` — 13 members"

    ```
    class NGraphicDriver & NGraphicDriver::operator=(class NGraphicDriver const &)
    NGraphicDriver::NGraphicDriver(class NGraphicDriver const &)
    NGraphicDriver::NGraphicDriver(void)
    virtual int NGraphicDriver::Close(int,int)
    virtual int NGraphicDriver::DeviceIoControl(unsigned long,void *,unsigned long,void *,unsigned long,unsigned long *,int,int)
    virtual int NGraphicDriver::GetDisplayFrameNo(unsigned long *,unsigned long *,unsigned long *)
    virtual int NGraphicDriver::Open(int,int)
    virtual int NGraphicDriver::ReadRegister(int,struct tagNGT_REGISTER *)
    virtual int NGraphicDriver::ReadRegister(unsigned long,unsigned long *)
    virtual int NGraphicDriver::WriteRegister(int,struct tagNGT_REGISTER *)
    virtual int NGraphicDriver::WriteRegister(unsigned long,unsigned long,unsigned long)
    virtual NGraphicDriver::~NGraphicDriver(void)
    void NGraphicDriver::DeviceIoControl_DebugUT(unsigned long,void *,unsigned long)
    ```

??? example "`NGraphicFrame` — 13 members"

    ```
    class NGraphicFrame & NGraphicFrame::operator=(class NGraphicFrame const &)
    int NGraphicFrame::Capture(class NOffscreenSurface &,unsigned long)
    int NGraphicFrame::Capture(struct NGL_CAPTURE_INFO *)
    int NGraphicFrame::Capture(unsigned long,class NGraphicFrameReadResult &)
    int NGraphicFrame::Close(void)
    int NGraphicFrame::Open(void)
    int NGraphicFrame::Read(struct NGL_FRAME_INFO *)
    int NGraphicFrame::ReadFrame(class NGraphicFrameReadInfo const &,class NGraphicFrameReadResult &)
    int NGraphicFrame::ReadOffScreenSurface(class NGraphicFrameReadInfo const &,class NGraphicFrameReadResult &)
    int NGraphicFrame::ReadPrimarySurface(class NGraphicFrameReadInfo const &,class NGraphicFrameReadResult &)
    NGraphicFrame::NGraphicFrame(class NGraphicFrame const &)
    NGraphicFrame::NGraphicFrame(void)
    virtual NGraphicFrame::~NGraphicFrame(void)
    ```

??? example "`NImageFileInfo` — 13 members"

    ```
    class NDetailFileInfo const * NImageFileInfo::GetDetailFileInfo(void)const
    class NImageFileInfo & NImageFileInfo::operator=(class NImageFileInfo const &)
    enum NGL_FILE_RESULT NImageFileInfo::GetDetailResult(void)const
    enum NGL_IMG_CREATE_TYPE NImageFileInfo::GetCreateType(void)const
    enum NGL_IMG_FILE_TYPE NImageFileInfo::GetFileType(void)const
    int NImageFileInfo::GetHeight(void)const
    int NImageFileInfo::GetImageSize(void)const
    int NImageFileInfo::GetResult(void)const
    int NImageFileInfo::GetWidth(void)const
    NImageFileInfo::NImageFileInfo(class NImageFileInfo const &)
    NImageFileInfo::NImageFileInfo(void)
    virtual NImageFileInfo::~NImageFileInfo(void)
    void NImageFileInfo::Free(void)
    ```

??? example "`NOffscreenSurface` — 13 members"

    ```
    enum NGL_BMP_PIXELFORMAT NOffscreenSurface::GetPixelFormat(void)
    int NOffscreenSurface::Create(int)
    int NOffscreenSurface::Create(int,int)
    int NOffscreenSurface::DrawPreMultiAlphaSymbol(class NSymbol &,int,int,int,int,int,int,int,int,int)
    NOffscreenSurface::NOffscreenSurface(void)
    virtual NOffscreenSurface::~NOffscreenSurface(void)
    void * NOffscreenSurface::GetFB(int,int,int,int)
    void NOffscreenSurface::CaptureSurface(class NPrimarySurface *,int,int)
    void NOffscreenSurface::Destroy(void)
    void NOffscreenSurface::ReleaseFB(void)
    void NOffscreenSurface::SetSurfaceAlpha(unsigned char)
    void NOffscreenSurface::SynchronizeEnd(void)
    void NOffscreenSurface::SynchronizeStart(void)
    ```

??? example "`N3DXModelLight` — 12 members"

    ```
    class N3DXModelLight & N3DXModelLight::operator=(class N3DXModelLight const &)
    int N3DXModelLight::Draw(class N3DDevice *,float)
    int N3DXModelLight::GetNumPrimitives(void)
    int N3DXModelLight::Load(unsigned char *,int)
    int N3DXModelLight::Load(unsigned char *,int,class N3DDevice *)
    N3DXModelLight::N3DXModelLight(void)
    N3DXModelLight::~N3DXModelLight(void)
    static void N3DXModelLight::InitRenderState(int,class N3DDevice *)
    static void N3DXModelLight::SetTexMgr(class N3DXAbstractTexMgr *)
    void N3DXModelLight::Free(void)
    void N3DXModelLight::SetTextureTransparent(int)
    void N3DXModelLight::SetWorldTransform(class N3DXMATRIX const *)
    ```

??? example "`NAlphaBlendCanvas` — 11 members"

    ```
    int NAlphaBlendCanvas::Aafa(unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long)
    int NAlphaBlendCanvas::Aafc(class NColor const &,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long,unsigned long)
    int NAlphaBlendCanvas::BlendSurface(class NBitmapVMem &,int,int,int,int,int,int,int,int)
    int NAlphaBlendCanvas::BlendSurface(class NColor &,int,int,int,int,int,int)
    int NAlphaBlendCanvas::BlendSurface(class NOffscreenSurface &,int,int,int,int,int,int,int,int)
    int NAlphaBlendCanvas::CreateAlphaMapArea(int,int)
    int NAlphaBlendCanvas::MakeAlphaMap(class NOffscreenSurface &,int,int,int,int,int,int,unsigned long,unsigned char const *,unsigned char const *,unsigned char,enum MODE_ALPHAMAP)
    int NAlphaBlendCanvas::MakeAlphaMap(unsigned char const *,int,int,int,int,int,int,int,unsigned char const *,unsigned char,enum MODE_ALPHAMAP)
    NAlphaBlendCanvas::NAlphaBlendCanvas(void)
    virtual NAlphaBlendCanvas::~NAlphaBlendCanvas(void)
    void NAlphaBlendCanvas::DeleteAlphamap(void)
    ```

??? example "`NImage` — 11 members"

    ```
    enum NImage::Status NImage::GetInvalidOrNodata(int)
    int NImage::AllDataIsReady(void)const
    int NImage::SetValidFileImageLength(long)
    long NImage::ValidFileImageLength(void)const
    NImage::NImage(unsigned char *,long)
    unsigned char * NImage::FileImage(void)const
    unsigned char * NImage::FileImageBot(void)const
    virtual enum NImage::Status NImage::GetMemorySize(long *)
    virtual NImage::~NImage(void)
    void NImage::AllDataReady(void)
    void NImage::MakeNullBitmap(class NBitmap *)
    ```

??? example "`NJpegConvertParam` — 11 members"

    ```
    enum NGL_JPG_DCT_METHOD NJpegConvertParam::GetDctMethod(void)
    int NJpegConvertParam::GetQuality(void)
    NJpegConvertParam::NJpegConvertParam(class NBitmap *,int,int)
    NJpegConvertParam::NJpegConvertParam(unsigned char *)
    NJpegConvertParam::NJpegConvertParam(unsigned char *,int,int)
    NJpegConvertParam::NJpegConvertParam(unsigned char *,long)
    NJpegConvertParam::NJpegConvertParam(unsigned char *,long,int,int)
    virtual NJpegConvertParam::~NJpegConvertParam(void)
    void NJpegConvertParam::Init(int,int)
    void NJpegConvertParam::SetDctMethod(enum NGL_JPG_DCT_METHOD)
    void NJpegConvertParam::SetQuality(int)
    ```

??? example "`NPatternPen` — 11 members"

    ```
    class NPatternPen & NPatternPen::operator=(class NPatternPen const &)
    NPatternPen::NPatternPen(class NPatternPen const &)
    NPatternPen::NPatternPen(int,class NColor const &,unsigned char const *,char,char,class NColor const &)
    NPatternPen::NPatternPen(int,class NColor const &,unsigned char const *,int,char,char,class NColor const &)
    NPatternPen::NPatternPen(int,class NColor const &,unsigned char,char,char,class NColor const &)
    NPatternPen::NPatternPen(void)
    virtual NPatternPen::~NPatternPen(void)
    virtual void NPatternPen::Create(int,class NColor const &,unsigned char const *,char,char,class NColor const &)
    virtual void NPatternPen::Create(int,class NColor const &,unsigned char const *,int,char,char,class NColor const &)
    virtual void NPatternPen::Create(int,class NColor const &,unsigned char,char,char,class NColor const &)
    virtual void NPatternPen::SetTransparentEnable(int)
    ```

??? example "`NSurfaceFlipManager` — 11 members"

    ```
    int NSurfaceFlipManager::IsExecuteFlip(int)
    int NSurfaceFlipManager::IsExecuteFlip(void)
    int NSurfaceFlipManager::IsLoopSync(int)
    NSurfaceFlipManager::NSurfaceFlipManager(void)
    virtual NSurfaceFlipManager::~NSurfaceFlipManager(void)
    void NSurfaceFlipManager::GetSyncSurfNo(void)
    void NSurfaceFlipManager::InitFlipInfo(void)
    void NSurfaceFlipManager::Initialize(void)
    void NSurfaceFlipManager::SetFlipInfo(int,int,int)
    void NSurfaceFlipManager::SetSyncSurfNo(void)
    void NSurfaceFlipManager::UpdateFlipInfo(int)
    ```

??? example "`NSymbolDrawBuffer` — 11 members"

    ```
    class NSymbolDrawBuffer & NSymbolDrawBuffer::operator=(class NSymbolDrawBuffer const &)
    int NSymbolDrawBuffer::Expand(int)
    int NSymbolDrawBuffer::RLExpand(int)
    NSymbolDrawBuffer::NSymbolDrawBuffer(class NSymbolDrawBuffer const &)
    NSymbolDrawBuffer::NSymbolDrawBuffer(void)
    unsigned char * NSymbolDrawBuffer::GetDataAddress(int)
    unsigned char * NSymbolDrawBuffer::GetDataAddress(void)
    unsigned char * NSymbolDrawBuffer::GetRLDataAddress(void)
    virtual NSymbolDrawBuffer::~NSymbolDrawBuffer(void)
    void NSymbolDrawBuffer::InitColIdx(void)
    void NSymbolDrawBuffer::SetSymbolType(int)
    ```

??? example "`NGraphicFrameReadResult` — 10 members"

    ```
    class NGraphicFrameReadResult & NGraphicFrameReadResult::operator=(class NGraphicFrameReadResult const &)
    int NGraphicFrameReadResult::CreateFrameBuff(int)
    int NGraphicFrameReadResult::GetReadFrameSize(void)
    int NGraphicFrameReadResult::GetStrideX(void)
    int NGraphicFrameReadResult::GetStrideY(void)
    NGraphicFrameReadResult::NGraphicFrameReadResult(class NGraphicFrameReadResult const &)
    NGraphicFrameReadResult::NGraphicFrameReadResult(void)
    unsigned long * NGraphicFrameReadResult::GetReadFrameBuff(void)
    virtual NGraphicFrameReadResult::~NGraphicFrameReadResult(void)
    void NGraphicFrameReadResult::ClearReadResult(void)
    ```

??? example "`NPalette` — 10 members"

    ```
    class NColor const & NPalette::GetColor(int)const
    class NPalette & NPalette::operator=(class NPalette const &)
    int NPalette::GetColorNum(void)const
    NPalette::NPalette(class NPalette const &)
    NPalette::NPalette(int)
    virtual NPalette::~NPalette(void)
    virtual void NPalette::ChangeColor(int,int,int,int)
    void NPalette::Create(void)
    void NPalette::Delete(void)
    void NPalette::SetColor(int,int,int,int)
    ```

??? example "`NPen` — 10 members"

    ```
    class NPen & NPen::operator=(class NPen const &)
    int NPen::IsTransparentEnable(void)
    NPen::NPen(class NPen const &)
    NPen::NPen(int,class NColor const &)
    NPen::NPen(void)
    virtual NPen::~NPen(void)
    virtual void NPen::Create(int,class NColor const &)
    virtual void NPen::SetTransparentEnable(int)
    void NPen::SetPattern(unsigned char *,int)
    void NPen::SetPatternConvert(unsigned char *,int)
    ```

??? example "`NPngConvertParam` — 10 members"

    ```
    int NPngConvertParam::Convert(class NImageConvertResult *,int &)
    int NPngConvertParam::Load(void)
    NPngConvertParam::NPngConvertParam(class NBitmap *,int,int)
    NPngConvertParam::NPngConvertParam(unsigned char *,long,int,int)
    NPngConvertParam::NPngConvertParam(wchar_t *)
    unsigned long NPngConvertParam::GetBitmapSource(void * *)
    virtual NPngConvertParam::~NPngConvertParam(void)
    void NPngConvertParam::Clear(void)
    void NPngConvertParam::InitWIC(void)
    void NPngConvertParam::SetClip(int,int,int,int)
    ```

??? example "`NTransformParam` — 10 members"

    ```
    class NTransformParam & NTransformParam::operator=(class NTransformParam const &)
    NTransformParam::NTransformParam(class NTransformParam const &)
    NTransformParam::NTransformParam(int)
    virtual NTransformParam::~NTransformParam(void)
    void NTransformParam::`default constructor closure'(void)
    void NTransformParam::Set(struct _N3DMATRIX const &,int,int,int,int,float,float,float)
    void NTransformParam::SetMatrix(struct _N3DMATRIX const &)
    void NTransformParam::SetViewport(int,int,int,int)
    void NTransformParam::SetWClippingRange(float,float)
    void NTransformParam::SetWSaturateValue(float)
    ```

??? example "`NUGMCanvasHead` — 10 members"

    ```
    int NUGMCanvasHead::GetIndex(void)
    NUGMCanvasHead::NUGMCanvasHead(void)
    unsigned long NUGMCanvasHead::GetAddress(void)
    unsigned long NUGMCanvasHead::GetPhysicalAddress(void)
    unsigned long NUGMCanvasHead::GetTID(void)
    virtual NUGMCanvasHead::~NUGMCanvasHead(void)
    void NUGMCanvasHead::SetIndex(int)
    void NUGMCanvasHead::SetPhyAdr(unsigned long)
    void NUGMCanvasHead::SetTID(unsigned long)
    void NUGMCanvasHead::SetVirAdr(unsigned long)
    ```

??? example "`NWindowDataList` — 10 members"

    ```
    class NWindowDataList & NWindowDataList::operator=(class NWindowDataList const &)
    int NWindowDataList::Add(enum NGL_WINDOW_TYPE,struct NGT_WINDOW_DATA *)
    int NWindowDataList::GetElement(enum NGL_WINDOW_TYPE,unsigned long,struct NGT_WINDOW_DATA * *)
    int NWindowDataList::GetElementAll(enum NGL_WINDOW_TYPE,struct NGT_WINDOW_DATA * *,int,int *)
    int NWindowDataList::lsEnableWintype(enum NGL_WINDOW_TYPE)
    int NWindowDataList::Remove(enum NGL_WINDOW_TYPE,unsigned long)
    NWindowDataList::NWindowDataList(class NWindowDataList const &)
    NWindowDataList::NWindowDataList(void)
    virtual NWindowDataList::~NWindowDataList(void)
    void NWindowDataList::Initialize(struct NGT_SHAREDMEMORY *)
    ```

??? example "`NBitmapGetFileImageParam` — 9 members"

    ```
    class NBitmapGetFileImageParam & NBitmapGetFileImageParam::operator=(class NBitmapGetFileImageParam const &)
    enum NGL_BMP_INTERPOLATION_MODE NBitmapGetFileImageParam::GetInterpolationMode(void)
    enum NGL_BMP_PIXELFORMAT NBitmapGetFileImageParam::GetFormat(void)
    int NBitmapGetFileImageParam::GetResizeHeight(void)
    int NBitmapGetFileImageParam::GetResizeWidth(void)
    NBitmapGetFileImageParam::NBitmapGetFileImageParam(class NBitmapGetFileImageParam const &)
    NBitmapGetFileImageParam::NBitmapGetFileImageParam(enum NGL_BMP_PIXELFORMAT,int,int,enum NGL_BMP_INTERPOLATION_MODE)
    virtual NBitmapGetFileImageParam::~NBitmapGetFileImageParam(void)
    void NBitmapGetFileImageParam::SetInterpolationMode(enum NGL_BMP_INTERPOLATION_MODE)
    ```

??? example "`NBitmapVMem` — 9 members"

    ```
    class NBitmapVMem & NBitmapVMem::operator=(class NBitmapVMem const &)
    NBitmapVMem::NBitmapVMem(void)
    unsigned long NBitmapVMem::Lock(void)
    virtual NBitmapVMem::~NBitmapVMem(void)
    void NBitmapVMem::LockSub(void)
    void NBitmapVMem::PreLock(void)
    void NBitmapVMem::PreUnlock(void)
    void NBitmapVMem::Unlock(void)
    void NBitmapVMem::UnlockSub(void)
    ```

??? example "`NBmpFileUtil` — 9 members"

    ```
    class NBmpFileUtil & NBmpFileUtil::operator=(class NBmpFileUtil const &)
    NBmpFileUtil::NBmpFileUtil(class NAbstractFile *,class NString const &)
    NBmpFileUtil::NBmpFileUtil(class NBmpFileUtil const &)
    NBmpFileUtil::NBmpFileUtil(unsigned char *,long)
    static int NBmpFileUtil::CheckFileType(unsigned char *)
    static int NBmpFileUtil::GetFileSizeFromInfo(struct tagBITMAPINFOHEADER const *)
    static unsigned long NBmpFileUtil::GetFileHeadSize(void)
    virtual int NBmpFileUtil::Analyzer(class NInputStream *)
    virtual NBmpFileUtil::~NBmpFileUtil(void)
    ```

??? example "`NImageConvertResult` — 9 members"

    ```
    enum NGL_CONVERT_RESULT NImageConvertResult::GetDetailResult(void)
    int NImageConvertResult::GetImageSize(void)
    int NImageConvertResult::MemToFile(void)
    NImageConvertResult::NImageConvertResult(void)
    NImageConvertResult::NImageConvertResult(wchar_t *)
    unsigned char * NImageConvertResult::Create(unsigned long)
    unsigned char * NImageConvertResult::GetImageAddress(void)
    virtual NImageConvertResult::~NImageConvertResult(void)
    void NImageConvertResult::Free(void)
    ```

??? example "`NPatternBrush` — 9 members"

    ```
    class NPatternBrush & NPatternBrush::operator=(class NPatternBrush const &)
    NPatternBrush::NPatternBrush(class NColor const &,unsigned char,unsigned char const *,int,char,char,class NColor const &,int,int const * const,class NPalette *)
    NPatternBrush::NPatternBrush(class NColor const &,unsigned char,unsigned char,char,char,class NColor const &)
    NPatternBrush::NPatternBrush(class NPatternBrush const &)
    NPatternBrush::NPatternBrush(void)
    virtual NPatternBrush::~NPatternBrush(void)
    virtual void NPatternBrush::Create(class NColor const &,unsigned char,unsigned char const *,int,char,char,class NColor const &,int,int const * const,class NPalette *)
    virtual void NPatternBrush::Create(class NColor const &,unsigned char,unsigned char,char,char,class NColor const &)
    virtual void NPatternBrush::MakeTextureData(int)
    ```

??? example "`NUGMAccess` — 9 members"

    ```
    class NUGMAccess & NUGMAccess::operator=(class NUGMAccess const &)
    int NUGMAccess::Close(void)
    int NUGMAccess::GetFBInfoDtd(unsigned long *,unsigned long *)
    int NUGMAccess::Open(unsigned long,unsigned long,unsigned long *)
    long NUGMAccess::GetSize(void)
    NUGMAccess::NUGMAccess(class NUGMAccess const &)
    NUGMAccess::NUGMAccess(void)
    unsigned long NUGMAccess::GetAddress(void)
    virtual NUGMAccess::~NUGMAccess(void)
    ```

??? example "`NVideoSurface` — 9 members"

    ```
    class NVideoSurface & NVideoSurface::operator=(class NVideoSurface const &)
    NVideoSurface::NVideoSurface(class NVideoSurface const &)
    NVideoSurface::NVideoSurface(void)
    virtual NVideoSurface::~NVideoSurface(void)
    void NVideoSurface::Hide(int)
    void NVideoSurface::RequestDisp(int)
    void NVideoSurface::RequestDither(int,int)
    void NVideoSurface::Show(int,int)
    void NVideoSurface::Show(int,int,int,int,int,int,int,int)
    ```

??? example "`NBitmapDrawResult` — 8 members"

    ```
    class NBitmapDrawResult & NBitmapDrawResult::operator=(class NBitmapDrawResult const &)
    long NBitmapDrawResult::GetAlphaUgmAddressSize(void)
    long NBitmapDrawResult::GetUgmAddressSize(void)
    NBitmapDrawResult::NBitmapDrawResult(class NBitmapDrawResult const &)
    NBitmapDrawResult::NBitmapDrawResult(void)
    unsigned long * NBitmapDrawResult::GetAlphaUgmAddress(void)
    unsigned long * NBitmapDrawResult::GetUgmAddress(void)
    virtual NBitmapDrawResult::~NBitmapDrawResult(void)
    ```

??? example "`NCanvasSymbolCache` — 8 members"

    ```
    class NMapSymbolCache * NCanvasSymbolCache::GetMapSymbol(unsigned char,unsigned short,unsigned long,unsigned long,unsigned long,int,unsigned char)
    class NUserSymbolCache * NCanvasSymbolCache::GetUserSymbol(unsigned char,unsigned short,unsigned long,int,unsigned char)
    NCanvasSymbolCache::NCanvasSymbolCache(class NCanvasSymbolCache const &)
    NCanvasSymbolCache::NCanvasSymbolCache(void)
    virtual NCanvasSymbolCache::~NCanvasSymbolCache(void)
    void NCanvasSymbolCache::Clear(void)
    void NCanvasSymbolCache::SortAndDelete(class NSymbolCacheBase * *,int,int)
    void NCanvasSymbolCache::Update(int)
    ```

??? example "`NEGLPixmap` — 8 members"

    ```
    int NEGLPixmap::IsEmpty(void)
    int NEGLPixmap::IsHit(void *,unsigned long)
    NEGLPixmap::NEGLPixmap(void)
    virtual NEGLPixmap::~NEGLPixmap(void)
    void * NEGLPixmap::Create(void *,unsigned long,void *,int,int)
    void NEGLPixmap::Clear(void)
    void NEGLPixmap::DecRef(void)
    void NEGLPixmap::IncRef(void)
    ```

??? example "`NGifFileUtil` — 8 members"

    ```
    class NGifFileUtil & NGifFileUtil::operator=(class NGifFileUtil const &)
    NGifFileUtil::NGifFileUtil(class NAbstractFile *,class NString const &)
    NGifFileUtil::NGifFileUtil(class NGifFileUtil const &)
    NGifFileUtil::NGifFileUtil(unsigned char *,long)
    static int NGifFileUtil::CheckFileType(unsigned char *)
    static unsigned long NGifFileUtil::GetFileHeadSize(void)
    virtual int NGifFileUtil::Analyzer(class NInputStream *)
    virtual NGifFileUtil::~NGifFileUtil(void)
    ```

??? example "`NGraphicPerformanceResearcher` — 8 members"

    ```
    class NGraphicPerformanceResearcher & NGraphicPerformanceResearcher::operator=(class NGraphicPerformanceResearcher const &)
    NGraphicPerformanceResearcher::NGraphicPerformanceResearcher(class NGraphicPerformanceResearcher const &)
    NGraphicPerformanceResearcher::NGraphicPerformanceResearcher(void)
    static class NGraphicPerformanceResearcher * NGraphicPerformanceResearcher::GetGlobalClass(void)
    virtual NGraphicPerformanceResearcher::~NGraphicPerformanceResearcher(void)
    void NGraphicPerformanceResearcher::LogoutData(wchar_t *)
    void NGraphicPerformanceResearcher::Research(wchar_t *)
    void NGraphicPerformanceResearcher::Start(void)
    ```

??? example "`NImageFile` — 8 members"

    ```
    class NImageFile & NImageFile::operator=(class NImageFile const &)
    class NImageFileInfo const & NImageFile::GetFileInfo(void)
    enum NGL_IMG_FILE_TYPE NImageFile::CheckImageFileType(unsigned char *)
    NImageFile::NImageFile(class NAbstractFile &,class NString const &)
    NImageFile::NImageFile(class NImageFile const &)
    NImageFile::NImageFile(unsigned char *,long)
    unsigned long NImageFile::GetFileHeadMAXSize(void)
    virtual NImageFile::~NImageFile(void)
    ```

??? example "`NImageFileUtil` — 8 members"

    ```
    class NImageFileUtil & NImageFileUtil::operator=(class NImageFileUtil const &)
    NImageFileUtil::NImageFileUtil(class NAbstractFile *,class NString const &)
    NImageFileUtil::NImageFileUtil(class NImageFileUtil const &)
    NImageFileUtil::NImageFileUtil(unsigned char *,long)
    unsigned long NImageFileUtil::GetDwordData(unsigned char *)
    unsigned short NImageFileUtil::GetWordData(unsigned char *)
    virtual class NImageFileInfo const & NImageFileUtil::GetFileInfo(void)
    virtual NImageFileUtil::~NImageFileUtil(void)
    ```

??? example "`NJpegFileUtil` — 8 members"

    ```
    class NJpegFileUtil & NJpegFileUtil::operator=(class NJpegFileUtil const &)
    NJpegFileUtil::NJpegFileUtil(class NAbstractFile *,class NString const &)
    NJpegFileUtil::NJpegFileUtil(class NJpegFileUtil const &)
    NJpegFileUtil::NJpegFileUtil(unsigned char *,long)
    static int NJpegFileUtil::CheckFileType(unsigned char *)
    static unsigned long NJpegFileUtil::GetFileHeadSize(void)
    virtual int NJpegFileUtil::Analyzer(class NInputStream *)
    virtual NJpegFileUtil::~NJpegFileUtil(void)
    ```

??? example "`NPixmapManager` — 8 members"

    ```
    class NEGLPixmap * NPixmapManager::FindPixmap(void *,unsigned long)
    int NPixmapManager::Create(int,int,int,void * const,void * const,unsigned long)
    int NPixmapManager::Create(int,int,void * const &,void * const &,unsigned long,unsigned long)
    int NPixmapManager::IsCreated(void)const
    NPixmapManager::NPixmapManager(void)
    NPixmapManager::~NPixmapManager(void)
    void * NPixmapManager::GetSurface(unsigned long)const
    void NPixmapManager::Delete(void)
    ```

??? example "`NPngFileUtil` — 8 members"

    ```
    class NPngFileUtil & NPngFileUtil::operator=(class NPngFileUtil const &)
    NPngFileUtil::NPngFileUtil(class NAbstractFile *,class NString const &)
    NPngFileUtil::NPngFileUtil(class NPngFileUtil const &)
    NPngFileUtil::NPngFileUtil(unsigned char *,long)
    static int NPngFileUtil::CheckFileType(unsigned char *)
    static unsigned long NPngFileUtil::GetFileHeadSize(void)
    virtual int NPngFileUtil::Analyzer(class NInputStream *)
    virtual NPngFileUtil::~NPngFileUtil(void)
    ```

??? example "`NSymbolRLEncode24` — 8 members"

    ```
    class NSymbolRLEncode24 & NSymbolRLEncode24::operator=(class NSymbolRLEncode24 const &)
    NSymbolRLEncode24::NSymbolRLEncode24(class NSymbolRLEncode24 const &)
    NSymbolRLEncode24::NSymbolRLEncode24(void)
    unsigned long NSymbolRLEncode24::three_d2word2(unsigned char *)
    virtual NSymbolRLEncode24::~NSymbolRLEncode24(void)
    virtual void NSymbolRLEncode24::Encode(unsigned char *)
    virtual void NSymbolRLEncode24::Set(unsigned char const *,int)
    void NSymbolRLEncode24::d2word_three(unsigned long,unsigned char *)
    ```

??? example "`NSymbolRLEncode8` — 8 members"

    ```
    class NSymbolRLEncode8 & NSymbolRLEncode8::operator=(class NSymbolRLEncode8 const &)
    NSymbolRLEncode8::NSymbolRLEncode8(class NSymbolRLEncode8 const &)
    NSymbolRLEncode8::NSymbolRLEncode8(void)
    virtual int NSymbolRLEncode8::GetEncodeSize(void)const
    virtual int NSymbolRLEncode8::GetRawDataSize(void)const
    virtual NSymbolRLEncode8::~NSymbolRLEncode8(void)
    virtual void NSymbolRLEncode8::Encode(unsigned char *)
    virtual void NSymbolRLEncode8::Set(unsigned char const *,int)
    ```

??? example "`NUGMBlock` — 8 members"

    ```
    int NUGMBlock::FreeUGMAccess(void)
    int NUGMBlock::Init(unsigned long,void *,int)
    NUGMBlock::NUGMBlock(void)
    unsigned long NUGMBlock::GetAddress(void)
    unsigned long NUGMBlock::GetPhysicalAddress(void)
    unsigned long NUGMBlock::GetSize(void)
    virtual NUGMBlock::~NUGMBlock(void)
    void * NUGMBlock::GetHandle(void)
    ```

??? example "`NAlphaInfoObjListIterator` — 7 members"

    ```
    class NAlphaInfo * NAlphaInfoObjListIterator::Current(void)const
    class NAlphaInfo * NAlphaInfoObjListIterator::operator()(void)
    class NAlphaInfoObjListIterator & NAlphaInfoObjListIterator::operator=(class NAlphaInfoObjListIterator const &)
    NAlphaInfoObjListIterator::NAlphaInfoObjListIterator(class NAlphaInfoObjList const &,long)
    NAlphaInfoObjListIterator::NAlphaInfoObjListIterator(class NAlphaInfoObjListIterator const &)
    NAlphaInfoObjListIterator::NAlphaInfoObjListIterator(void)
    virtual NAlphaInfoObjListIterator::~NAlphaInfoObjListIterator(void)
    ```

??? example "`NBitmapBlockInfoObjListIterator` — 7 members"

    ```
    class NBitmapBlockInfo * NBitmapBlockInfoObjListIterator::Current(void)const
    class NBitmapBlockInfo * NBitmapBlockInfoObjListIterator::operator()(void)
    class NBitmapBlockInfoObjListIterator & NBitmapBlockInfoObjListIterator::operator=(class NBitmapBlockInfoObjListIterator const &)
    NBitmapBlockInfoObjListIterator::NBitmapBlockInfoObjListIterator(class NBitmapBlockInfoObjList const &,long)
    NBitmapBlockInfoObjListIterator::NBitmapBlockInfoObjListIterator(class NBitmapBlockInfoObjListIterator const &)
    NBitmapBlockInfoObjListIterator::NBitmapBlockInfoObjListIterator(void)
    virtual NBitmapBlockInfoObjListIterator::~NBitmapBlockInfoObjListIterator(void)
    ```

??? example "`NDotPen` — 7 members"

    ```
    class NDotPen & NDotPen::operator=(class NDotPen const &)
    NDotPen::NDotPen(class NDotPen const &)
    NDotPen::NDotPen(int,class NColor const &)
    NDotPen::NDotPen(void)
    virtual NDotPen::~NDotPen(void)
    virtual void NDotPen::Create(int,class NColor const &)
    virtual void NDotPen::SetTransparentEnable(int)
    ```

??? example "`NGDISurface` — 7 members"

    ```
    class NGDISurface & NGDISurface::operator=(class NGDISurface const &)
    NGDISurface::NGDISurface(class NGDISurface const &)
    NGDISurface::NGDISurface(void)
    virtual NGDISurface::~NGDISurface(void)
    void NGDISurface::Hide(void)
    void NGDISurface::Show(int,int,int,int)
    void NGDISurface::Show(void)
    ```

??? example "`NGraphicPerformanceResearchResult` — 7 members"

    ```
    class NGraphicPerformanceResearchResult & NGraphicPerformanceResearchResult::operator=(class NGraphicPerformanceResearchResult const &)
    NGraphicPerformanceResearchResult::NGraphicPerformanceResearchResult(class NGraphicPerformanceResearchResult const &)
    NGraphicPerformanceResearchResult::NGraphicPerformanceResearchResult(void)
    virtual NGraphicPerformanceResearchResult::~NGraphicPerformanceResearchResult(void)
    void NGraphicPerformanceResearchResult::Clear(void)
    void NGraphicPerformanceResearchResult::LogoutData(wchar_t *)
    void NGraphicPerformanceResearchResult::SetData(wchar_t *,int,int,int,int)
    ```

??? example "`NMapSymbolCacheObjListIterator` — 7 members"

    ```
    class NMapSymbolCache * NMapSymbolCacheObjListIterator::Current(void)const
    class NMapSymbolCache * NMapSymbolCacheObjListIterator::operator()(void)
    class NMapSymbolCacheObjListIterator & NMapSymbolCacheObjListIterator::operator=(class NMapSymbolCacheObjListIterator const &)
    NMapSymbolCacheObjListIterator::NMapSymbolCacheObjListIterator(class NMapSymbolCacheObjList const &,long)
    NMapSymbolCacheObjListIterator::NMapSymbolCacheObjListIterator(class NMapSymbolCacheObjListIterator const &)
    NMapSymbolCacheObjListIterator::NMapSymbolCacheObjListIterator(void)
    virtual NMapSymbolCacheObjListIterator::~NMapSymbolCacheObjListIterator(void)
    ```

??? example "`NOGLES11Manager` — 7 members"

    ```
    int NOGLES11Manager::Initialize(int,int,unsigned long,unsigned long)
    int NOGLES11Manager::MakeCurrent(unsigned long)
    NOGLES11Manager::NOGLES11Manager(void)
    NOGLES11Manager::~NOGLES11Manager(void)
    void * NOGLES11Manager::GetDisplay(void)
    void NOGLES11Manager::Finalize(void)
    void NOGLES11Manager::UnBindContext(void)
    ```

??? example "`NUGMBlockListIterator` — 7 members"

    ```
    class NUGMBlock * NUGMBlockListIterator::Current(void)const
    class NUGMBlock * NUGMBlockListIterator::operator()(void)
    class NUGMBlockListIterator & NUGMBlockListIterator::operator=(class NUGMBlockListIterator const &)
    NUGMBlockListIterator::NUGMBlockListIterator(class NUGMBlockList const &,long)
    NUGMBlockListIterator::NUGMBlockListIterator(class NUGMBlockListIterator const &)
    NUGMBlockListIterator::NUGMBlockListIterator(void)
    virtual NUGMBlockListIterator::~NUGMBlockListIterator(void)
    ```

??? example "`NUserClipInfoObjListIterator` — 7 members"

    ```
    class NUserClipInfo * NUserClipInfoObjListIterator::Current(void)const
    class NUserClipInfo * NUserClipInfoObjListIterator::operator()(void)
    class NUserClipInfoObjListIterator & NUserClipInfoObjListIterator::operator=(class NUserClipInfoObjListIterator const &)
    NUserClipInfoObjListIterator::NUserClipInfoObjListIterator(class NUserClipInfoObjList const &,long)
    NUserClipInfoObjListIterator::NUserClipInfoObjListIterator(class NUserClipInfoObjListIterator const &)
    NUserClipInfoObjListIterator::NUserClipInfoObjListIterator(void)
    virtual NUserClipInfoObjListIterator::~NUserClipInfoObjListIterator(void)
    ```

??? example "`NUserSymbolCacheObjListIterator` — 7 members"

    ```
    class NUserSymbolCache * NUserSymbolCacheObjListIterator::Current(void)const
    class NUserSymbolCache * NUserSymbolCacheObjListIterator::operator()(void)
    class NUserSymbolCacheObjListIterator & NUserSymbolCacheObjListIterator::operator=(class NUserSymbolCacheObjListIterator const &)
    NUserSymbolCacheObjListIterator::NUserSymbolCacheObjListIterator(class NUserSymbolCacheObjList const &,long)
    NUserSymbolCacheObjListIterator::NUserSymbolCacheObjListIterator(class NUserSymbolCacheObjListIterator const &)
    NUserSymbolCacheObjListIterator::NUserSymbolCacheObjListIterator(void)
    virtual NUserSymbolCacheObjListIterator::~NUserSymbolCacheObjListIterator(void)
    ```

??? example "`NChromakeyPen` — 6 members"

    ```
    class NChromakeyPen & NChromakeyPen::operator=(class NChromakeyPen const &)
    NChromakeyPen::NChromakeyPen(class NChromakeyPen const &)
    NChromakeyPen::NChromakeyPen(void)
    virtual NChromakeyPen::~NChromakeyPen(void)
    virtual void NChromakeyPen::Create(int,class NColor const &)
    virtual void NChromakeyPen::SetTransparentEnable(int)
    ```

??? example "`NClipInfo` — 6 members"

    ```
    int NClipInfo::Update(struct tagNPOINT,class NRect &)
    NClipInfo::NClipInfo(void)
    virtual NClipInfo::~NClipInfo(void)
    void NClipInfo::SetUserClip(unsigned long,int,int,int,int)
    void NClipInfo::Skip(unsigned long)
    void NClipInfo::Update(class NRect &)
    ```

??? example "`NGraphicFrameReadInfo` — 6 members"

    ```
    class NGraphicFrameReadInfo & NGraphicFrameReadInfo::operator=(class NGraphicFrameReadInfo const &)
    NGraphicFrameReadInfo::NGraphicFrameReadInfo(class NGraphicFrameReadInfo const &)
    NGraphicFrameReadInfo::NGraphicFrameReadInfo(enum NGL_READ_FRAME_TYPE,int)
    virtual NGraphicFrameReadInfo::~NGraphicFrameReadInfo(void)
    void NGraphicFrameReadInfo::ChangeOutputFrameFormat(enum NGL_OUTPUT_FRAME_FORMAT_TYPE)
    void NGraphicFrameReadInfo::SetReadFrameType(enum NGL_READ_FRAME_TYPE,int)
    ```

??? example "`NImageConvertParam` — 6 members"

    ```
    enum NGL_BMP_INTERPOLATION_MODE NImageConvertParam::GetInterpolation(void)
    int NImageConvertParam::GetResizeHeight(void)
    int NImageConvertParam::GetResizeWidth(void)
    NImageConvertParam::NImageConvertParam(void)
    virtual NImageConvertParam::~NImageConvertParam(void)
    void NImageConvertParam::SetInterpolation(enum NGL_BMP_INTERPOLATION_MODE)
    ```

??? example "`NNullPen` — 6 members"

    ```
    class NNullPen & NNullPen::operator=(class NNullPen const &)
    NNullPen::NNullPen(class NNullPen const &)
    NNullPen::NNullPen(void)
    virtual NNullPen::~NNullPen(void)
    virtual void NNullPen::Create(int,class NColor const &)
    virtual void NNullPen::SetTransparentEnable(int)
    ```

??? example "`NSemiTransparentBrush` — 6 members"

    ```
    class NSemiTransparentBrush & NSemiTransparentBrush::operator=(class NSemiTransparentBrush const &)
    NSemiTransparentBrush::NSemiTransparentBrush(class NColor const &)
    NSemiTransparentBrush::NSemiTransparentBrush(class NSemiTransparentBrush const &)
    NSemiTransparentBrush::NSemiTransparentBrush(void)
    virtual NSemiTransparentBrush::~NSemiTransparentBrush(void)
    virtual void NSemiTransparentBrush::Create(class NColor const &)
    ```

??? example "`NSurfaceTransparentPen` — 6 members"

    ```
    class NSurfaceTransparentPen & NSurfaceTransparentPen::operator=(class NSurfaceTransparentPen const &)
    NSurfaceTransparentPen::NSurfaceTransparentPen(class NSurfaceTransparentPen const &)
    NSurfaceTransparentPen::NSurfaceTransparentPen(void)
    virtual NSurfaceTransparentPen::~NSurfaceTransparentPen(void)
    virtual void NSurfaceTransparentPen::Create(int,class NColor const &)
    virtual void NSurfaceTransparentPen::SetTransparentEnable(int)
    ```

??? example "`NSymbolRLDecode8` — 6 members"

    ```
    class NSymbolRLDecode8 & NSymbolRLDecode8::operator=(class NSymbolRLDecode8 const &)
    NSymbolRLDecode8::NSymbolRLDecode8(class NSymbolRLDecode8 const &)
    NSymbolRLDecode8::NSymbolRLDecode8(void)
    virtual int NSymbolRLDecode8::Set(unsigned char const *)
    virtual NSymbolRLDecode8::~NSymbolRLDecode8(void)
    virtual void NSymbolRLDecode8::Decode(unsigned char *)
    ```

??? example "`NSymbolRLEncode16` — 6 members"

    ```
    class NSymbolRLEncode16 & NSymbolRLEncode16::operator=(class NSymbolRLEncode16 const &)
    NSymbolRLEncode16::NSymbolRLEncode16(class NSymbolRLEncode16 const &)
    NSymbolRLEncode16::NSymbolRLEncode16(void)
    virtual NSymbolRLEncode16::~NSymbolRLEncode16(void)
    virtual void NSymbolRLEncode16::Encode(unsigned char *)
    virtual void NSymbolRLEncode16::Set(unsigned char const *,int)
    ```

??? example "`NSymbolRLEncode4` — 6 members"

    ```
    class NSymbolRLEncode4 & NSymbolRLEncode4::operator=(class NSymbolRLEncode4 const &)
    NSymbolRLEncode4::NSymbolRLEncode4(class NSymbolRLEncode4 const &)
    NSymbolRLEncode4::NSymbolRLEncode4(void)
    virtual NSymbolRLEncode4::~NSymbolRLEncode4(void)
    virtual void NSymbolRLEncode4::Encode(unsigned char *)
    virtual void NSymbolRLEncode4::Set(unsigned char const *,int)
    ```

??? example "`NUserClipInfo` — 6 members"

    ```
    NUserClipInfo::NUserClipInfo(void)
    virtual NUserClipInfo::~NUserClipInfo(void)
    void NUserClipInfo::EndClip(unsigned long,int,int,int,int)
    void NUserClipInfo::SetSkipAdr(unsigned long)
    void NUserClipInfo::StartClip(unsigned long,int,int,int,int)
    void NUserClipInfo::Update(struct tagNPOINT,class NRect &)
    ```

??? example "`RGXCtrl` — 6 members"

    ```
    int RGXCtrl::AllocMemory(unsigned long,int,int,struct RGX_Memory *)
    int RGXCtrl::Esc(int,int,void *,int,void *)
    int RGXCtrl::FreeMemory(struct RGX_Memory *)
    int RGXCtrl::GetRGXLog(int,void *,int,int *)
    RGXCtrl::RGXCtrl(void)
    RGXCtrl::~RGXCtrl(void)
    ```

??? example "`int const NOffscreenSurface` — 5 members"

    ```
    static int const NOffscreenSurface::MAX_SURF_WIDTH
    static int const NOffscreenSurface::MIN_SURF_HEIGHT
    static int const NOffscreenSurface::MIN_SURF_WIDTH
    static int const NOffscreenSurface::SYNC_NAME_STR_BUF_SIZE
    static int const NOffscreenSurface::WIDTH_SPACE
    ```

??? example "`NAlphaInfo` — 5 members"

    ```
    NAlphaInfo::NAlphaInfo(unsigned long,enum NGT_ALPHAINFO_TYPE,unsigned long)
    NAlphaInfo::NAlphaInfo(void)
    virtual NAlphaInfo::~NAlphaInfo(void)
    void NAlphaInfo::Backup(void)
    void NAlphaInfo::Update(unsigned char,unsigned char)
    ```

??? example "`NBmpDetailFileInfo` — 5 members"

    ```
    class NBmpDetailFileInfo & NBmpDetailFileInfo::operator=(class NBmpDetailFileInfo const &)
    NBmpDetailFileInfo::NBmpDetailFileInfo(class NBmpDetailFileInfo const &)
    NBmpDetailFileInfo::NBmpDetailFileInfo(void)
    unsigned short NBmpDetailFileInfo::GetBitCount(void)const
    virtual NBmpDetailFileInfo::~NBmpDetailFileInfo(void)
    ```

??? example "`NCanvasPenBrushCache` — 5 members"

    ```
    class NCanvasPenBrushCache & NCanvasPenBrushCache::operator=(class NCanvasPenBrushCache const &)
    NCanvasPenBrushCache::NCanvasPenBrushCache(class NCanvasPenBrushCache const &)
    NCanvasPenBrushCache::NCanvasPenBrushCache(void)
    virtual NCanvasPenBrushCache::~NCanvasPenBrushCache(void)
    void NCanvasPenBrushCache::Clear(void)
    ```

??? example "`NChromakeyBrush` — 5 members"

    ```
    class NChromakeyBrush & NChromakeyBrush::operator=(class NChromakeyBrush const &)
    NChromakeyBrush::NChromakeyBrush(class NChromakeyBrush const &)
    NChromakeyBrush::NChromakeyBrush(void)
    virtual NChromakeyBrush::~NChromakeyBrush(void)
    virtual void NChromakeyBrush::Create(class NColor const &)
    ```

??? example "`NNullBrush` — 5 members"

    ```
    class NNullBrush & NNullBrush::operator=(class NNullBrush const &)
    NNullBrush::NNullBrush(class NNullBrush const &)
    NNullBrush::NNullBrush(void)
    virtual NNullBrush::~NNullBrush(void)
    virtual void NNullBrush::Create(class NColor const &)
    ```

??? example "`NSurfaceTransparentBrush` — 5 members"

    ```
    class NSurfaceTransparentBrush & NSurfaceTransparentBrush::operator=(class NSurfaceTransparentBrush const &)
    NSurfaceTransparentBrush::NSurfaceTransparentBrush(class NSurfaceTransparentBrush const &)
    NSurfaceTransparentBrush::NSurfaceTransparentBrush(void)
    virtual NSurfaceTransparentBrush::~NSurfaceTransparentBrush(void)
    virtual void NSurfaceTransparentBrush::Create(class NColor const &)
    ```

??? example "`NSymbolCacheBase` — 5 members"

    ```
    bool NSymbolCacheBase::operator>(class NSymbolCacheBase const &)
    NSymbolCacheBase::NSymbolCacheBase(class NSymbolCacheBase &)
    NSymbolCacheBase::NSymbolCacheBase(void)
    virtual NSymbolCacheBase::~NSymbolCacheBase(void)
    void NSymbolCacheBase::UpdateRef(int)
    ```

??? example "`NSymbolRLDecode16` — 5 members"

    ```
    class NSymbolRLDecode16 & NSymbolRLDecode16::operator=(class NSymbolRLDecode16 const &)
    NSymbolRLDecode16::NSymbolRLDecode16(class NSymbolRLDecode16 const &)
    NSymbolRLDecode16::NSymbolRLDecode16(void)
    virtual NSymbolRLDecode16::~NSymbolRLDecode16(void)
    virtual void NSymbolRLDecode16::Decode(unsigned char *)
    ```

??? example "`NSymbolRLDecode24` — 5 members"

    ```
    class NSymbolRLDecode24 & NSymbolRLDecode24::operator=(class NSymbolRLDecode24 const &)
    NSymbolRLDecode24::NSymbolRLDecode24(class NSymbolRLDecode24 const &)
    NSymbolRLDecode24::NSymbolRLDecode24(void)
    virtual NSymbolRLDecode24::~NSymbolRLDecode24(void)
    virtual void NSymbolRLDecode24::Decode(unsigned char *)
    ```

??? example "`NSymbolRLDecode4` — 5 members"

    ```
    class NSymbolRLDecode4 & NSymbolRLDecode4::operator=(class NSymbolRLDecode4 const &)
    NSymbolRLDecode4::NSymbolRLDecode4(class NSymbolRLDecode4 const &)
    NSymbolRLDecode4::NSymbolRLDecode4(void)
    virtual NSymbolRLDecode4::~NSymbolRLDecode4(void)
    virtual void NSymbolRLDecode4::Decode(unsigned char *)
    ```

??? example "`NBitmapBlockInfo` — 4 members"

    ```
    class NBitmapBlockInfo & NBitmapBlockInfo::operator=(class NBitmapBlockInfo const &)
    NBitmapBlockInfo::NBitmapBlockInfo(class NBitmapBlockInfo const &)
    NBitmapBlockInfo::NBitmapBlockInfo(void)
    virtual NBitmapBlockInfo::~NBitmapBlockInfo(void)
    ```

??? example "`NCanvasRenderInfo` — 4 members"

    ```
    class NCanvasRenderInfo & NCanvasRenderInfo::operator=(class NCanvasRenderInfo const &)
    NCanvasRenderInfo::NCanvasRenderInfo(class NCanvasRenderInfo const &)
    NCanvasRenderInfo::NCanvasRenderInfo(void)
    virtual NCanvasRenderInfo::~NCanvasRenderInfo(void)
    ```

??? example "`NDetailFileInfo` — 4 members"

    ```
    class NDetailFileInfo & NDetailFileInfo::operator=(class NDetailFileInfo const &)
    NDetailFileInfo::NDetailFileInfo(class NDetailFileInfo const &)
    NDetailFileInfo::NDetailFileInfo(void)
    virtual NDetailFileInfo::~NDetailFileInfo(void)
    ```

??? example "`NDirectRenderInfo` — 4 members"

    ```
    class NDirectRenderInfo & NDirectRenderInfo::operator=(class NDirectRenderInfo const &)
    NDirectRenderInfo::NDirectRenderInfo(class NDirectRenderInfo const &)
    NDirectRenderInfo::NDirectRenderInfo(void)
    virtual NDirectRenderInfo::~NDirectRenderInfo(void)
    ```

??? example "`NDPMarkPtn` — 4 members"

    ```
    class NDPMarkPtn & NDPMarkPtn::operator=(class NDPMarkPtn const &)
    NDPMarkPtn::NDPMarkPtn(class NDPMarkPtn const &)
    NDPMarkPtn::NDPMarkPtn(void)
    virtual NDPMarkPtn::~NDPMarkPtn(void)
    ```

??? example "`NImageConvert` — 4 members"

    ```
    int NImageConvert::Convert(class NImageConvertParam *,class NImageConvertResult *)
    NImageConvert::NImageConvert(void)
    virtual NImageConvert::~NImageConvert(void)
    void NImageConvert::Cancel(void)
    ```

??? example "`NPresetColor` — 4 members"

    ```
    NPresetColor::NPresetColor(void)
    struct tagRGBQUAD NPresetColor::CheckAvoid(struct tagRGBQUAD)
    unsigned long NPresetColor::CheckAvoid(unsigned long)
    virtual NPresetColor::~NPresetColor(void)
    ```

??? example "`NResizeImageParam` — 4 members"

    ```
    class NResizeImageParam & NResizeImageParam::operator=(class NResizeImageParam const &)
    NResizeImageParam::NResizeImageParam(class NResizeImageParam const &)
    NResizeImageParam::NResizeImageParam(void)
    virtual NResizeImageParam::~NResizeImageParam(void)
    ```

??? example "`NResizeImageResult` — 4 members"

    ```
    class NResizeImageResult & NResizeImageResult::operator=(class NResizeImageResult const &)
    NResizeImageResult::NResizeImageResult(class NResizeImageResult const &)
    NResizeImageResult::NResizeImageResult(void)
    virtual NResizeImageResult::~NResizeImageResult(void)
    ```

??? example "`NSymbolDrawInfo` — 4 members"

    ```
    class NSymbolDrawInfo & NSymbolDrawInfo::operator=(class NSymbolDrawInfo const &)
    NSymbolDrawInfo::NSymbolDrawInfo(class NSymbolDrawInfo const &)
    NSymbolDrawInfo::NSymbolDrawInfo(void)
    virtual NSymbolDrawInfo::~NSymbolDrawInfo(void)
    ```

??? example "`NSymbolRLDecode` — 4 members"

    ```
    class NSymbolRLDecode & NSymbolRLDecode::operator=(class NSymbolRLDecode const &)
    NSymbolRLDecode::NSymbolRLDecode(class NSymbolRLDecode const &)
    NSymbolRLDecode::NSymbolRLDecode(void)
    virtual NSymbolRLDecode::~NSymbolRLDecode(void)
    ```

??? example "`NSymbolRLEncode` — 4 members"

    ```
    class NSymbolRLEncode & NSymbolRLEncode::operator=(class NSymbolRLEncode const &)
    NSymbolRLEncode::NSymbolRLEncode(class NSymbolRLEncode const &)
    NSymbolRLEncode::NSymbolRLEncode(void)
    virtual NSymbolRLEncode::~NSymbolRLEncode(void)
    ```

??? example "`struct tagNPOINT const * const NCanvas` — 4 members"

    ```
    static struct tagNPOINT const * const NCanvas::bold_tbl
    static struct tagNPOINT const * const NCanvas::extra_tbl
    static struct tagNPOINT const * const NCanvas::heavy_tbl
    static struct tagNPOINT const * const NCanvas::normal_tbl
    ```

??? example "`struct tagNPOINT const * const NFontDraw` — 4 members"

    ```
    static struct tagNPOINT const * const NFontDraw::m_bold_tbl
    static struct tagNPOINT const * const NFontDraw::m_extra_tbl
    static struct tagNPOINT const * const NFontDraw::m_heavy_tbl
    static struct tagNPOINT const * const NFontDraw::m_normal_tbl
    ```

??? example "`NChromakeyColor` — 3 members"

    ```
    NChromakeyColor::NChromakeyColor(void)
    virtual class NColor NChromakeyColor::GetAvoid(void)
    virtual NChromakeyColor::~NChromakeyColor(void)
    ```

??? example "`NMapSymbolCache` — 3 members"

    ```
    NMapSymbolCache::NMapSymbolCache(class NMapSymbolCache &)
    NMapSymbolCache::NMapSymbolCache(void)
    virtual NMapSymbolCache::~NMapSymbolCache(void)
    ```

??? example "`NTransColor` — 3 members"

    ```
    NTransColor::NTransColor(void)
    virtual class NColor NTransColor::GetAvoid(void)
    virtual NTransColor::~NTransColor(void)
    ```

??? example "`NUserSymbolCache` — 3 members"

    ```
    NUserSymbolCache::NUserSymbolCache(class NUserSymbolCache &)
    NUserSymbolCache::NUserSymbolCache(void)
    virtual NUserSymbolCache::~NUserSymbolCache(void)
    ```

??? example "`NSurfaceManager` — 2 members"

    ```
    NSurfaceManager::NSurfaceManager(void)
    virtual NSurfaceManager::~NSurfaceManager(void)
    ```

??? example "`wchar_t * NGif` — 2 members"

    ```
    static wchar_t * NGif::message
    static wchar_t * NGif::string
    ```

??? example "`bool NGif` — 1 members"

    ```
    static bool NGif::s_global_color_table_default_initialized
    ```

??? example "`class NEGLPixmap * NPixmapManager` — 1 members"

    ```
    static class NEGLPixmap * NPixmapManager::g_EGLPixmap
    ```

??? example "`class NGraphicDevice * NGraphicDevice` — 1 members"

    ```
    static class NGraphicDevice * NGraphicDevice::_instance
    ```

??? example "`class NGraphicPerformanceResearcher * NGraphicPerformanceResearcher` — 1 members"

    ```
    static class NGraphicPerformanceResearcher * NGraphicPerformanceResearcher::global_pr
    ```

??? example "`class NSyncObject NGLESObject` — 1 members"

    ```
    static class NSyncObject NGLESObject::m_Sync
    ```

??? example "`class NSyncObject NGraphicDevice` — 1 members"

    ```
    static class NSyncObject NGraphicDevice::gdev_sync
    ```

??? example "`class NSyncObject NOGLES11Manager` — 1 members"

    ```
    static class NSyncObject NOGLES11Manager::g_Sync
    ```

??? example "`class NSyncObject NUGM` — 1 members"

    ```
    static class NSyncObject NUGM::m_InstanceLock
    ```

??? example "`class NUGM * NUGM` — 1 members"

    ```
    static class NUGM * NUGM::m_Instance
    ```

??? example "`const NAlphaBlendCanvas` — 1 members"

    ```
    const NAlphaBlendCanvas::`vftable'
    ```

??? example "`const NAlphaCanvas` — 1 members"

    ```
    const NAlphaCanvas::`vftable'
    ```

??? example "`const NAlphaCanvasList` — 1 members"

    ```
    const NAlphaCanvasList::`vftable'
    ```

??? example "`const NAlphaInfo` — 1 members"

    ```
    const NAlphaInfo::`vftable'
    ```

??? example "`const NAlphaInfoObjList` — 1 members"

    ```
    const NAlphaInfoObjList::`vftable'
    ```

??? example "`const NAlphaInfoObjListIterator` — 1 members"

    ```
    const NAlphaInfoObjListIterator::`vftable'
    ```

??? example "`const NAlphaProcWindowCanvas` — 1 members"

    ```
    const NAlphaProcWindowCanvas::`vftable'
    ```

??? example "`const NAlphaWindowCanvas` — 1 members"

    ```
    const NAlphaWindowCanvas::`vftable'
    ```

??? example "`const NBitmap` — 1 members"

    ```
    const NBitmap::`vftable'
    ```

??? example "`const NBitmapBlockInfo` — 1 members"

    ```
    const NBitmapBlockInfo::`vftable'
    ```

??? example "`const NBitmapBlockInfoObjList` — 1 members"

    ```
    const NBitmapBlockInfoObjList::`vftable'
    ```

??? example "`const NBitmapBlockInfoObjListIterator` — 1 members"

    ```
    const NBitmapBlockInfoObjListIterator::`vftable'
    ```

??? example "`const NBitmapDrawParam` — 1 members"

    ```
    const NBitmapDrawParam::`vftable'
    ```

??? example "`const NBitmapDrawResult` — 1 members"

    ```
    const NBitmapDrawResult::`vftable'
    ```

??? example "`const NBitmapGetFileImageParam` — 1 members"

    ```
    const NBitmapGetFileImageParam::`vftable'
    ```

??? example "`const NBitmapMemory` — 1 members"

    ```
    const NBitmapMemory::`vftable'
    ```

??? example "`const NBitmapVMem` — 1 members"

    ```
    const NBitmapVMem::`vftable'
    ```

??? example "`const NBmpDetailFileInfo` — 1 members"

    ```
    const NBmpDetailFileInfo::`vftable'
    ```

??? example "`const NBmpFileUtil` — 1 members"

    ```
    const NBmpFileUtil::`vftable'
    ```

??? example "`const NBrush` — 1 members"

    ```
    const NBrush::`vftable'
    ```

??? example "`const NCanvas` — 1 members"

    ```
    const NCanvas::`vftable'
    ```

??? example "`const NCanvasBase` — 1 members"

    ```
    const NCanvasBase::`vftable'
    ```

??? example "`const NCanvasList` — 1 members"

    ```
    const NCanvasList::`vftable'
    ```

??? example "`const NCanvasPenBrushCache` — 1 members"

    ```
    const NCanvasPenBrushCache::`vftable'
    ```

??? example "`const NCanvasRenderInfo` — 1 members"

    ```
    const NCanvasRenderInfo::`vftable'
    ```

??? example "`const NCanvasSymbolCache` — 1 members"

    ```
    const NCanvasSymbolCache::`vftable'
    ```

??? example "`const NChromakeyBrush` — 1 members"

    ```
    const NChromakeyBrush::`vftable'
    ```

??? example "`const NChromakeyColor` — 1 members"

    ```
    const NChromakeyColor::`vftable'
    ```

??? example "`const NChromakeyPen` — 1 members"

    ```
    const NChromakeyPen::`vftable'
    ```

??? example "`const NClipInfo` — 1 members"

    ```
    const NClipInfo::`vftable'
    ```

??? example "`const NColor` — 1 members"

    ```
    const NColor::`vftable'
    ```

??? example "`const NDetailFileInfo` — 1 members"

    ```
    const NDetailFileInfo::`vftable'
    ```

??? example "`const NDirectRenderInfo` — 1 members"

    ```
    const NDirectRenderInfo::`vftable'
    ```

??? example "`const NDotPen` — 1 members"

    ```
    const NDotPen::`vftable'
    ```

??? example "`const NDPMarkPtn` — 1 members"

    ```
    const NDPMarkPtn::`vftable'
    ```

??? example "`const NEGLPixmap` — 1 members"

    ```
    const NEGLPixmap::`vftable'
    ```

??? example "`const NFontDraw` — 1 members"

    ```
    const NFontDraw::`vftable'
    ```

??? example "`const NGDISurface` — 1 members"

    ```
    const NGDISurface::`vftable'
    ```

??? example "`const NGif` — 1 members"

    ```
    const NGif::`vftable'
    ```

??? example "`const NGifFileUtil` — 1 members"

    ```
    const NGifFileUtil::`vftable'
    ```

??? example "`const NGraphicDevice` — 1 members"

    ```
    const NGraphicDevice::`vftable'
    ```

??? example "`const NGraphicDriver` — 1 members"

    ```
    const NGraphicDriver::`vftable'
    ```

??? example "`const NGraphicFrame` — 1 members"

    ```
    const NGraphicFrame::`vftable'
    ```

??? example "`const NGraphicFrameReadInfo` — 1 members"

    ```
    const NGraphicFrameReadInfo::`vftable'
    ```

??? example "`const NGraphicFrameReadResult` — 1 members"

    ```
    const NGraphicFrameReadResult::`vftable'
    ```

??? example "`const NGraphicPerformanceResearcher` — 1 members"

    ```
    const NGraphicPerformanceResearcher::`vftable'
    ```

??? example "`const NGraphicPerformanceResearchResult` — 1 members"

    ```
    const NGraphicPerformanceResearchResult::`vftable'
    ```

??? example "`const NGraphicsInitializer` — 1 members"

    ```
    const NGraphicsInitializer::`vftable'
    ```

??? example "`const NGraphicSystem` — 1 members"

    ```
    const NGraphicSystem::`vftable'
    ```

??? example "`const NImage` — 1 members"

    ```
    const NImage::`vftable'
    ```

??? example "`const NImageConvert` — 1 members"

    ```
    const NImageConvert::`vftable'
    ```

??? example "`const NImageConvertParam` — 1 members"

    ```
    const NImageConvertParam::`vftable'
    ```

??? example "`const NImageConvertResult` — 1 members"

    ```
    const NImageConvertResult::`vftable'
    ```

??? example "`const NImageFile` — 1 members"

    ```
    const NImageFile::`vftable'
    ```

??? example "`const NImageFileInfo` — 1 members"

    ```
    const NImageFileInfo::`vftable'
    ```

??? example "`const NImageFileUtil` — 1 members"

    ```
    const NImageFileUtil::`vftable'
    ```

??? example "`const NInlineSymbol` — 1 members"

    ```
    const NInlineSymbol::`vftable'
    ```

??? example "`const NJpeg` — 1 members"

    ```
    const NJpeg::`vftable'
    ```

??? example "`const NJpegConvertParam` — 1 members"

    ```
    const NJpegConvertParam::`vftable'
    ```

??? example "`const NJpegFileUtil` — 1 members"

    ```
    const NJpegFileUtil::`vftable'
    ```

??? example "`const NMapLargeSymbol` — 1 members"

    ```
    const NMapLargeSymbol::`vftable'
    ```

??? example "`const NMapMediumSymbol` — 1 members"

    ```
    const NMapMediumSymbol::`vftable'
    ```

??? example "`const NMapPrioritizeSymbol` — 1 members"

    ```
    const NMapPrioritizeSymbol::`vftable'
    ```

??? example "`const NMapSmallSymbol` — 1 members"

    ```
    const NMapSmallSymbol::`vftable'
    ```

??? example "`const NMapSymbol` — 1 members"

    ```
    const NMapSymbol::`vftable'
    ```

??? example "`const NMapSymbolCache` — 1 members"

    ```
    const NMapSymbolCache::`vftable'
    ```

??? example "`const NMapSymbolCacheObjList` — 1 members"

    ```
    const NMapSymbolCacheObjList::`vftable'
    ```

??? example "`const NMapSymbolCacheObjListIterator` — 1 members"

    ```
    const NMapSymbolCacheObjListIterator::`vftable'
    ```

??? example "`const NMapXLargeSymbol` — 1 members"

    ```
    const NMapXLargeSymbol::`vftable'
    ```

??? example "`const NNaviWindow` — 1 members"

    ```
    const NNaviWindow::`vftable'
    ```

??? example "`const NNcm` — 1 members"

    ```
    const NNcm::`vftable'
    ```

??? example "`const NNullBrush` — 1 members"

    ```
    const NNullBrush::`vftable'
    ```

??? example "`const NNullPen` — 1 members"

    ```
    const NNullPen::`vftable'
    ```

??? example "`const NOffscreenSurface` — 1 members"

    ```
    const NOffscreenSurface::`vftable'
    ```

??? example "`const NPalette` — 1 members"

    ```
    const NPalette::`vftable'
    ```

??? example "`const NPatternBrush` — 1 members"

    ```
    const NPatternBrush::`vftable'
    ```

??? example "`const NPatternPen` — 1 members"

    ```
    const NPatternPen::`vftable'
    ```

??? example "`const NPen` — 1 members"

    ```
    const NPen::`vftable'
    ```

??? example "`const NPng` — 1 members"

    ```
    const NPng::`vftable'
    ```

??? example "`const NPngConvertParam` — 1 members"

    ```
    const NPngConvertParam::`vftable'
    ```

??? example "`const NPngFileUtil` — 1 members"

    ```
    const NPngFileUtil::`vftable'
    ```

??? example "`const NPresetColor` — 1 members"

    ```
    const NPresetColor::`vftable'
    ```

??? example "`const NPrimarySurface` — 1 members"

    ```
    const NPrimarySurface::`vftable'
    ```

??? example "`const NProcWindowCanvas` — 1 members"

    ```
    const NProcWindowCanvas::`vftable'
    ```

??? example "`const NRect` — 1 members"

    ```
    const NRect::`vftable'
    ```

??? example "`const NResizeImageParam` — 1 members"

    ```
    const NResizeImageParam::`vftable'
    ```

??? example "`const NResizeImageResult` — 1 members"

    ```
    const NResizeImageResult::`vftable'
    ```

??? example "`const NSemiTransparentBrush` — 1 members"

    ```
    const NSemiTransparentBrush::`vftable'
    ```

??? example "`const NSurface` — 1 members"

    ```
    const NSurface::`vftable'
    ```

??? example "`const NSurfaceFlipManager` — 1 members"

    ```
    const NSurfaceFlipManager::`vftable'
    ```

??? example "`const NSurfaceManager` — 1 members"

    ```
    const NSurfaceManager::`vftable'
    ```

??? example "`const NSurfaceTransparentBrush` — 1 members"

    ```
    const NSurfaceTransparentBrush::`vftable'
    ```

??? example "`const NSurfaceTransparentPen` — 1 members"

    ```
    const NSurfaceTransparentPen::`vftable'
    ```

??? example "`const NSymbol` — 1 members"

    ```
    const NSymbol::`vftable'
    ```

??? example "`const NSymbolCacheBase` — 1 members"

    ```
    const NSymbolCacheBase::`vftable'
    ```

??? example "`const NSymbolDrawBuffer` — 1 members"

    ```
    const NSymbolDrawBuffer::`vftable'
    ```

??? example "`const NSymbolDrawInfo` — 1 members"

    ```
    const NSymbolDrawInfo::`vftable'
    ```

??? example "`const NSymbolRLDecode` — 1 members"

    ```
    const NSymbolRLDecode::`vftable'
    ```

??? example "`const NSymbolRLDecode16` — 1 members"

    ```
    const NSymbolRLDecode16::`vftable'
    ```

??? example "`const NSymbolRLDecode24` — 1 members"

    ```
    const NSymbolRLDecode24::`vftable'
    ```

??? example "`const NSymbolRLDecode4` — 1 members"

    ```
    const NSymbolRLDecode4::`vftable'
    ```

??? example "`const NSymbolRLDecode8` — 1 members"

    ```
    const NSymbolRLDecode8::`vftable'
    ```

??? example "`const NSymbolRLEncode` — 1 members"

    ```
    const NSymbolRLEncode::`vftable'
    ```

??? example "`const NSymbolRLEncode16` — 1 members"

    ```
    const NSymbolRLEncode16::`vftable'
    ```

??? example "`const NSymbolRLEncode24` — 1 members"

    ```
    const NSymbolRLEncode24::`vftable'
    ```

??? example "`const NSymbolRLEncode4` — 1 members"

    ```
    const NSymbolRLEncode4::`vftable'
    ```

??? example "`const NSymbolRLEncode8` — 1 members"

    ```
    const NSymbolRLEncode8::`vftable'
    ```

??? example "`const NTextureBrush` — 1 members"

    ```
    const NTextureBrush::`vftable'
    ```

??? example "`const NTransColor` — 1 members"

    ```
    const NTransColor::`vftable'
    ```

??? example "`const NTransformCanvas` — 1 members"

    ```
    const NTransformCanvas::`vftable'
    ```

??? example "`const NTransformParam` — 1 members"

    ```
    const NTransformParam::`vftable'
    ```

??? example "`const NUGMAccess` — 1 members"

    ```
    const NUGMAccess::`vftable'
    ```

??? example "`const NUGMBlock` — 1 members"

    ```
    const NUGMBlock::`vftable'
    ```

??? example "`const NUGMBlockList` — 1 members"

    ```
    const NUGMBlockList::`vftable'
    ```

??? example "`const NUGMBlockListIterator` — 1 members"

    ```
    const NUGMBlockListIterator::`vftable'
    ```

??? example "`const NUGMCanvasHead` — 1 members"

    ```
    const NUGMCanvasHead::`vftable'
    ```

??? example "`const NUserClipInfo` — 1 members"

    ```
    const NUserClipInfo::`vftable'
    ```

??? example "`const NUserClipInfoObjList` — 1 members"

    ```
    const NUserClipInfoObjList::`vftable'
    ```

??? example "`const NUserClipInfoObjListIterator` — 1 members"

    ```
    const NUserClipInfoObjListIterator::`vftable'
    ```

??? example "`const NUserSymbol` — 1 members"

    ```
    const NUserSymbol::`vftable'
    ```

??? example "`const NUserSymbolCache` — 1 members"

    ```
    const NUserSymbolCache::`vftable'
    ```

??? example "`const NUserSymbolCacheObjList` — 1 members"

    ```
    const NUserSymbolCacheObjList::`vftable'
    ```

??? example "`const NUserSymbolCacheObjListIterator` — 1 members"

    ```
    const NUserSymbolCacheObjListIterator::`vftable'
    ```

??? example "`const NVideoSurface` — 1 members"

    ```
    const NVideoSurface::`vftable'
    ```

??? example "`const NWindowCanvas` — 1 members"

    ```
    const NWindowCanvas::`vftable'
    ```

??? example "`const NWindowDataList` — 1 members"

    ```
    const NWindowDataList::`vftable'
    ```

??? example "`int NAlphaCanvas` — 1 members"

    ```
    static int NAlphaCanvas::alpha_canvas_name_num
    ```

??? example "`int NAlphaProcWindowCanvas` — 1 members"

    ```
    static int NAlphaProcWindowCanvas::alpha_proc_canvas_name_num
    ```

??? example "`int NAlphaWindowCanvas` — 1 members"

    ```
    static int NAlphaWindowCanvas::alpha_win_canvas_name_num
    ```

??? example "`int NCanvas` — 1 members"

    ```
    static int NCanvas::canvas_name_num
    ```

??? example "`int NCanvasBase` — 1 members"

    ```
    static int NCanvasBase::canvas_base_name_num
    ```

??? example "`int NOGLES11Manager` — 1 members"

    ```
    static int NOGLES11Manager::g_InitializeCount
    ```

??? example "`int NProcWindowCanvas` — 1 members"

    ```
    static int NProcWindowCanvas::proc_canvas_name_num
    ```

??? example "`int NTransformCanvas` — 1 members"

    ```
    static int NTransformCanvas::trn_canvas_name_num
    ```

??? example "`int NWindowCanvas` — 1 members"

    ```
    static int NWindowCanvas::win_canvas_name_num
    ```

??? example "`long NOGLES11Manager` — 1 members"

    ```
    static long NOGLES11Manager::m_ContextCnt
    ```

??? example "`short const * const NJpeg` — 1 members"

    ```
    static short const * const NJpeg::jpeg_chen_wangs_iclip
    ```

??? example "`short NBrush` — 1 members"

    ```
    static short NBrush::seq_no
    ```

??? example "`short NPen` — 1 members"

    ```
    static short NPen::seq_no
    ```

??? example "`unsigned char * NGif` — 1 members"

    ```
    static unsigned char * NGif::s_global_color_table_default
    ```

??? example "`unsigned long const NCanvasSymbolCache` — 1 members"

    ```
    static unsigned long const NCanvasSymbolCache::RELEASE_LIST_NUM
    ```

??? example "`unsigned long const NSymbolDrawInfo` — 1 members"

    ```
    static unsigned long const NSymbolDrawInfo::INVALID_SYMBGRP_ID
    ```

??? example "`void * NOGLES11Manager` — 1 members"

    ```
    static void * NOGLES11Manager::m_SharedContext
    ```

??? example "`wchar_t const * const NCanvasBase` — 1 members"

    ```
    static wchar_t const * const NCanvasBase::canvas_base_name_fixed
    ```

??? example "`wchar_t const * const NOffscreenSurface` — 1 members"

    ```
    static wchar_t const * const NOffscreenSurface::NGL_DYNAMIC_SURFACE_SYNC_NAME
    ```

