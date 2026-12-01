from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("restaurants", "0002_seed"),
    ]

    operations = [
        migrations.AlterField(
            model_name="restaurant",
            name="pick",
            field=models.BooleanField(default=False, verbose_name="Our pick"),
        ),
        migrations.AlterField(
            model_name="restaurant",
            name="note",
            field=models.TextField(blank=True, help_text="Shown to guests in the details view.", verbose_name="Our note"),
        ),
    ]