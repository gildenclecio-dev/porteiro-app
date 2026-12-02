.class public Lbr/gil/porteiro/MainActivity;
.super Landroid/app/Activity;
.source "MainActivity.java"

.field public web:Landroid/webkit/WebView;
.field public ponte:Lbr/gil/porteiro/Ponte;
.field public volatile noMenu:Z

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
    const-string v1, "file:///android_asset/"
    const-string v3, "text/html"
    const-string v4, "utf-8"
    const/4 v5, 0x0
    invoke-virtual/range {v0 .. v5}, Landroid/webkit/WebView;->loadDataWithBaseURL(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)V
    goto :mostrar

    :local
    const-string v1, "file:///android_asset/index.html"
    invoke-virtual {v0, v1}, Landroid/webkit/WebView;->loadUrl(Ljava/lang/String;)V

    :mostrar
    invoke-virtual {p0, v0}, Lbr/gil/porteiro/MainActivity;->setContentView(Landroid/view/View;)V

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
