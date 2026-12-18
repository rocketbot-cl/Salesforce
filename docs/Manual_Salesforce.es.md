



# Salesforce
  
Módulo para interactuar con el ecosistema de Salesforce.  

*Read this in other languages: [English](Manual_Salesforce.md), [Português](Manual_Salesforce.pr.md), [Español](Manual_Salesforce.es.md)*
  
![banner](imgs/Banner_Salesforce.png)
## Como instalar este módulo
  
Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:
1. Manual: __Descargar__ el archivo .zip y descomprimirlo en la carpeta modules. El nombre de la carpeta debe ser el mismo al del módulo y dentro debe tener los siguientes archivos y carpetas: \__init__.py, package.json, docs, example y libs. Si tiene abierta la aplicación, refresca el navegador para poder utilizar el nuevo modulo.
2. Automática: Al ingresar a Rocketbot Studio sobre el margen derecho encontrara la sección de **Addons**, seleccionar **Install Mods**, buscar el modulo deseado y presionar install.  



## Como usar este modulo
  
Antes de usar este módulo, necesitará de SalesForce:

 * Username.
 * Password.
 * Consumer Key (se obtiene de App Manager | Setup -> App Manager -> "Ver" su aplicación API).
 * Consumer Secret (se obtiene de App Manager | Setup -> App Manager -> "Ver" su aplicación API).
 * Security Token (se obtiene de My Personal Information | Profile -> Settings -> Resetear My Security Token).


## Descripción de los comandos

### Conectar a Salesforce
  
Conectar tu cuenta de Salesforce
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Username||usuario|
|Password||********|
|client_id||3MVG9ayzKZt5EleHsI9aFM|
|client_secret||E6F1E861EED2E92DB0DA70131307C738D91|
|token||4Tl3VbIRSYMNTs4|
|domain||rocketbot.my|
|Timeout opcional (segundos)|Tiempo máximo para establecer la conexión con Salesforce, en segundos. Por defecto 30 segundos.|30|
|Asignar resultado a variable||Variable|

### Obtener lista de recursos
  
Obtiene la lista de recursos de Salesfroce
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Asignar resultado a variable||Variable|

### Obtener lista de objetos
  
Obtiene la lista de objetos de Salesfroce
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Recurso a utilizar||sobjects|
|Asignar resultado a variable||Variable|

### Obtener metadata
  
Obtiene metadata de objetos de Salesfroce
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Recurso a utilizar||sobjects|
|Objeto a utilizar||Account|
|Asignar resultado a variable||Variable|

### Crear un registro
  
Permite crear un registro en SalesForce
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Recurso a utilizar||sobjects|
|Objeto a utilizar||Account|
|Datos para asignar al registro||data|
|Asignar resultado a variable||Variable|

### Modificar un registro
  
Permite modificar un registro en SalesForce
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Recurso a utilizar||sobjects|
|Objeto a utilizar||Account|
|Registro a modificar||001D000000INjVe|
|Datos para asignar al registro||data|
|Asignar resultado a variable||Variable|

### Eliminar un registro
  
Permite eliminar un registro en SalesForce
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Recurso a utilizar||sobjects|
|Objeto a utilizar||Account|
|Registro a elminar||001D000000INjVe|
|Asignar resultado a variable||Variable|

### Obtener campos especificos
  
Permite obtener campos de un record en SalesForce
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Recurso a utilizar||sobjects|
|Objeto a utilizar||Account|
|Registro a consultar||001D000000INjVe|
|Campos||Cuenta,Nombre,Fecha|
|Asignar resultado a variable||Variable|
