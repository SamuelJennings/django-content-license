"""Tests for LicenseField in django-content-license."""

import pytest
from django.db import models

from licensing.fields import LicenseField
from licensing.models import License


class TestLicenseField:
    def test_defaults(self):
        field = LicenseField()

        assert field.remote_field.model == "licensing.License"
        assert field.remote_field.on_delete == models.PROTECT
        assert field.verbose_name
        assert field.help_text

    def test_custom_values(self):
        field = LicenseField(
            on_delete=models.CASCADE,
            verbose_name="Custom License",
            help_text="Custom help text",
        )

        assert field.remote_field.on_delete == models.CASCADE
        assert str(field.verbose_name) == "Custom License"
        assert str(field.help_text) == "Custom help text"

    def test_init_with_all_kwargs(self):
        field = LicenseField(
            on_delete=models.SET_NULL,
            null=True,
            blank=True,
            related_name="licensed_objects",
            db_index=True,
            verbose_name="Custom License Field",
            help_text="Custom help for license field",
        )

        assert field.remote_field.on_delete == models.SET_NULL
        assert field.null
        assert field.blank
        assert field.remote_field.related_name == "licensed_objects"
        assert field.db_index
        assert str(field.verbose_name) == "Custom License Field"
        assert str(field.help_text) == "Custom help for license field"

    def test_deconstruct(self):
        field = LicenseField(
            verbose_name="My License",
            help_text="Select a license",
            on_delete=models.CASCADE,
        )

        name, path, args, kwargs = field.deconstruct()

        assert path == "licensing.fields.LicenseField"
        assert "verbose_name" in kwargs
        assert "help_text" in kwargs
        assert "on_delete" in kwargs


class TestLicenseFieldOnDelete:
    @pytest.mark.parametrize(
        ("on_delete_kwarg", "expected"),
        [
            (None, models.PROTECT),
            (models.CASCADE, models.CASCADE),
        ],
    )
    def test_on_delete(self, on_delete_kwarg, expected):
        field = (
            LicenseField(on_delete=on_delete_kwarg)
            if on_delete_kwarg
            else LicenseField()
        )

        assert field.remote_field.on_delete == expected


class TestLicenseFieldModelResolution:
    def test_model_resolution(self):
        field = LicenseField()

        assert field.remote_field.model == "licensing.License"

    def test_to_override_with_positional_args(self):
        field = LicenseField(on_delete=models.CASCADE)

        assert field.remote_field.model == "licensing.License"
        assert field.remote_field.on_delete == models.CASCADE

    def test_to_parameter_always_overridden(self):
        field = LicenseField()

        assert field.remote_field.model == "licensing.License"


class TestLicenseFieldAttributes:
    def test_attributes_set_correctly(self):
        field = LicenseField(null=True, blank=True, db_index=True)

        assert field.null
        assert field.blank
        assert field.db_index
        assert field.remote_field.model == "licensing.License"


class TestLicenseFieldInheritance:
    def test_inherits_from_foreign_key(self):
        field = LicenseField()

        assert isinstance(field, models.ForeignKey)
        assert hasattr(field, "remote_field")
        assert hasattr(field, "related_model")

    def test_with_abstract_base_class(self):
        class BaseModel(models.Model):
            name = models.CharField(max_length=100)

            class Meta:
                abstract = True

        class LicensedModel(BaseModel):
            license = LicenseField()

            class Meta:
                app_label = "test"

        assert hasattr(LicensedModel, "get_license_display")


class TestLicenseFieldContributeToClass:
    def test_adds_display_method(self):
        class TestModel(models.Model):
            license = LicenseField()

            class Meta:
                app_label = "licensing"

        assert hasattr(TestModel, "get_license_display")
        assert callable(TestModel.get_license_display)

    def test_does_not_override_existing_method(self):
        class CustomDisplayModel(models.Model):
            license = LicenseField()

            def get_license_display(self):
                return "Custom display method"

            class Meta:
                app_label = "test"

        instance = CustomDisplayModel()
        assert instance.get_license_display() == "Custom display method"

    def test_different_field_name(self):
        class ContentLicensedModel(models.Model):
            content_license = LicenseField()

            class Meta:
                app_label = "test"

        assert hasattr(ContentLicensedModel, "get_content_license_display")
        assert callable(ContentLicensedModel.get_content_license_display)


class TestLicenseFieldInRealModel:
    def test_field_in_real_model(self, apache_license):
        from example.models import TestModel

        test_obj = TestModel.objects.create(content_license=apache_license)

        assert test_obj.content_license == apache_license
        assert test_obj.content_license.name == "Apache License 2.0"

        assert hasattr(test_obj, "get_content_license_display")
        assert callable(test_obj.get_content_license_display)

    def test_on_delete_protect(self, apache_license):
        from example.models import TestModel

        TestModel.objects.create(content_license=apache_license)

        with pytest.raises(Exception):  # ProtectedError
            apache_license.delete()

    def test_cascade_behavior(self, apache_license):
        from example.models import TestModel

        test_obj = TestModel.objects.create(content_license=apache_license)
        test_obj_id = test_obj.id

        test_obj.delete()

        assert License.objects.filter(pk=apache_license.pk).exists()
        assert not TestModel.objects.filter(pk=test_obj_id).exists()

    def test_multiple_models_same_license(self, apache_license):
        from example.models import TestModel

        obj1 = TestModel.objects.create(content_license=apache_license)
        obj2 = TestModel.objects.create(content_license=apache_license)

        assert obj1.content_license == obj2.content_license
        assert obj1.content_license.pk == obj2.content_license.pk

        related_objects = TestModel.objects.filter(content_license=apache_license)
        assert related_objects.count() == 2
