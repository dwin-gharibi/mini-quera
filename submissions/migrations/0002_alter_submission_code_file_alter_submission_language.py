from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("submissions", "0001_initial"),
    ]

    operations = [
        migrations.AlterField(
            model_name="submission",
            name="code_file",
            field=models.FileField(upload_to="submission_files/"),
        ),
        migrations.AlterField(
            model_name="submission",
            name="language",
            field=models.CharField(
                choices=[("python", "Python"), ("cpp", "C++"), ("java", "Java")],
                max_length=10,
            ),
        ),
    ]
