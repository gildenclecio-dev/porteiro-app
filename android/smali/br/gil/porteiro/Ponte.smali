.class public Lbr/gil/porteiro/Ponte;
.super Ljava/lang/Object;
.source "Ponte.java"

# interfaces
.implements Landroid/speech/tts/TextToSpeech$OnInitListener;

.field private act:Lbr/gil/porteiro/MainActivity;
.field private tts:Landroid/speech/tts/TextToSpeech;
.field private prefs:Landroid/content/SharedPreferences;
.field private volatile voz:I

.method public constructor <init>(Lbr/gil/porteiro/MainActivity;)V
    .locals 2
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, Lbr/gil/porteiro/Ponte;->act:Lbr/gil/porteiro/MainActivity;
    const/16 v0, -0x63
    iput v0, p0, Lbr/gil/porteiro/Ponte;->voz:I
    const-string v0, "dados"
    const/4 v1, 0x0
    invoke-virtual {p1, v0, v1}, Lbr/gil/porteiro/MainActivity;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v0
    iput-object v0, p0, Lbr/gil/porteiro/Ponte;->prefs:Landroid/content/SharedPreferences;
    new-instance v0, Landroid/speech/tts/TextToSpeech;
    invoke-direct {v0, p1, p0}, Landroid/speech/tts/TextToSpeech;-><init>(Landroid/content/Context;Landroid/speech/tts/TextToSpeech$OnInitListener;)V
    iput-object v0, p0, Lbr/gil/porteiro/Ponte;->tts:Landroid/speech/tts/TextToSpeech;
    return-void
.end method

.method public onInit(I)V
    .locals 4
    if-eqz p1, :ok
    const/4 v0, -0x2
    iput v0, p0, Lbr/gil/porteiro/Ponte;->voz:I
    return-void
    :ok
    iget-object v0, p0, Lbr/gil/porteiro/Ponte;->tts:Landroid/speech/tts/TextToSpeech;
    if-eqz v0, :fim
    new-instance v1, Ljava/util/Locale;
    const-string v2, "pt"
    const-string v3, "BR"
    invoke-direct {v1, v2, v3}, Ljava/util/Locale;-><init>(Ljava/lang/String;Ljava/lang/String;)V
    invoke-virtual {v0, v1}, Landroid/speech/tts/TextToSpeech;->setLanguage(Ljava/util/Locale;)I
    move-result v2
    iput v2, p0, Lbr/gil/porteiro/Ponte;->voz:I
    :fim
    return-void
.end method

.method public estado()I
    .locals 1
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    iget v0, p0, Lbr/gil/porteiro/Ponte;->voz:I
    return v0
.end method

.method public falar(Ljava/lang/String;)V
    .locals 4
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    iget-object v0, p0, Lbr/gil/porteiro/Ponte;->tts:Landroid/speech/tts/TextToSpeech;
    if-eqz v0, :fim
    const/4 v1, 0x0
    const/4 v2, 0x0
    const-string v3, "exp"
    invoke-virtual {v0, p1, v1, v2, v3}, Landroid/speech/tts/TextToSpeech;->speak(Ljava/lang/CharSequence;ILandroid/os/Bundle;Ljava/lang/String;)I
    :fim
    return-void
.end method

.method public parar()V
    .locals 1
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    iget-object v0, p0, Lbr/gil/porteiro/Ponte;->tts:Landroid/speech/tts/TextToSpeech;
    if-eqz v0, :fim
    invoke-virtual {v0}, Landroid/speech/tts/TextToSpeech;->stop()I
    :fim
    return-void
.end method

.method public falando()Z
    .locals 1
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    iget-object v0, p0, Lbr/gil/porteiro/Ponte;->tts:Landroid/speech/tts/TextToSpeech;
    if-eqz v0, :nao
    invoke-virtual {v0}, Landroid/speech/tts/TextToSpeech;->isSpeaking()Z
    move-result v0
    return v0
    :nao
    const/4 v0, 0x0
    return v0
.end method

.method public salvar(Ljava/lang/String;)V
    .locals 2
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    iget-object v0, p0, Lbr/gil/porteiro/Ponte;->prefs:Landroid/content/SharedPreferences;
    invoke-interface {v0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v0
    const-string v1, "s"
    invoke-interface {v0, v1, p1}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v0
    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->apply()V
    return-void
.end method

.method public carregar()Ljava/lang/String;
    .locals 3
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    iget-object v0, p0, Lbr/gil/porteiro/Ponte;->prefs:Landroid/content/SharedPreferences;
    const-string v1, "s"
    const-string v2, ""
    invoke-interface {v0, v1, v2}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v0
    return-object v0
.end method

.method public tela(Z)V
    .locals 1
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    iget-object v0, p0, Lbr/gil/porteiro/Ponte;->act:Lbr/gil/porteiro/MainActivity;
    iput-boolean p1, v0, Lbr/gil/porteiro/MainActivity;->noMenu:Z
    return-void
.end method

.method public desligar()V
    .locals 1
    iget-object v0, p0, Lbr/gil/porteiro/Ponte;->tts:Landroid/speech/tts/TextToSpeech;
    if-eqz v0, :fim
    invoke-virtual {v0}, Landroid/speech/tts/TextToSpeech;->shutdown()V
    :fim
    return-void
.end method
