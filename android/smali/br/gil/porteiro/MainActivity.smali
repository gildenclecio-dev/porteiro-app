.class public Lbr/gil/porteiro/MainActivity;
.super Landroid/app/Activity;
.source "MainActivity.java"

.field public web:Landroid/webkit/WebView;
.field public ponte:Lbr/gil/porteiro/Ponte;
.field public volatile noMenu:Z
.field public cromo:Lbr/gil/porteiro/Cromo;

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Landroid/app/Activity;-><init>()V
    return-void
.end method

.method protected onCreate(Landroid/os/Bundle;)V
    .locals 7
    invoke-super {p0, p1}, Landroid/app/Activity;->onCreate(Landroid/os/Bundle;)V

    new-instance v0, Landroid/webkit/WebView;
    invoke-direct {v0, p0}, Landroid/webkit/WebView;-><init>(Landroid/content/Context;)V
    iput-object v0, p0, Lbr/gil/porteiro/MainActivity;->web:Landroid/webkit/WebView;

    const/4 v2, -0x1
    invoke-virtual {v0, v2}, Landroid/webkit/WebView;->setBackgroundColor(I)V

    invoke-virtual {v0}, Landroid/webkit/WebView;->getSettings()Landroid/webkit/WebSettings;
    move-result-object v1
    const/4 v2, 0x1
    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setJavaScriptEnabled(Z)V
    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setDomStorageEnabled(Z)V
    const/4 v3, 0x0
    invoke-virtual {v1, v3}, Landroid/webkit/WebSettings;->setMediaPlaybackRequiresUserGesture(Z)V

    # tela cheia dos videos
    new-instance v3, Lbr/gil/porteiro/Cromo;
    invoke-direct {v3, p0}, Lbr/gil/porteiro/Cromo;-><init>(Lbr/gil/porteiro/MainActivity;)V
    iput-object v3, p0, Lbr/gil/porteiro/MainActivity;->cromo:Lbr/gil/porteiro/Cromo;
    invoke-virtual {v0, v3}, Landroid/webkit/WebView;->setWebChromeClient(Landroid/webkit/WebChromeClient;)V

    new-instance v1, Lbr/gil/porteiro/Ponte;
    invoke-direct {v1, p0}, Lbr/gil/porteiro/Ponte;-><init>(Lbr/gil/porteiro/MainActivity;)V
    iput-object v1, p0, Lbr/gil/porteiro/MainActivity;->ponte:Lbr/gil/porteiro/Ponte;
    const-string v2, "Android"
    invoke-virtual {v0, v1, v2}, Landroid/webkit/WebView;->addJavascriptInterface(Ljava/lang/Object;Ljava/lang/String;)V

    # versao do app baixada do GitHub (guardada no celular)
    const-string v3, "dados"
    const/4 v4, 0x0
    invoke-virtual {p0, v3, v4}, Lbr/gil/porteiro/MainActivity;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v3
    const-string v4, "codigo"
    const/4 v5, 0x0
    invoke-interface {v3, v4, v5}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v2
    if-eqz v2, :local
    const-string v3, "<!--PORTEIRO-APP-->"
    invoke-virtual {v2, v3}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z
    move-result v3
    if-eqz v3, :local
    goto :carregar

    # sem versao guardada: le a copia que vem dentro do APK
    :local
    :try_start_a
    invoke-virtual {p0}, Lbr/gil/porteiro/MainActivity;->getAssets()Landroid/content/res/AssetManager;
    move-result-object v2
    const-string v3, "index.html"
    invoke-virtual {v2, v3}, Landroid/content/res/AssetManager;->open(Ljava/lang/String;)Ljava/io/InputStream;
    move-result-object v2
    new-instance v3, Ljava/util/Scanner;
    const-string v4, "UTF-8"
    invoke-direct {v3, v2, v4}, Ljava/util/Scanner;-><init>(Ljava/io/InputStream;Ljava/lang/String;)V
    const-string v4, "\\A"
    invoke-virtual {v3, v4}, Ljava/util/Scanner;->useDelimiter(Ljava/lang/String;)Ljava/util/Scanner;
    move-result-object v3
    invoke-virtual {v3}, Ljava/util/Scanner;->next()Ljava/lang/String;
    move-result-object v2
    :try_end_a
    .catch Ljava/lang/Throwable; {:try_start_a .. :try_end_a} :falha_asset
    goto :carregar

    :falha_asset
    const-string v1, "file:///android_asset/index.html"
    invoke-virtual {v0, v1}, Landroid/webkit/WebView;->loadUrl(Ljava/lang/String;)V
    goto :mostrar

    # endereco https: o YouTube exige saber de onde vem o video (sem isso da "Erro 153")
    :carregar
    const-string v1, "https://gildenclecio-dev.github.io/porteiro-app/"
    const-string v3, "text/html"
    const-string v4, "utf-8"
    const/4 v5, 0x0
    invoke-virtual/range {v0 .. v5}, Landroid/webkit/WebView;->loadDataWithBaseURL(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)V

    :mostrar
    invoke-virtual {p0, v0}, Lbr/gil/porteiro/MainActivity;->setContentView(Landroid/view/View;)V

    # Android 13+: pede permissao para mostrar notificacoes (o alarme da vespera da prova)
    sget v1, Landroid/os/Build$VERSION;->SDK_INT:I
    const/16 v2, 0x21
    if-lt v1, v2, :semperm
    :try_start_p
    const-string v1, "android.permission.POST_NOTIFICATIONS"
    invoke-virtual {p0, v1}, Lbr/gil/porteiro/MainActivity;->checkSelfPermission(Ljava/lang/String;)I
    move-result v2
    if-eqz v2, :semperm
    const/4 v2, 0x1
    new-array v2, v2, [Ljava/lang/String;
    const/4 v3, 0x0
    aput-object v1, v2, v3
    const/4 v3, 0x7
    invoke-virtual {p0, v2, v3}, Lbr/gil/porteiro/MainActivity;->requestPermissions([Ljava/lang/String;I)V
    :try_end_p
    .catch Ljava/lang/Throwable; {:try_start_p .. :try_end_p} :semperm
    :semperm

    # procura versao nova em segundo plano (entra na proxima abertura)
    new-instance v1, Ljava/lang/Thread;
    new-instance v2, Lbr/gil/porteiro/Atualizador;
    invoke-direct {v2, p0}, Lbr/gil/porteiro/Atualizador;-><init>(Lbr/gil/porteiro/MainActivity;)V
    invoke-direct {v1, v2}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V
    invoke-virtual {v1}, Ljava/lang/Thread;->start()V
    return-void
.end method

.method public onBackPressed()V
    .locals 3
    iget-object v0, p0, Lbr/gil/porteiro/MainActivity;->cromo:Lbr/gil/porteiro/Cromo;
    if-eqz v0, :semvideo
    invoke-virtual {v0}, Lbr/gil/porteiro/Cromo;->ativo()Z
    move-result v1
    if-eqz v1, :semvideo
    invoke-virtual {v0}, Lbr/gil/porteiro/Cromo;->onHideCustomView()V
    return-void
    :semvideo
    iget-boolean v0, p0, Lbr/gil/porteiro/MainActivity;->noMenu:Z
    if-eqz v0, :sair
    iget-object v0, p0, Lbr/gil/porteiro/MainActivity;->web:Landroid/webkit/WebView;
    if-eqz v0, :sair
    const-string v1, "voltar()"
    const/4 v2, 0x0
    invoke-virtual {v0, v1, v2}, Landroid/webkit/WebView;->evaluateJavascript(Ljava/lang/String;Landroid/webkit/ValueCallback;)V
    return-void
    :sair
    invoke-super {p0}, Landroid/app/Activity;->onBackPressed()V
    return-void
.end method

.method protected onPause()V
    .locals 1
    invoke-super {p0}, Landroid/app/Activity;->onPause()V
    iget-object v0, p0, Lbr/gil/porteiro/MainActivity;->ponte:Lbr/gil/porteiro/Ponte;
    if-eqz v0, :fim
    invoke-virtual {v0}, Lbr/gil/porteiro/Ponte;->parar()V
    :fim
    return-void
.end method

.method protected onDestroy()V
    .locals 1
    iget-object v0, p0, Lbr/gil/porteiro/MainActivity;->ponte:Lbr/gil/porteiro/Ponte;
    if-eqz v0, :fim
    invoke-virtual {v0}, Lbr/gil/porteiro/Ponte;->desligar()V
    :fim
    invoke-super {p0}, Landroid/app/Activity;->onDestroy()V
    return-void
.end method
