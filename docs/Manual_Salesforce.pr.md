



# Salesforce
  
Módulo para interagir com o ecossistema Salesforce.  

*Read this in other languages: [English](Manual_Salesforce.md), [Português](Manual_Salesforce.pr.md), [Español](Manual_Salesforce.es.md)*
  
![banner](imgs/Banner_Salesforce.png)
## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  



## Como usar este módulo
  
Antes de usar este módulo, você precisará do SalesForce:

 * Username.
 * Password.
 * Consumer Key (é obtido de App Manager | Setup -> App Manager -> "Visualizar" seu aplicativo de API).
 * Consumer Secret (é obtido de App Manager | Setup -> App Manager -> "Visualizar" seu aplicativo de API).
 * Security Token (é obtido de My Personal Information | Profile -> Settings -> Reiniciar My Security Token).


## Descrição do comando

### Conecte ao Salesforce
  
Conecte sua conta do Salesforce
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Username||username|
|Password||********|
|client_id||3MVG9ayzKZt5EleHsI9aFM|
|client_secret||E6F1E861EED2E92DB0DA70131307C738D91|
|token||4Tl3VbIRSYMNTs4|
|domain||rocketbot.my|
|Timeout opcional (segundos)|Tempo máximo para estabelecer uma conexão com o Salesforce, em segundos. Padrão 30 segundos.|30|
|Atribuir resultado à variável||Variável|

### Obter lista de recursos
  
Obtém a lista de recursos do Salesforce
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Atribuir resultado à variável||Variável|

### Obter lista de objetos
  
Obtém a lista de objetos Salesforce
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Recurso para usar||sobjects|
|Atribuir resultado à variável||Variável|

### Obter metadata
  
Obter metadados de objetos do Salesforce
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Recurso para usar||sobjects|
|Objeto a ser usado||Account|
|Atribuir resultado à variável||Variável|

### Criar um registro
  
Permite criar um registro no SalesForce
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Recurso para usar||sobjects|
|Objeto a ser usado||Account|
|Dados a atribuir ao registo ||data|
|Atribuir resultado à variável||Variável|

### Modificar um registro
  
Permite modificar um registro no SalesForce
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Recurso para usar||sobjects|
|Objeto a ser usado||Account|
|Registro para modificar||001D000000INjVe|
|Dados a atribuir ao registo ||data|
|Atribuir resultado à variável||Variável|

### Conecte ao Salesforce
  
Conecte sua conta do Salesforce
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Recurso para usar||sobjects|
|Objeto a ser usado||Account|
|Registro para deletar||001D000000INjVe|
|Atribuir resultado à variável||Variável|

### Obter campos específicos
  
Permite obter campos de um registro no SalesForce
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Recurso para usar||sobjects|
|Objeto a ser usado||Account|
|Registro para consultar||001D000000INjVe|
|Campor||Conta,Nome,Data|
|Atribuir resultado à variável||Variável|
