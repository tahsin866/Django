from django.db import models

class Madrashas(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    mtype = models.IntegerField(null=True, blank=True)
    elhaqno = models.CharField(max_length=50, null=True, blank=True)
    stage = models.IntegerField(null=True, blank=True)
    stageserial = models.IntegerField(null=True, blank=True)
    markaz_serial = models.IntegerField(null=True, blank=True)
    mnname = models.CharField(max_length=100, null=True, blank=True)
    ara_mname = models.CharField(max_length=350, null=True, blank=True)
    mname = models.CharField(max_length=250, null=True, blank=True)
    vill = models.CharField(max_length=100, null=True, blank=True)
    post = models.CharField(max_length=100, null=True, blank=True)
    did = models.IntegerField(null=True, blank=True)
    disid = models.IntegerField(null=True, blank=True)
    tid = models.IntegerField(null=True, blank=True)
    mobile = models.CharField(max_length=50, null=True, blank=True)
    mobile2 = models.CharField(max_length=50, null=True, blank=True)
    mohtamim = models.CharField(max_length=50, null=True, blank=True)
    pcodedate = models.CharField(max_length=40, null=True, blank=True)
    centerd = models.IntegerField(null=True, blank=True)
    centerh = models.IntegerField(null=True, blank=True)
    centerk = models.IntegerField(null=True, blank=True)
    centerdserial = models.CharField(max_length=50, null=True, blank=True)
    centerhserial = models.CharField(max_length=50, null=True, blank=True)
    centerkserial = models.CharField(max_length=50, null=True, blank=True)
    enabledisable = models.IntegerField(null=True, blank=True)
    comment = models.CharField(max_length=200, null=True, blank=True)
    idate = models.DateTimeField(null=True, blank=True)
    whatsapp = models.CharField(max_length=50, null=True, blank=True)
    active_inactive_action = models.IntegerField(null=True, blank=True)
    year = models.IntegerField(null=True, blank=True)
    mmlabel = models.CharField(max_length=50, null=True, blank=True)
    editdate = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = 'madrashas'

class Users(models.Model):
    USER_TYPE_CHOICES = (
        ('admin', 'Admin'),
        ('madrasa', 'Madrasa'),
    )
    name = models.CharField(max_length=255, null=True, blank=True)
    email = models.CharField(max_length=255, null=True, blank=True)
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='madrasa')
    phone = models.CharField(max_length=255, unique=True, null=True, blank=True)
    nid = models.CharField(max_length=255, null=True, blank=True)
    brn = models.CharField(max_length=255, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    profile_image = models.CharField(max_length=255, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    email_verified_at = models.DateTimeField(null=True, blank=True)
    password = models.CharField(max_length=255)
    created_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(null=True, blank=True)
    admin_designation = models.CharField(max_length=255, null=True, blank=True)
    nid_no = models.CharField(max_length=255, null=True, blank=True)
    mobile_no = models.CharField(max_length=25, null=True, blank=True)
    madrasha_id = models.CharField(max_length=255, null=True, blank=True)
    remember_token = models.CharField(max_length=100, null=True, blank=True)
    custom_code = models.CharField(max_length=255, null=True, blank=True)
    thana = models.CharField(max_length=255, null=True, blank=True)
    post = models.CharField(max_length=255, null=True, blank=True)
    madrasha_name = models.CharField(max_length=255, null=True, blank=True)
    markaz_serial = models.IntegerField(null=True, blank=True)
    stage = models.IntegerField(null=True, blank=True)
    mtype = models.IntegerField(null=True, blank=True)

    class Meta:
        db_table = 'users'