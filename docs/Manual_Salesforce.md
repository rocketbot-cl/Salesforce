



# Salesforce
  
Module for interacting with the Salesforce ecosystem..  

*Read this in other languages: [English](Manual_Salesforce.md), [Português](Manual_Salesforce.pr.md), [Español](Manual_Salesforce.es.md)*
  
![banner](imgs/Banner_Salesforce.png)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  

## How to use this module
  
Before using this module, you will need from SalesForce:

 * Username.
 * Password.
 * Consumer Key (obtains from App Manager | Setup -> App Manager -> "View" to your API app).
 * Consumer Secret (obtains from App Manager | Setup -> App Manager -> "View" to your API app).
 * Security Token (obtains from My Personal Information | Profile -> Settings -> Reset My Security Token).


## Description of the commands

### Connects to Salesforce
  
Enable the conection to Salesforce
|Parameters|Description|example|
| --- | --- | --- |
|Username||username|
|Password||********|
|client_id||3MVG9ayzKZt5EleHsI9aFM|
|client_secret||E6F1E861EED2E92DB0DA70131307C738D91|
|token||4Tl3VbIRSYMNTs4|
|domain||rocketbot.my|
|Optional timeout (seconds)|Maximum time to establish a connection with Salesforce, in seconds. Default 30 seconds.|30|
|Assign result to variable||Variable|

### Get resources list
  
Obtains the list of resources from Salesforce
|Parameters|Description|example|
| --- | --- | --- |
|Assign result to variable||Variable|

### Get objects list
  
Obtains the list of objects from Salesforce
|Parameters|Description|example|
| --- | --- | --- |
|Resource to use||sobjects|
|Assign result to variable||Variable|

### Get metadata
  
Obtains the object's metadata from Salesforce
|Parameters|Description|example|
| --- | --- | --- |
|Resource to use||sobjects|
|Object to use||Account|
|Assign result to variable||Variable|

### Create a record
  
Allows you to create a record in SalesForce
|Parameters|Description|example|
| --- | --- | --- |
|Resource to use||sobjects|
|Object to use||Account|
|Data to assign to the record||data|
|Assign result to variable||Variable|

### Update a record
  
Allows you to update a record in SalesForce
|Parameters|Description|example|
| --- | --- | --- |
|Resource to use||sobjects|
|Object to use||Account|
|Record to modify||001D000000INjVe|
|Data to assign to the record||data|
|Assign result to variable||Variable|

### Delete a record
  
Allows you to delete a record in SalesForce
|Parameters|Description|example|
| --- | --- | --- |
|Resource to use||sobjects|
|Object to use||Account|
|Record to delete||001D000000INjVe|
|Assign result to variable||Variable|

### Query of fields
  
Allows you to get fields from a record in SalesForce
|Parameters|Description|example|
| --- | --- | --- |
|Resource to use||sobjects|
|Object to use||Account|
|Record to consult||001D000000INjVe|
|Fields||Account,Name,Date|
|Assign result to variable||Variable|
