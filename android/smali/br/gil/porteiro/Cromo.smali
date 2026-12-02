.class public Lbr/gil/porteiro/Cromo;
.super Landroid/webkit/WebChromeClient;
.source "Cromo.java"

# Tela cheia dos vídeos (YouTube e o botão "Tela cheia" do app): mostra o vídeo por cima de tudo,
# deita a tela e esconde as barras do Android. O botão voltar sai da tela cheia.

.field private act:Lbr/gil/porteiro/MainActivity;
.field private vista:Landroid/view/View;
.field private retorno:Landroid/webkit/WebChromeClient$CustomViewCallback;

.method public constructor <init>(Lbr/gil/porteiro/MainActivity;)V
    .locals 0
    invoke-direct {p0}, Landroid/webkit/WebChromeClient;-><init>()V
    iput-object p1, p0, Lbr/gil/porteiro/Cromo;->act:Lbr/gil/porteiro/MainActivity;
    return-void
.end method

.method public ativo()Z
    .locals 1
    iget-object v0, p0, Lbr/gil/porteiro/Cromo;->vista:Landroid/view/View;
    if-eqz v0, :nao
    const/4 v0, 0x1
    return v0
    :nao
    const/4 v0, 0x0
    return v0
.end method

.method public onShowCustomView(Landroid/view/View;Landroid/webkit/WebChromeClient$CustomViewCallback;)V
    .locals 4
    iget-object v0, p0, Lbr/gil/porteiro/Cromo;->vista:Landroid/view/View;
    if-eqz v0, :livre
    invoke-interface {p2}, Landroid/webkit/WebChromeClient$CustomViewCallback;->onCustomViewHidden()V
    return-void
    :livre
    iput-object p1, p0, Lbr/gil/porteiro/Cromo;->vista:Landroid/view/View;
    iput-object p2, p0, Lbr/gil/porteiro/Cromo;->retorno:Landroid/webkit/WebChromeClient$CustomViewCallback;
    const/high16 v0, -0x1000000
    invoke-virtual {p1, v0}, Landroid/view/View;->setBackgroundColor(I)V
    iget-object v0, p0, Lbr/gil/porteiro/Cromo;->act:Lbr/gil/porteiro/MainActivity;
    invoke-virtual {v0}, Landroid/app/Activity;->getWindow()Landroid/view/Window;
    move-result-object v1
    invoke-virtual {v1}, Landroid/view/Window;->getDecorView()Landroid/view/View;
    move-result-object v1
    check-cast v1, Landroid/view/ViewGroup;
    new-instance v2, Landroid/widget/FrameLayout$LayoutParams;
    const/4 v3, -0x1
    invoke-direct {v2, v3, v3}, Landroid/widget/FrameLayout$LayoutParams;-><init>(II)V
    invoke-virtual {v1, p1, v2}, Landroid/view/ViewGroup;->addView(Landroid/view/View;Landroid/view/ViewGroup$LayoutParams;)V
    const/16 v2, 0x1706
    invoke-virtual {v1, v2}, Landroid/view/View;->setSystemUiVisibility(I)V
    const/4 v2, 0x6
    invoke-virtual {v0, v2}, Landroid/app/Activity;->setRequestedOrientation(I)V
    return-void
.end method

.method public onHideCustomView()V
    .locals 3
    iget-object v0, p0, Lbr/gil/porteiro/Cromo;->vista:Landroid/view/View;
    if-eqz v0, :fim
    iget-object v1, p0, Lbr/gil/porteiro/Cromo;->act:Lbr/gil/porteiro/MainActivity;
    invoke-virtual {v1}, Landroid/app/Activity;->getWindow()Landroid/view/Window;
    move-result-object v2
    invoke-virtual {v2}, Landroid/view/Window;->getDecorView()Landroid/view/View;
    move-result-object v2
    check-cast v2, Landroid/view/ViewGroup;
    invoke-virtual {v2, v0}, Landroid/view/ViewGroup;->removeView(Landroid/view/View;)V
    const/4 v0, 0x0
    invoke-virtual {v2, v0}, Landroid/view/View;->setSystemUiVisibility(I)V
    const/4 v0, -0x1
    invoke-virtual {v1, v0}, Landroid/app/Activity;->setRequestedOrientation(I)V
    const/4 v0, 0x0
    iput-object v0, p0, Lbr/gil/porteiro/Cromo;->vista:Landroid/view/View;
    iget-object v0, p0, Lbr/gil/porteiro/Cromo;->retorno:Landroid/webkit/WebChromeClient$CustomViewCallback;
    const/4 v2, 0x0
    iput-object v2, p0, Lbr/gil/porteiro/Cromo;->retorno:Landroid/webkit/WebChromeClient$CustomViewCallback;
    if-eqz v0, :fim
    invoke-interface {v0}, Landroid/webkit/WebChromeClient$CustomViewCallback;->onCustomViewHidden()V
    :fim
    return-void
.end method
