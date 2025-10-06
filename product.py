import boto3
import json

sc_client = boto3.client("servicecatalog")


#or when we have a json file we can use the below commented code
with open ("jsonfile.json") as f:
      provisoningjson = json.load(f)

response = sc_client.provision_product(
    ProductId="prod-",
    ProvisioningArtifactId="pa-",  
    ProvisionedProductName="newec2-3",
    ProvisioningParameters=provisoningjson
    #[
    # {"Key": "InstanceType", "Value": "t2.micro"},
    # {"Key": "KeyName", "Value": "mykeypair"},
    # {"Key": "VPCCIDR", "Value": "10.0.0.0/16"}
    #]
)

print("Provisioning Started...")
