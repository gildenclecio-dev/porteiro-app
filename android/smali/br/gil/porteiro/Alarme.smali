.class public Lbr/gil/porteiro/Alarme;
.super Landroid/content/BroadcastReceiver;
.source "Alarme.java"

# Alarme da vespera da prova: o JS agenda com Android.alarme(id, quando, titulo, texto).
# Na hora, mostra uma notificacao que toca res/raw/alarme.mp3 ("pi pi pi" + voz), repetindo ate a pessoa abrir.
# Guarda o alarme "prova" para reagendar depois que o celular reinicia.

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Landroid/content/BroadcastReceiver;-><init>()V
    return-void
.end method

# agendar(Context, id, quando em ms, titulo, texto)
.method public static agendar(Landroid/content/Context;Ljava/lang/String;JLjava/lang/String;Ljava/lang/String;)V
    .locals 4
    :try_start
    const-string v0, "alarmes"
    const/4 v1, 0x0
    invoke-virtual {p0, v0, v1}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v0
    invoke-interface {v0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v0
    const-string v1, "_q"
    invoke-virtual {p1, v1}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v1
    invoke-interface {v0, v1, p2, p3}, Landroid/content/SharedPreferences$Editor;->putLong(Ljava/lang/String;J)Landroid/content/SharedPreferences$Editor;
    const-string v1, "_t"
    invoke-virtual {p1, v1}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v1
    invoke-interface {v0, v1, p4}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    const-string v1, "_x"
    invoke-virtual {p1, v1}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v1
    invoke-interface {v0, v1, p5}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->apply()V
    invoke-static/range {p0 .. p5}, Lbr/gil/porteiro/Alarme;->marcar(Landroid/content/Context;Ljava/lang/String;JLjava/lang/String;Ljava/lang/String;)V
    :try_end
    .catch Ljava/lang/Throwable; {:try_start .. :try_end} :erro
    :erro
    return-void
.end method

# marcar(Context, id, quando, titulo, texto): AlarmManager exato (setAlarmClock); sem permissao de exato, o mais perto possivel
.method static marcar(Landroid/content/Context;Ljava/lang/String;JLjava/lang/String;Ljava/lang/String;)V
    .locals 6
    const-string v0, "alarm"
    invoke-virtual {p0, v0}, Landroid/content/Context;->getSystemService(Ljava/lang/String;)Ljava/lang/Object;
    move-result-object v0
    check-cast v0, Landroid/app/AlarmManager;
    new-instance v1, Landroid/content/Intent;
    const-class v2, Lbr/gil/porteiro/Alarme;
    invoke-direct {v1, p0, v2}, Landroid/content/Intent;-><init>(Landroid/content/Context;Ljava/lang/Class;)V
    const-string v2, "br.gil.porteiro.ALARME"
    invoke-virtual {v1, v2}, Landroid/content/Intent;->setAction(Ljava/lang/String;)Landroid/content/Intent;
    const-string v2, "id"
    invoke-virtual {v1, v2, p1}, Landroid/content/Intent;->putExtra(Ljava/lang/String;Ljava/lang/String;)Landroid/content/Intent;
    const-string v2, "titulo"
    invoke-virtual {v1, v2, p4}, Landroid/content/Intent;->putExtra(Ljava/lang/String;Ljava/lang/String;)Landroid/content/Intent;
    const-string v2, "texto"
    invoke-virtual {v1, v2, p5}, Landroid/content/Intent;->putExtra(Ljava/lang/String;Ljava/lang/String;)Landroid/content/Intent;
    invoke-virtual {p1}, Ljava/lang/String;->hashCode()I
    move-result v2
    # FLAG_UPDATE_CURRENT | FLAG_IMMUTABLE
    const/high16 v3, 0xc000000
    invoke-static {p0, v2, v1, v3}, Landroid/app/PendingIntent;->getBroadcast(Landroid/content/Context;ILandroid/content/Intent;I)Landroid/app/PendingIntent;
    move-result-object v1
    sget v2, Landroid/os/Build$VERSION;->SDK_INT:I
    const/16 v3, 0x1f
    if-lt v2, v3, :exato
    invoke-virtual {v0}, Landroid/app/AlarmManager;->canScheduleExactAlarms()Z
    move-result v2
    if-nez v2, :exato
    const/4 v2, 0x0
    invoke-virtual {v0, v2, p2, p3, v1}, Landroid/app/AlarmManager;->setAndAllowWhileIdle(IJLandroid/app/PendingIntent;)V
    return-void
    :exato
    new-instance v2, Landroid/app/AlarmManager$AlarmClockInfo;
    const/4 v3, 0x0
    invoke-direct {v2, p2, p3, v3}, Landroid/app/AlarmManager$AlarmClockInfo;-><init>(JLandroid/app/PendingIntent;)V
    invoke-virtual {v0, v2, v1}, Landroid/app/AlarmManager;->setAlarmClock(Landroid/app/AlarmManager$AlarmClockInfo;Landroid/app/PendingIntent;)V
    return-void
.end method

.method public onReceive(Landroid/content/Context;Landroid/content/Intent;)V
    .locals 4
    :try_start
    invoke-virtual {p2}, Landroid/content/Intent;->getAction()Ljava/lang/String;
    move-result-object v0
    const-string v1, "android.intent.action.BOOT_COMPLETED"
    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v1
    if-eqz v1, :ver
    invoke-static {p1}, Lbr/gil/porteiro/Alarme;->reagendar(Landroid/content/Context;)V
    goto :fim
    :ver
    const-string v1, "br.gil.porteiro.ALARME"
    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v1
    if-eqz v1, :fim
    const-string v0, "id"
    invoke-virtual {p2, v0}, Landroid/content/Intent;->getStringExtra(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v1
    const-string v0, "titulo"
    invoke-virtual {p2, v0}, Landroid/content/Intent;->getStringExtra(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v2
    const-string v0, "texto"
    invoke-virtual {p2, v0}, Landroid/content/Intent;->getStringExtra(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v3
    invoke-static {p1, v1, v2, v3}, Lbr/gil/porteiro/Alarme;->tocar(Landroid/content/Context;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)V
    :try_end
    .catch Ljava/lang/Throwable; {:try_start .. :try_end} :fim
    :fim
    return-void
.end method

# depois de reiniciar o celular: agenda de novo o alarme "prova", se ainda nao passou
.method static reagendar(Landroid/content/Context;)V
    .locals 8
    const-string v0, "alarmes"
    const/4 v1, 0x0
    invoke-virtual {p0, v0, v1}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v0
    const-string v1, "prova_q"
    const-wide/16 v4, 0x0
    invoke-interface {v0, v1, v4, v5}, Landroid/content/SharedPreferences;->getLong(Ljava/lang/String;J)J
    move-result-wide v4
    invoke-static {}, Ljava/lang/System;->currentTimeMillis()J
    move-result-wide v6
    cmp-long v1, v4, v6
    if-gtz v1, :futuro
    return-void
    :futuro
    const-string v1, "prova_t"
    const-string v2, ""
    invoke-interface {v0, v1, v2}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v6
    const-string v1, "prova_x"
    invoke-interface {v0, v1, v2}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v7
    move-object v2, p0
    const-string v3, "prova"
    invoke-static/range {v2 .. v7}, Lbr/gil/porteiro/Alarme;->marcar(Landroid/content/Context;Ljava/lang/String;JLjava/lang/String;Ljava/lang/String;)V
    return-void
.end method

# a notificacao que apita e fala (som do canal = res/raw/alarme.mp3, repetindo ate abrir; some em 10 min)
.method static tocar(Landroid/content/Context;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)V
    .locals 10
    const-string v0, "notification"
    invoke-virtual {p0, v0}, Landroid/content/Context;->getSystemService(Ljava/lang/String;)Ljava/lang/Object;
    move-result-object v0
    check-cast v0, Landroid/app/NotificationManager;
    const-string v1, "android.resource://br.gil.porteiro/raw/alarme"
    invoke-static {v1}, Landroid/net/Uri;->parse(Ljava/lang/String;)Landroid/net/Uri;
    move-result-object v1
    new-instance v2, Landroid/media/AudioAttributes$Builder;
    invoke-direct {v2}, Landroid/media/AudioAttributes$Builder;-><init>()V
    # USAGE_ALARM = 4, CONTENT_TYPE_SONIFICATION = 4
    const/4 v3, 0x4
    invoke-virtual {v2, v3}, Landroid/media/AudioAttributes$Builder;->setUsage(I)Landroid/media/AudioAttributes$Builder;
    move-result-object v2
    invoke-virtual {v2, v3}, Landroid/media/AudioAttributes$Builder;->setContentType(I)Landroid/media/AudioAttributes$Builder;
    move-result-object v2
    invoke-virtual {v2}, Landroid/media/AudioAttributes$Builder;->build()Landroid/media/AudioAttributes;
    move-result-object v2
    const/4 v3, 0x6
    new-array v3, v3, [J
    fill-array-data v3, :vibra
    sget v4, Landroid/os/Build$VERSION;->SDK_INT:I
    const/16 v5, 0x1a
    if-lt v4, v5, :antigo
    new-instance v4, Landroid/app/NotificationChannel;
    const-string v5, "alarme_prova"
    const-string v6, "Alarme da prova"
    const/4 v7, 0x4
    invoke-direct {v4, v5, v6, v7}, Landroid/app/NotificationChannel;-><init>(Ljava/lang/String;Ljava/lang/CharSequence;I)V
    invoke-virtual {v4, v1, v2}, Landroid/app/NotificationChannel;->setSound(Landroid/net/Uri;Landroid/media/AudioAttributes;)V
    const/4 v6, 0x1
    invoke-virtual {v4, v6}, Landroid/app/NotificationChannel;->enableVibration(Z)V
    invoke-virtual {v4, v3}, Landroid/app/NotificationChannel;->setVibrationPattern([J)V
    invoke-virtual {v0, v4}, Landroid/app/NotificationManager;->createNotificationChannel(Landroid/app/NotificationChannel;)V
    new-instance v4, Landroid/app/Notification$Builder;
    invoke-direct {v4, p0, v5}, Landroid/app/Notification$Builder;-><init>(Landroid/content/Context;Ljava/lang/String;)V
    const-wide/32 v6, 0x927c0
    invoke-virtual {v4, v6, v7}, Landroid/app/Notification$Builder;->setTimeoutAfter(J)Landroid/app/Notification$Builder;
    goto :montar
    :antigo
    new-instance v4, Landroid/app/Notification$Builder;
    invoke-direct {v4, p0}, Landroid/app/Notification$Builder;-><init>(Landroid/content/Context;)V
    invoke-virtual {v4, v1, v2}, Landroid/app/Notification$Builder;->setSound(Landroid/net/Uri;Landroid/media/AudioAttributes;)Landroid/app/Notification$Builder;
    invoke-virtual {v4, v3}, Landroid/app/Notification$Builder;->setVibrate([J)Landroid/app/Notification$Builder;
    const/4 v5, 0x2
    invoke-virtual {v4, v5}, Landroid/app/Notification$Builder;->setPriority(I)Landroid/app/Notification$Builder;
    :montar
    invoke-virtual {p0}, Landroid/content/Context;->getResources()Landroid/content/res/Resources;
    move-result-object v5
    const-string v6, "notif"
    const-string v7, "drawable"
    invoke-virtual {p0}, Landroid/content/Context;->getPackageName()Ljava/lang/String;
    move-result-object v8
    invoke-virtual {v5, v6, v7, v8}, Landroid/content/res/Resources;->getIdentifier(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)I
    move-result v5
    if-nez v5, :temicone
    invoke-virtual {p0}, Landroid/content/Context;->getApplicationInfo()Landroid/content/pm/ApplicationInfo;
    move-result-object v6
    iget v5, v6, Landroid/content/pm/ApplicationInfo;->icon:I
    :temicone
    invoke-virtual {v4, v5}, Landroid/app/Notification$Builder;->setSmallIcon(I)Landroid/app/Notification$Builder;
    invoke-virtual {v4, p2}, Landroid/app/Notification$Builder;->setContentTitle(Ljava/lang/CharSequence;)Landroid/app/Notification$Builder;
    invoke-virtual {v4, p3}, Landroid/app/Notification$Builder;->setContentText(Ljava/lang/CharSequence;)Landroid/app/Notification$Builder;
    new-instance v5, Landroid/app/Notification$BigTextStyle;
    invoke-direct {v5}, Landroid/app/Notification$BigTextStyle;-><init>()V
    invoke-virtual {v5, p3}, Landroid/app/Notification$BigTextStyle;->bigText(Ljava/lang/CharSequence;)Landroid/app/Notification$BigTextStyle;
    invoke-virtual {v4, v5}, Landroid/app/Notification$Builder;->setStyle(Landroid/app/Notification$Style;)Landroid/app/Notification$Builder;
    const/4 v5, 0x1
    invoke-virtual {v4, v5}, Landroid/app/Notification$Builder;->setAutoCancel(Z)Landroid/app/Notification$Builder;
    const-string v5, "alarm"
    invoke-virtual {v4, v5}, Landroid/app/Notification$Builder;->setCategory(Ljava/lang/String;)Landroid/app/Notification$Builder;
    new-instance v5, Landroid/content/Intent;
    const-class v6, Lbr/gil/porteiro/MainActivity;
    invoke-direct {v5, p0, v6}, Landroid/content/Intent;-><init>(Landroid/content/Context;Ljava/lang/Class;)V
    const/high16 v6, 0x10000000
    invoke-virtual {v5, v6}, Landroid/content/Intent;->addFlags(I)Landroid/content/Intent;
    const/4 v6, 0x1
    const/high16 v7, 0xc000000
    invoke-static {p0, v6, v5, v7}, Landroid/app/PendingIntent;->getActivity(Landroid/content/Context;ILandroid/content/Intent;I)Landroid/app/PendingIntent;
    move-result-object v5
    invoke-virtual {v4, v5}, Landroid/app/Notification$Builder;->setContentIntent(Landroid/app/PendingIntent;)Landroid/app/Notification$Builder;
    invoke-virtual {v4}, Landroid/app/Notification$Builder;->build()Landroid/app/Notification;
    move-result-object v5
    # FLAG_INSISTENT: o som repete ate a pessoa abrir a notificacao
    iget v6, v5, Landroid/app/Notification;->flags:I
    or-int/lit8 v6, v6, 0x4
    iput v6, v5, Landroid/app/Notification;->flags:I
    invoke-virtual {p1}, Ljava/lang/String;->hashCode()I
    move-result v6
    invoke-virtual {v0, v6, v5}, Landroid/app/NotificationManager;->notify(ILandroid/app/Notification;)V
    return-void

    :vibra
    .array-data 8
        0x0L
        0x258L
        0x12cL
        0x258L
        0x12cL
        0x258L
    .end array-data
.end method
