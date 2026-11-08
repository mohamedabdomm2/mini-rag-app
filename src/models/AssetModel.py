from .BaseDataModel import BaseDataModel
from .db_schemes import Asset
from .enums.DataBaseEnums import DataBaseEnum
from bson import ObjectId

class AssetModel(BaseDataModel):
    def __init__(self, dbclient):
            # give the dbclient to his dad
            super().__init__(dbclient)
            self.collection = self.dbclient[DataBaseEnum.COLLECTION_ASSET_NAME.value]

    @classmethod
    async def create_instance(cls, dbclient):
        instance = cls(dbclient)
        await instance.init_collection()
        return instance

    async def init_collection(self):
        all_collections = await self.dbclient.list_collection_names()
        # create the collection if it doesn't exist
        if DataBaseEnum.COLLECTION_ASSET_NAME.value not in all_collections:
            self.collection = self.dbclient[DataBaseEnum.COLLECTION_ASSET_NAME.value]
            indexes = Asset.get_indexes()
            for index in indexes:
                await self.collection.create_index(
                    index["key"], 
                    name=index["name"], 
                    unique=index["unique"]
                        )
    async def create_asset(self, asset: Asset):
        result = await self.collection.insert_one(
            asset.model_dump(by_alias=True, exclude_unset=True)
        )
        asset.id = result.inserted_id

        return asset

    
    async def get_all_project_assets(self, project_id: str, asset_type: str):

        records = await self.collection.find(
            {"asset_project_id":ObjectId(project_id) if isinstance(project_id, str) else project_id,
             "asset_type": asset_type
            }).to_list(length=None)

        return [Asset(**item)
                 for item in records]

    
    async def get_asset_record(self, asset_project_id: str, asset_name: str):
        record = await self.collection.find_one(
            {"asset_project_id":ObjectId(asset_project_id) if isinstance(asset_project_id, str) else asset_project_id,
             "asset_name": asset_name
            })

        if record:
            return Asset(**record)
        else:
            return None