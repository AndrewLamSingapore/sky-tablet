// Design-only Azure exercise. No deployment or public access.
targetScope = 'resourceGroup'

@description('Globally unique, lowercase alphanumeric learning storage account name.')
@minLength(3)
@maxLength(24)
param storageName string

param location string = resourceGroup().location

resource archive 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageName
  location: location
  kind: 'StorageV2'
  sku: {
    name: 'Standard_LRS'
  }
  tags: {
    purpose: 'genesis-learning-design'
  }
  properties: {
    publicNetworkAccess: 'Disabled'
    allowBlobPublicAccess: false
    allowSharedKeyAccess: false
    supportsHttpsTrafficOnly: true
    minimumTlsVersion: 'TLS1_2'
    networkAcls: {
      defaultAction: 'Deny'
      bypass: 'None'
    }
  }
}

output archiveResourceId string = archive.id
