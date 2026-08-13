import dlt
from config import ENDPOINTS,get_all_data

# TODO: dlt

def make_resource(name,url):

    @dlt.resource(name=name,write_disposition='merge')
    def _resource():
        all_data = get_all_data(name=name,url=url)
        yield all_data

    return _resource

@dlt.source(name='amocrm')
def amocrm_source():
    return [make_resource(name,url) for name,url in ENDPOINTS.items()]

pipline = dlt.pipeline(
    pipeline_name="amocrm_elt",
    destination="postgres",
    dataset_name="amocrm_dataset_elt"
)

log_info = pipline.run(amocrm_source()) 