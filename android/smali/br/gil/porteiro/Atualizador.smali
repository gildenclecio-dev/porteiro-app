.class public Lbr/gil/porteiro/Atualizador;
.super Ljava/lang/Object;
.source "Atualizador.java"

# interfaces
.implements Ljava/lang/Runnable;

# Baixa a versao mais nova do app (app.html do GitHub) e guarda no celular.
# Ela passa a valer na proxima vez que o app for aberto.

.field private act:Lbr/gil/porteiro/MainActivity;

.method public constructor <init>(Lbr/gil/porteiro/MainActivity;)V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, Lbr/gil/porteiro/Atualizador;->act:Lbr/gil/porteiro/MainActivity;
    return-void
.end method

.method public run()V
    .locals 6

    :try_start_0
    new-instance v0, Ljava/lang/StringBuilder;
    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V
    const-string v1, "https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/app.html?t="
    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    invoke-static {}, Ljava/lang/System;->currentTimeMillis()J
    move-result-wide v1
    invoke-virtual {v0, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;
    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v0

    new-instance v1, Ljava/net/URL;
    invoke-direct {v1, v0}, Ljava/net/URL;-><init>(Ljava/lang/String;)V
    invoke-virtual {v1}, Ljava/net/URL;->openConnection()Ljava/net/URLConnection;
    move-result-object v1
    check-cast v1, Ljava/net/HttpURLConnection;
    const/16 v2, 0x2710
    invoke-virtual {v1, v2}, Ljava/net/HttpURLConnection;->setConnectTimeout(I)V
    const/16 v2, 0x3a98
    invoke-virtual {v1, v2}, Ljava/net/HttpURLConnection;->setReadTimeout(I)V
    const/4 v2, 0x0
    invoke-virtual {v1, v2}, Ljava/net/HttpURLConnection;->setUseCaches(Z)V
    invoke-virtual {v1}, Ljava/net/HttpURLConnection;->getResponseCode()I
    move-result v2
    const/16 v3, 0xc8
    if-ne v2, v3, :fim

    invoke-virtual {v1}, Ljava/net/HttpURLConnection;->getInputStream()Ljava/io/InputStream;
    move-result-object v2
    new-instance v3, Ljava/util/Scanner;
    const-string v4, "UTF-8"
    invoke-direct {v3, v2, v4}, Ljava/util/Scanner;-><init>(Ljava/io/InputStream;Ljava/lang/String;)V
    const-string v4, "\\A"
    invoke-virtual {v3, v4}, Ljava/util/Scanner;->useDelimiter(Ljava/lang/String;)Ljava/util/Scanner;
    move-result-object v3
    invoke-virtual {v3}, Ljava/util/Scanner;->hasNext()Z
    move-result v4
    if-eqz v4, :fim
    invoke-virtual {v3}, Ljava/util/Scanner;->next()Ljava/lang/String;
    move-result-object v3

    # so guarda se veio o app completo
    const-string v4, "<!--PORTEIRO-APP-->"
    invoke-virtual {v3, v4}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z
    move-result v4
    if-eqz v4, :fim
    const-string v4, "<!--FIM-APP-->"
    invoke-virtual {v3, v4}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z
    move-result v4
    if-eqz v4, :fim

    iget-object v4, p0, Lbr/gil/porteiro/Atualizador;->act:Lbr/gil/porteiro/MainActivity;
    const-string v5, "dados"
    const/4 v2, 0x0
    invoke-virtual {v4, v5, v2}, Lbr/gil/porteiro/MainActivity;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v4
    invoke-interface {v4}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v4
    const-string v5, "codigo"
    invoke-interface {v4, v5, v3}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v4
    invoke-interface {v4}, Landroid/content/SharedPreferences$Editor;->apply()V
    :try_end_0
    .catch Ljava/lang/Throwable; {:try_start_0 .. :try_end_0} :erro

    :fim
    return-void

    :erro
    move-exception v0
    return-void
.end method
