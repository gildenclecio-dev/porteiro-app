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

.method public vozes()Ljava/lang/String;
    .locals 8
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    new-instance v0, Lorg/json/JSONArray;
    invoke-direct {v0}, Lorg/json/JSONArray;-><init>()V
    :try_start_0
    iget-object v1, p0, Lbr/gil/porteiro/Ponte;->tts:Landroid/speech/tts/TextToSpeech;
    if-eqz v1, :fim
    invoke-virtual {v1}, Landroid/speech/tts/TextToSpeech;->getVoices()Ljava/util/Set;
    move-result-object v1
    if-eqz v1, :fim
    invoke-interface {v1}, Ljava/util/Set;->iterator()Ljava/util/Iterator;
    move-result-object v1
    :laco
    invoke-interface {v1}, Ljava/util/Iterator;->hasNext()Z
    move-result v2
    if-eqz v2, :fim
    invoke-interface {v1}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v2
    check-cast v2, Landroid/speech/tts/Voice;
    invoke-virtual {v2}, Landroid/speech/tts/Voice;->getLocale()Ljava/util/Locale;
    move-result-object v3
    if-eqz v3, :laco
    invoke-virtual {v3}, Ljava/util/Locale;->getLanguage()Ljava/lang/String;
    move-result-object v4
    const-string v5, "pt"
    invoke-virtual {v5, v4}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v5
    if-nez v5, :lingua_ok
    const-string v5, "por"
    invoke-virtual {v5, v4}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v5
    if-eqz v5, :laco
    :lingua_ok
    invoke-virtual {v3}, Ljava/util/Locale;->getCountry()Ljava/lang/String;
    move-result-object v4
    const-string v5, "BR"
    invoke-virtual {v5, v4}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v5
    if-nez v5, :pais_ok
    const-string v5, "BRA"
    invoke-virtual {v5, v4}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v5
    if-eqz v5, :laco
    :pais_ok
    new-instance v3, Lorg/json/JSONObject;
    invoke-direct {v3}, Lorg/json/JSONObject;-><init>()V
    const-string v4, "n"
    invoke-virtual {v2}, Landroid/speech/tts/Voice;->getName()Ljava/lang/String;
    move-result-object v5
    invoke-virtual {v3, v4, v5}, Lorg/json/JSONObject;->put(Ljava/lang/String;Ljava/lang/Object;)Lorg/json/JSONObject;
    const-string v4, "q"
    invoke-virtual {v2}, Landroid/speech/tts/Voice;->getQuality()I
    move-result v5
    invoke-virtual {v3, v4, v5}, Lorg/json/JSONObject;->put(Ljava/lang/String;I)Lorg/json/JSONObject;
    const-string v4, "r"
    invoke-virtual {v2}, Landroid/speech/tts/Voice;->isNetworkConnectionRequired()Z
    move-result v5
    invoke-virtual {v3, v4, v5}, Lorg/json/JSONObject;->put(Ljava/lang/String;Z)Lorg/json/JSONObject;
    invoke-virtual {v2}, Landroid/speech/tts/Voice;->getFeatures()Ljava/util/Set;
    move-result-object v5
    const/4 v6, 0x0
    if-eqz v5, :sem_feat
    const-string v7, "notInstalled"
    invoke-interface {v5, v7}, Ljava/util/Set;->contains(Ljava/lang/Object;)Z
    move-result v6
    :sem_feat
    const-string v4, "x"
    invoke-virtual {v3, v4, v6}, Lorg/json/JSONObject;->put(Ljava/lang/String;Z)Lorg/json/JSONObject;
    invoke-virtual {v0, v3}, Lorg/json/JSONArray;->put(Ljava/lang/Object;)Lorg/json/JSONArray;
    goto :laco
    :fim
    invoke-virtual {v0}, Lorg/json/JSONArray;->toString()Ljava/lang/String;
    move-result-object v1
    :try_end_0
    .catch Ljava/lang/Throwable; {:try_start_0 .. :try_end_0} :erro
    return-object v1
    :erro
    const-string v1, "[]"
    return-object v1
.end method

.method public usarVoz(Ljava/lang/String;)Z
    .locals 4
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    :try_start_0
    iget-object v0, p0, Lbr/gil/porteiro/Ponte;->tts:Landroid/speech/tts/TextToSpeech;
    if-eqz v0, :nao
    invoke-virtual {v0}, Landroid/speech/tts/TextToSpeech;->getVoices()Ljava/util/Set;
    move-result-object v1
    if-eqz v1, :nao
    invoke-interface {v1}, Ljava/util/Set;->iterator()Ljava/util/Iterator;
    move-result-object v1
    :laco
    invoke-interface {v1}, Ljava/util/Iterator;->hasNext()Z
    move-result v2
    if-eqz v2, :nao
    invoke-interface {v1}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v2
    check-cast v2, Landroid/speech/tts/Voice;
    invoke-virtual {v2}, Landroid/speech/tts/Voice;->getName()Ljava/lang/String;
    move-result-object v3
    invoke-virtual {v3, p1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v3
    if-eqz v3, :laco
    invoke-virtual {v0, v2}, Landroid/speech/tts/TextToSpeech;->setVoice(Landroid/speech/tts/Voice;)I
    move-result v3
    :try_end_0
    .catch Ljava/lang/Throwable; {:try_start_0 .. :try_end_0} :nao
    if-nez v3, :nao
    const/4 v0, 0x1
    return v0
    :nao
    const/4 v0, 0x0
    return v0
.end method

.method public velocidade(F)V
    .locals 1
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    iget-object v0, p0, Lbr/gil/porteiro/Ponte;->tts:Landroid/speech/tts/TextToSpeech;
    if-eqz v0, :fim
    invoke-virtual {v0, p1}, Landroid/speech/tts/TextToSpeech;->setSpeechRate(F)I
    :fim
    return-void
.end method

# agenda o alarme (id "prova" ou "teste"); quando = milissegundos (Date.getTime() do JS)
.method public alarme(Ljava/lang/String;DLjava/lang/String;Ljava/lang/String;)V
    .locals 8
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    iget-object v0, p0, Lbr/gil/porteiro/Ponte;->act:Lbr/gil/porteiro/MainActivity;
    if-eqz v0, :fim
    double-to-long v4, p2
    move-object v2, v0
    move-object v3, p1
    move-object v6, p4
    move-object v7, p5
    invoke-static/range {v2 .. v7}, Lbr/gil/porteiro/Alarme;->agendar(Landroid/content/Context;Ljava/lang/String;JLjava/lang/String;Ljava/lang/String;)V
    :fim
    return-void
.end method
