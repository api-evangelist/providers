---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 59
  human_in_the_loop: 0
  name: Azure Container Registry Agentic Access
  operation_count: 101
  slug: azure-container-registry-agentic-access
  summary_line: 101 operations · 59 acting
api_count: 4
apis:
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: The Registries API from Azure Container Registry — 7 operation(s) for registries.
  name: Azure Container Registry Registries API
  slug: azure-container-registry-registries-api
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: The Replications API from Azure Container Registry — 2 operation(s) for replications.
  name: Azure Container Registry Replications API
  slug: azure-container-registry-replications-api
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: The Webhooks API from Azure Container Registry — 5 operation(s) for webhooks.
  name: Azure Container Registry Webhooks API
  slug: azure-container-registry-webhooks-api
- baseURL: https://{registry}.azurecr.io/
  baseurl_source: declared
  description: The Blobs API from microsoft-azure-container-registry — 1 operation(s) for blobs.
  name: Azure Container Registry Blobs API
  slug: microsoft-azure-container-registry-blobs-api
- baseURL: https://{registry}.azurecr.io/
  baseurl_source: declared
  description: The Manifests API from microsoft-azure-container-registry — 1 operation(s) for manifests.
  name: Azure Container Registry Manifests API
  slug: microsoft-azure-container-registry-manifests-api
- baseURL: https://{registry}.azurecr.io/
  baseurl_source: declared
  description: The Acr API from Azure Container Registry — 6 operation(s) for acr.
  name: Azure Container Registry Acr API
  slug: azure-container-registry-acr-api
- baseURL: https://{registry}.azurecr.io/
  baseurl_source: declared
  description: The Azure Container Registry API from Azure Container Registry — 2 operation(s) for azure container registry.
  name: Azure Container Registry Azure Container Registry API
  slug: azure-container-registry-azure-container-registry-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CacheRules API from Azure Container Registry — 2 operation(s) for cacherules.
  name: Azure Container Registry Cache Rules API
  slug: azure-container-registry-cacherules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectedRegistries API from Azure Container Registry — 3 operation(s) for connectedregistries.
  name: Azure Container Registry Connected Registries API
  slug: azure-container-registry-connectedregistries-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CredentialSets API from Azure Container Registry — 2 operation(s) for credentialsets.
  name: Azure Container Registry Credential Sets API
  slug: azure-container-registry-credentialsets-api
- baseURL: https://{registry}.azurecr.io/
  baseurl_source: declared
  description: The Oauth2 API from Azure Container Registry — 2 operation(s) for oauth2.
  name: Azure Container Registry Oauth2 API
  slug: azure-container-registry-oauth2-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Container Registry — 1 operation(s) for operations.
  name: Azure Container Registry Operations API
  slug: azure-container-registry-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure Container Registry — 2 operation(s) for privatelinkresources.
  name: Azure Container Registry Private Link Resources API
  slug: azure-container-registry-privatelinkresources-api
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: The Runs API from Azure Container Registry — 4 operation(s) for runs.
  name: Azure Container Registry Runs API
  slug: azure-container-registry-runs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ScopeMaps API from Azure Container Registry — 2 operation(s) for scopemaps.
  name: Azure Container Registry Scope Maps API
  slug: azure-container-registry-scopemaps-api
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: The Tasks API from Azure Container Registry — 3 operation(s) for tasks.
  name: Azure Container Registry Tasks API
  slug: azure-container-registry-tasks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Tokens API from Azure Container Registry — 2 operation(s) for tokens.
  name: Azure Container Registry Tokens API
  slug: azure-container-registry-tokens-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Container Registry — 2 operation(s) for private endpoint connections.
  name: Azure Container Registry Private Endpoint Connections API
  slug: azure-container-registry-private-endpoint-connections-api
artifact_total: 170
collections:
- collection_type: open
  name: ContainerRegistryManagementClient Operation API
  slug: open-azure-container-registry-operation-api
- collection_type: open
  name: ContainerRegistryManagementClient Operation Registries API
  slug: open-azure-container-registry-registries-api
- collection_type: open
  name: ContainerRegistryManagementClient Operation Replications API
  slug: open-azure-container-registry-replications-api
- collection_type: open
  name: ContainerRegistryManagementClient Operation Webhooks API
  slug: open-azure-container-registry-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/azure-container-registry/rules/azure-container-registry-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-registry-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-registry/rules/azure-container-registry-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-registry-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-registry/rules/azure-container-registry-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-registry-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-registry/json-ld/azure-container-registry-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-container-registry-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-container-registry/vocabulary/azure-container-registry-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-container-registry-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/azure-container-registry/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/azure-container-registry/data-model/azure-container-registry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-container-registry-data-model.yml
- group: build
  href: https://artifacts.apis.io/azure-container-registry/cli/azure-container-registry-cli.yml
  title: ''
  type: CLI
  url: cli/azure-container-registry-cli.yml
- group: design
  href: https://artifacts.apis.io/azure-container-registry/conventions/azure-container-registry-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-container-registry-conventions.yml
- group: design
  href: https://artifacts.apis.io/azure-container-registry/lifecycle/azure-container-registry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-container-registry-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-container-registry/errors/azure-container-registry-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-container-registry-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-container-registry/conformance/azure-container-registry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-container-registry-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-container-registry/llms/azure-container-registry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-container-registry-llms.txt
- group: build
  href: https://artifacts.apis.io/azure-container-registry/mcp/azure-container-registry-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/azure-container-registry-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/azure-container-registry/mcp/azure-container-registry-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/azure-container-registry-mcp.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-registry/well-known/azure-container-registry-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-container-registry-www-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-container-registry/well-known/azure-container-registry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-container-registry-well-known.yml
- group: other
  href: https://artifacts.apis.io/azure-container-registry/hosts/azure-container-registry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-container-registry-hosts.yml
- group: build
  href: https://artifacts.apis.io/azure-container-registry/integrations/azure-container-registry-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/azure-container-registry-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/azure-container-registry/vendors/azure-container-registry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-container-registry-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-container-registry/packages/azure-container-registry-packages.yml
  title: ''
  type: SDKs
  url: packages/azure-container-registry-packages.yml
- group: build
  href: https://artifacts.apis.io/azure-container-registry/packages/azure-container-registry-packages.yml
  title: ''
  type: Packages
  url: packages/azure-container-registry-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: commercial
  href: https://artifacts.apis.io/azure-container-registry/plans/azure-container-registry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-container-registry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/azure-container-registry/rate-limits/azure-container-registry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-container-registry-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/azure-container-registry/finops/azure-container-registry-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-container-registry-finops.yml
- group: other
  href: https://artifacts.apis.io/azure-container-registry/capabilities/azure-container-registry-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/azure-container-registry-capability-edges.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/azure-container-registry/agentic-access/azure-container-registry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-container-registry-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-registry/security/azure-container-registry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-container-registry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-registry/security/azure-container-registry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-container-registry-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-registry/authentication/azure-container-registry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-container-registry-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-registry/scopes/azure-container-registry-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-container-registry-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/container-registry
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/container-registry/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/container-registry/container-registry-get-started-portal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/container-registry/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: commercial
  href: https://artifacts.apis.io/azure-container-registry/terms/azure-container-registry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azure-container-registry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azure-container-registry/privacy/azure-container-registry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azure-container-registry-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azure-container-registry/eligibility/azure-container-registry-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azure-container-registry-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azure-container-registry/ai-preferences/azure-container-registry-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azure-container-registry-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/azure-container-registry/data-license/azure-container-registry-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azure-container-registry-data-license.yml
created: '2026-03-26'
description: Azure Container Registry is a managed Docker registry service based on the open-source Docker Registry for storing and managing private container images and artifacts. It supports automated container image builds, geo-replication, and integrates with Azure Kubernetes Service and other Azure deployment targets.
examples:
- key_count: 1
  name: Azure Container Registry Actor Example
  slug: azure-container-registry-actor-example
- key_count: 2
  name: Azure Container Registry Callback Config Example
  slug: azure-container-registry-callback-config-example
- key_count: 1
  name: Azure Container Registry Encryption Property Example
  slug: azure-container-registry-encryption-property-example
- key_count: 3
  name: Azure Container Registry Event Content Example
  slug: azure-container-registry-event-content-example
- key_count: 0
  name: Azure Container Registry Event Example
  slug: azure-container-registry-event-example
- key_count: 1
  name: Azure Container Registry Event Info Example
  slug: azure-container-registry-event-info-example
- key_count: 2
  name: Azure Container Registry Event List Result Example
  slug: azure-container-registry-event-list-result-example
- key_count: 4
  name: Azure Container Registry Event Request Message Example
  slug: azure-container-registry-event-request-message-example
- key_count: 5
  name: Azure Container Registry Event Response Message Example
  slug: azure-container-registry-event-response-message-example
- key_count: 4
  name: Azure Container Registry Identity Properties Example
  slug: azure-container-registry-identity-properties-example
- key_count: 3
  name: Azure Container Registry Import Image Parameters Example
  slug: azure-container-registry-import-image-parameters-example
- key_count: 2
  name: Azure Container Registry Import Source Credentials Example
  slug: azure-container-registry-import-source-credentials-example
- key_count: 3
  name: Azure Container Registry Import Source Example
  slug: azure-container-registry-import-source-example
- key_count: 2
  name: Azure Container Registry Ip Rule Example
  slug: azure-container-registry-ip-rule-example
- key_count: 2
  name: Azure Container Registry Key Vault Properties Example
  slug: azure-container-registry-key-vault-properties-example
- key_count: 3
  name: Azure Container Registry Network Rule Set Example
  slug: azure-container-registry-network-rule-set-example
- key_count: 2
  name: Azure Container Registry Operation Definition Example
  slug: azure-container-registry-operation-definition-example
- key_count: 4
  name: Azure Container Registry Operation Display Definition Example
  slug: azure-container-registry-operation-display-definition-example
- key_count: 6
  name: Azure Container Registry Operation Metric Specification Definition Example
  slug: azure-container-registry-operation-metric-specification-definition-example
- key_count: 0
  name: Azure Container Registry Operation Properties Definition Example
  slug: azure-container-registry-operation-properties-definition-example
- key_count: 1
  name: Azure Container Registry Operation Service Specification Definition Example
  slug: azure-container-registry-operation-service-specification-definition-example
- key_count: 0
  name: Azure Container Registry Policies Example
  slug: azure-container-registry-policies-example
- key_count: 1
  name: Azure Container Registry Quarantine Policy Example
  slug: azure-container-registry-quarantine-policy-example
- key_count: 1
  name: Azure Container Registry Regenerate Credential Parameters Example
  slug: azure-container-registry-regenerate-credential-parameters-example
- key_count: 0
  name: Azure Container Registry Registry Example
  slug: azure-container-registry-registry-example
- key_count: 2
  name: Azure Container Registry Registry List Credentials Result Example
  slug: azure-container-registry-registry-list-credentials-result-example
- key_count: 2
  name: Azure Container Registry Registry List Result Example
  slug: azure-container-registry-registry-list-result-example
- key_count: 2
  name: Azure Container Registry Registry Name Check Request Example
  slug: azure-container-registry-registry-name-check-request-example
- key_count: 3
  name: Azure Container Registry Registry Name Status Example
  slug: azure-container-registry-registry-name-status-example
finops:
- has_sources: true
  method: derived
  name: Azure Container Registry Finops
  primary_unit: ''
  service_category: ''
  slug: azure-container-registry-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azure-container-registry.png
json_schemas:
- name: AcrAccessToken
  property_count: 1
  slug: azure-container-registry-acr-access-token
- name: AcrManifests
  property_count: 4
  slug: azure-container-registry-acr-manifests
- name: AcrRefreshToken
  property_count: 1
  slug: azure-container-registry-acr-refresh-token
- name: Actor
  property_count: 1
  slug: azure-container-registry-actor
- name: ArtifactManifestProperties
  property_count: 3
  slug: azure-container-registry-artifact-manifest-properties
- name: ArtifactTagProperties
  property_count: 3
  slug: azure-container-registry-artifact-tag-properties
- name: CacheRule
  property_count: 1
  slug: azure-container-registry-cache-rule
- name: CacheRuleUpdateParameters
  property_count: 1
  slug: azure-container-registry-cache-rule-update-parameters
- name: CacheRulesListResult
  property_count: 2
  slug: azure-container-registry-cache-rules-list-result
- name: CallbackConfig
  property_count: 2
  slug: azure-container-registry-callback-config
- name: ConnectedRegistryListResult
  property_count: 2
  slug: azure-container-registry-connected-registry-list-result
- name: ConnectedRegistry
  property_count: 1
  slug: azure-container-registry-connected-registry
- name: ConnectedRegistryUpdateParameters
  property_count: 1
  slug: azure-container-registry-connected-registry-update-parameters
- name: ContainerRepositoryProperties
  property_count: 7
  slug: azure-container-registry-container-repository-properties
- name: CredentialSetListResult
  property_count: 2
  slug: azure-container-registry-credential-set-list-result
- name: CredentialSet
  property_count: 2
  slug: azure-container-registry-credential-set
- name: CredentialSetUpdateParameters
  property_count: 2
  slug: azure-container-registry-credential-set-update-parameters
- name: EncryptionProperty
  property_count: 2
  slug: azure-container-registry-encryption-property
- name: EventContent
  property_count: 7
  slug: azure-container-registry-event-content
- name: EventInfo
  property_count: 1
  slug: azure-container-registry-event-info
- name: EventListResult
  property_count: 2
  slug: azure-container-registry-event-list-result
- name: EventRequestMessage
  property_count: 5
  slug: azure-container-registry-event-request-message
- name: EventResponseMessage
  property_count: 5
  slug: azure-container-registry-event-response-message
- name: Event
  property_count: 2
  slug: azure-container-registry-event
- name: GenerateCredentialsParameters
  property_count: 3
  slug: azure-container-registry-generate-credentials-parameters
- name: IdentityProperties
  property_count: 4
  slug: azure-container-registry-identity-properties
- name: ImportImageParameters
  property_count: 4
  slug: azure-container-registry-import-image-parameters
- name: ImportSourceCredentials
  property_count: 2
  slug: azure-container-registry-import-source-credentials
- name: ImportSource
  property_count: 4
  slug: azure-container-registry-import-source
- name: IPRule
  property_count: 2
  slug: azure-container-registry-ip-rule
- name: KeyVaultProperties
  property_count: 2
  slug: azure-container-registry-key-vault-properties
- name: Manifest
  property_count: 1
  slug: azure-container-registry-manifest
- name: ManifestWrapper
  property_count: 12
  slug: azure-container-registry-manifest-wrapper
- name: NetworkRuleSet
  property_count: 3
  slug: azure-container-registry-network-rule-set
- name: OperationDefinition
  property_count: 4
  slug: azure-container-registry-operation-definition
- name: OperationDisplayDefinition
  property_count: 4
  slug: azure-container-registry-operation-display-definition
- name: OperationListResult
  property_count: 2
  slug: azure-container-registry-operation-list-result
- name: OperationMetricSpecificationDefinition
  property_count: 6
  slug: azure-container-registry-operation-metric-specification-definition
- name: OperationPropertiesDefinition
  property_count: 1
  slug: azure-container-registry-operation-properties-definition
- name: OperationServiceSpecificationDefinition
  property_count: 1
  slug: azure-container-registry-operation-service-specification-definition
- name: Policies
  property_count: 3
  slug: azure-container-registry-policies
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: azure-container-registry-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 5
  slug: azure-container-registry-private-endpoint-connection
- name: PrivateLinkResourceListResult
  property_count: 2
  slug: azure-container-registry-private-link-resource-list-result
- name: QuarantinePolicy
  property_count: 1
  slug: azure-container-registry-quarantine-policy
- name: RegenerateCredentialParameters
  property_count: 1
  slug: azure-container-registry-regenerate-credential-parameters
- name: RegistryListCredentialsResult
  property_count: 2
  slug: azure-container-registry-registry-list-credentials-result
- name: RegistryListResult
  property_count: 2
  slug: azure-container-registry-registry-list-result
- name: RegistryNameCheckRequest
  property_count: 2
  slug: azure-container-registry-registry-name-check-request
- name: RegistryNameStatus
  property_count: 3
  slug: azure-container-registry-registry-name-status
- name: Registry
  property_count: 3
  slug: azure-container-registry-registry
- name: RegistryUpdateParameters
  property_count: 4
  slug: azure-container-registry-registry-update-parameters
- name: ReplicationListResult
  property_count: 2
  slug: azure-container-registry-replication-list-result
- name: Replication
  property_count: 6
  slug: azure-container-registry-replication
- name: ReplicationUpdateParameters
  property_count: 1
  slug: azure-container-registry-replication-update-parameters
- name: RepositoryChangeableAttributes
  property_count: 4
  slug: azure-container-registry-repository-changeable-attributes
- name: RunGetLogResult
  property_count: 1
  slug: azure-container-registry-run-get-log-result
- name: RunListResult
  property_count: 2
  slug: azure-container-registry-run-list-result
- name: Run
  property_count: 4
  slug: azure-container-registry-run
- name: RunUpdateParameters
  property_count: 1
  slug: azure-container-registry-run-update-parameters
- name: ScopeMapListResult
  property_count: 2
  slug: azure-container-registry-scope-map-list-result
- name: ScopeMap
  property_count: 1
  slug: azure-container-registry-scope-map
- name: ScopeMapUpdateParameters
  property_count: 1
  slug: azure-container-registry-scope-map-update-parameters
- name: TagList
  property_count: 4
  slug: azure-container-registry-tag-list
- name: TaskListResult
  property_count: 2
  slug: azure-container-registry-task-list-result
- name: Task
  property_count: 7
  slug: azure-container-registry-task
- name: TaskUpdateParameters
  property_count: 3
  slug: azure-container-registry-task-update-parameters
- name: TokenListResult
  property_count: 2
  slug: azure-container-registry-token-list-result
- name: Token
  property_count: 1
  slug: azure-container-registry-token
- name: TokenUpdateParameters
  property_count: 1
  slug: azure-container-registry-token-update-parameters
- name: WebhookCreateParameters
  property_count: 3
  slug: azure-container-registry-webhook-create-parameters
- name: WebhookListResult
  property_count: 2
  slug: azure-container-registry-webhook-list-result
- name: Webhook
  property_count: 6
  slug: azure-container-registry-webhook
- name: WebhookUpdateParameters
  property_count: 2
  slug: azure-container-registry-webhook-update-parameters
json_structures:
- name: Azure Container Registry Actor Structure
  property_count: 1
  slug: azure-container-registry-actor-structure
- name: Azure Container Registry Callback Config Structure
  property_count: 2
  slug: azure-container-registry-callback-config-structure
- name: Azure Container Registry Encryption Property Structure
  property_count: 2
  slug: azure-container-registry-encryption-property-structure
- name: Azure Container Registry Event Content Structure
  property_count: 7
  slug: azure-container-registry-event-content-structure
- name: Azure Container Registry Event Info Structure
  property_count: 1
  slug: azure-container-registry-event-info-structure
- name: Azure Container Registry Event List Result Structure
  property_count: 2
  slug: azure-container-registry-event-list-result-structure
- name: Azure Container Registry Event Request Message Structure
  property_count: 5
  slug: azure-container-registry-event-request-message-structure
- name: Azure Container Registry Event Response Message Structure
  property_count: 5
  slug: azure-container-registry-event-response-message-structure
- name: Azure Container Registry Event Structure
  property_count: 2
  slug: azure-container-registry-event-structure
- name: Azure Container Registry Identity Properties Structure
  property_count: 4
  slug: azure-container-registry-identity-properties-structure
- name: Azure Container Registry Import Image Parameters Structure
  property_count: 4
  slug: azure-container-registry-import-image-parameters-structure
- name: Azure Container Registry Import Source Credentials Structure
  property_count: 2
  slug: azure-container-registry-import-source-credentials-structure
- name: Azure Container Registry Import Source Structure
  property_count: 4
  slug: azure-container-registry-import-source-structure
- name: Azure Container Registry Ip Rule Structure
  property_count: 2
  slug: azure-container-registry-ip-rule-structure
- name: Azure Container Registry Key Vault Properties Structure
  property_count: 2
  slug: azure-container-registry-key-vault-properties-structure
- name: Azure Container Registry Network Rule Set Structure
  property_count: 3
  slug: azure-container-registry-network-rule-set-structure
- name: Azure Container Registry Operation Definition Structure
  property_count: 4
  slug: azure-container-registry-operation-definition-structure
- name: Azure Container Registry Operation Display Definition Structure
  property_count: 4
  slug: azure-container-registry-operation-display-definition-structure
- name: Azure Container Registry Operation Metric Specification Definition Structure
  property_count: 6
  slug: azure-container-registry-operation-metric-specification-definition-structure
- name: Azure Container Registry Operation Properties Definition Structure
  property_count: 1
  slug: azure-container-registry-operation-properties-definition-structure
- name: Azure Container Registry Operation Service Specification Definition Structure
  property_count: 1
  slug: azure-container-registry-operation-service-specification-definition-structure
- name: Azure Container Registry Policies Structure
  property_count: 3
  slug: azure-container-registry-policies-structure
- name: Azure Container Registry Quarantine Policy Structure
  property_count: 1
  slug: azure-container-registry-quarantine-policy-structure
- name: Azure Container Registry Regenerate Credential Parameters Structure
  property_count: 1
  slug: azure-container-registry-regenerate-credential-parameters-structure
- name: Azure Container Registry Registry List Credentials Result Structure
  property_count: 2
  slug: azure-container-registry-registry-list-credentials-result-structure
- name: Azure Container Registry Registry List Result Structure
  property_count: 2
  slug: azure-container-registry-registry-list-result-structure
- name: Azure Container Registry Registry Name Check Request Structure
  property_count: 2
  slug: azure-container-registry-registry-name-check-request-structure
- name: Azure Container Registry Registry Name Status Structure
  property_count: 3
  slug: azure-container-registry-registry-name-status-structure
- name: Azure Container Registry Registry Structure
  property_count: 3
  slug: azure-container-registry-registry-structure
jsonld:
- class_count: 22
  name: Azure Container Registry Context
  property_count: 52
  slug: azure-container-registry-context
layout: provider
mcp_servers:
- description: Microsoft publishes the Azure MCP Server, a first-party MCP server spanning Azure services; its acr namespace exposes Azure Container Registry tools. It is distributed as an npm package run locally ov
  name: Azure MCP Server (Azure Container Registry tools)
  slug: azure-mcp-server-azure-container-registry-tools
modified: '2026-05-19'
name: Azure Container Registry
nav: Providers
network: true
overview: 'Azure Container Registry publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Registries API, Replications API, Webhooks API, and 15 more. Tagged areas include Microsoft Azure, Container Images, Containers, Docker, and Registry.


  The Azure Container Registry catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Azure Container Registry''s developer surface includes CLI, changelog, developer portal, support, authentication, documentation, getting-started guide, and 43 more developer resources.'
plans:
- name: Azure Container Registry Plans Pricing
  plan_count: 3
  slug: azure-container-registry-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 22
  name: Azure Container Registry Rate Limits
  slug: azure-container-registry-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Azure Container Registry — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: azure-container-registry-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Azure Container Registry API Rules
  rule_count: 58
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 15
  slug: azure-container-registry-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Azure Container Registry API Rules
  rule_count: 18
  severity_counts:
    error: 5
    hint: 0
    info: 4
    warn: 9
  slug: azure-container-registry-spectral-rules
scopes:
- name: Azure Container Registry Scopes
  scope_count: 2
  slug: azure-container-registry-scopes
  summary_line: 2 scopes · implicit
score:
  band: exemplar
  composite: 69.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 64.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.7
  coverage:
    artifact_dirs: 46
    catalog_earned: 88.0
    catalog_earned_first_party: 24.0
    catalog_gap: 27.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 59.8
    developer_ergonomics: 66.1
    discoverability: 78.3
    operational_transparency: 71.4
  previous_composite: 69.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 2.3
      total: 44
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/azure-container-registry/azure-container-registry-2026-06-20T172845.png
security:
- kind: authentication
  name: Azure Container Registry Authentication
  slug: azure-container-registry-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Azure Container Registry Domain Security
  slug: azure-container-registry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Container Registry Vulnerability Disclosure
  slug: azure-container-registry-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: automate-builds
  slug: azure-container-registry-automate-builds
- name: manage-images
  slug: azure-container-registry-manage-images
- name: provision-registry
  slug: azure-container-registry-provision-registry
slug: azure-container-registry
tags:
- Microsoft Azure
- Container Images
- Containers
- Docker
- Registry
website: https://azure.microsoft.com/en-us/products/container-registry
---
