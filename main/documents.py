from django_elasticsearch_dsl import Document, fields
from django_elasticsearch_dsl.registries import registry
from main.models import Product


@registry.register_document
class ProductDocument(Document):
    brand = fields.ObjectField(
        properties={
            'name': fields.Keyword(),
            'website': fields.TextField(),
            'started_in': fields.DateField()
        }
    )
    
    def prepare_brand(self, instance):
        return {
            'name': instance.brand.name,
            'website': instance.brand.website,
            'started_in': instance.brand.started_in
        }
    
    class Index:
        name = 'products'
        settings = {
            "number_of_shards": 1,
            "number_of_replicas": 0
        }
    
    class Django:
        model = Product
        fields = [
            "name",
            "description",
            "price",
            "category",
            "created_at",
            "updated_at"
        ]