---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: Azure Event Hubs Agentic Access
  operation_count: 100
  slug: microsoft-azure-event-hubs-agentic-access
  summary_line: 100 operations · 55 acting
api_count: 1
apis:
- baseURL: https://{namespace}.servicebus.windows.net
  baseurl_source: declared
  description: Event-driven messaging API for publishing and consuming events via AMQP 1.0, Kafka, and HTTPS protocols. Supports partitioned event streams, consumer groups, and publisher policies.
  name: Azure Event Hubs Messaging API
  slug: azure-event-hubs-messaging-api
- description: Client libraries for various programming languages to interact with Event Hubs.
  name: Azure Event Hubs SDK
  slug: azure-event-hubs-sdk
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for listing available Event Hub REST API operations.
  name: Azure Event Hubs Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Event Hubs REST API operations
    question: Which operations does the Event Hubs REST API support?
  phrasing_ops: 1
  slug: microsoft-azure-event-hubs-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ArmDisasterRecoveries API from Azure Event Hubs — 4 operation(s) for armdisasterrecoveries.
  name: Azure Event Hubs Arm Disaster Recoveries API
  phrasing_intents:
  - id: DisasterRecoveryConfigs_List
    intent: List disaster recovery configurations
    question: Which disaster recovery aliases are set up for my Event Hubs namespace?
  - id: DisasterRecoveryConfigs_Get
    intent: Get a disaster recovery configuration
    question: What are the details of one disaster recovery alias?
  - id: DisasterRecoveryConfigs_CreateOrUpdate
    intent: Create or update a disaster recovery alias
    question: How do I set up a disaster recovery alias between two namespaces?
  - id: DisasterRecoveryConfigs_Delete
    intent: Delete a disaster recovery alias
    question: Can I remove a disaster recovery alias?
  - id: DisasterRecoveryConfigs_BreakPairing
    intent: Break a disaster recovery pairing
    question: How do I stop replication between a primary and secondary namespace?
  - id: DisasterRecoveryConfigs_FailOver
    intent: Fail over to the secondary namespace
    question: How do I switch to the secondary namespace after a disaster?
  phrasing_ops: 6
  slug: microsoft-azure-event-hubs-armdisasterrecoveries-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AuthorizationRules API from Azure Event Hubs — 4 operation(s) for authorizationrules.
  name: Azure Event Hubs Authorization Rules API
  phrasing_intents:
  - id: Namespaces_ListAuthorizationRules
    intent: List authorization rules on an Event Hubs namespace
    question: Which authorization rules exist on my Event Hubs namespace?
  - id: Namespaces_GetAuthorizationRule
    intent: Get one authorization rule on a namespace
    question: What permissions does a specific authorization rule on my namespace grant?
  - id: Namespaces_CreateOrUpdateAuthorizationRule
    intent: Create or update an authorization rule on a namespace
    question: How do I create a new shared access policy on an Event Hubs namespace?
  - id: Namespaces_DeleteAuthorizationRule
    intent: Delete an authorization rule from a namespace
    question: How do I remove a shared access policy from an Event Hubs namespace?
  - id: Namespaces_ListKeys
    intent: Get connection strings for a namespace authorization rule
    question: Where do I get the primary and secondary connection strings for a namespace rule?
  - id: Namespaces_RegenerateKeys
    intent: Regenerate an Event Hubs namespace connection string key
    question: How do I rotate the primary or secondary connection string of an Event Hubs namespace?
  phrasing_ops: 6
  slug: microsoft-azure-event-hubs-authorizationrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Clusters API from Azure Event Hubs — 5 operation(s) for clusters.
  name: Azure Event Hubs Clusters API
  phrasing_intents:
  - id: Clusters_ListBySubscription
    intent: List Event Hubs clusters in a subscription
    question: Which Event Hubs dedicated clusters exist across my subscription?
  - id: Clusters_ListByResourceGroup
    intent: List Event Hubs clusters in a resource group
    question: What Event Hubs clusters are in one resource group?
  - id: Clusters_Get
    intent: Get an Event Hubs cluster
    question: How do I look up the details of a single Event Hubs cluster?
  - id: Clusters_CreateOrUpdate
    intent: Create or replace an Event Hubs cluster
    question: How do I create a dedicated Event Hubs cluster?
  - id: Clusters_Update
    intent: Update an Event Hubs cluster
    question: Can I change the SKU of an existing Event Hubs cluster?
  - id: Clusters_Delete
    intent: Delete an Event Hubs cluster
    question: How do I delete a dedicated Event Hubs cluster?
  - id: Clusters_ListNamespaces
    intent: List namespaces in an Event Hubs cluster
    question: Which Event Hubs namespaces live inside a dedicated cluster?
  - id: Configuration_Get
    intent: Get an Event Hubs cluster's quota settings
    question: What quotas and settings apply to my Event Hubs cluster?
  phrasing_ops: 9
  slug: microsoft-azure-event-hubs-clusters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DisasterRecoveryConfigs API from Azure Event Hubs — 3 operation(s) for disasterrecoveryconfigs.
  name: Azure Event Hubs Disaster Recovery Configs API
  phrasing_intents:
  - id: DisasterRecoveryConfigs_ListAuthorizationRules
    intent: List authorization rules for a DR config
    question: Which authorization rules exist on my Event Hubs disaster recovery alias?
  - id: DisasterRecoveryConfigs_GetAuthorizationRule
    intent: Get one authorization rule on a DR config
    question: What permissions does a specific SAS rule on my DR alias grant?
  - id: DisasterRecoveryConfigs_ListKeys
    intent: Get connection strings for a DR config
    question: How do I get the primary and secondary connection strings for a DR alias?
  phrasing_ops: 3
  slug: microsoft-azure-event-hubs-disasterrecoveryconfigs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The EHNamespaces API from Azure Event Hubs — 6 operation(s) for ehnamespaces.
  name: Azure Event Hubs EH Namespaces API
  phrasing_intents:
  - id: Namespaces_List
    intent: List all Event Hubs namespaces
    question: Which Event Hubs namespaces exist in my subscription?
  - id: Namespaces_ListByResourceGroup
    intent: List Event Hubs namespaces in a resource group
    question: What Event Hubs namespaces are in one resource group?
  - id: Namespaces_Get
    intent: Get an Event Hubs namespace
    question: What are the details of one Event Hubs namespace?
  - id: Namespaces_CreateOrUpdate
    intent: Create or update an Event Hubs namespace
    question: How do I create an Event Hubs namespace?
  - id: Namespaces_Update
    intent: Update an Event Hubs namespace
    question: Can I change the tags on an existing namespace?
  - id: Namespaces_Delete
    intent: Delete an Event Hubs namespace
    question: How do I delete an Event Hubs namespace?
  - id: DisasterRecoveryConfigs_CheckNameAvailability
    intent: Check a GeoDR alias name
    question: Is a GeoDR alias name already taken?
  - id: Namespaces_Failover
    intent: Fail over a GeoDR namespace
    question: How do I fail over a GeoDR namespace?
  phrasing_ops: 9
  slug: microsoft-azure-event-hubs-ehnamespaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The EventHubs API from Azure Event Hubs — 6 operation(s) for eventhubs.
  name: Azure Event Hubs Event Hubs API
  phrasing_intents:
  - id: EventHubs_ListAuthorizationRules
    intent: List authorization rules on an Event Hub
    question: Which shared access policies are defined on my Event Hub?
  - id: EventHubs_GetAuthorizationRule
    intent: Get an Event Hub authorization rule
    question: What permissions does a specific Event Hub policy grant?
  - id: EventHubs_CreateOrUpdateAuthorizationRule
    intent: Create or update an Event Hub authorization rule
    question: How do I add a new SAS policy to an Event Hub?
  - id: EventHubs_DeleteAuthorizationRule
    intent: Delete an Event Hub authorization rule
    question: Can I remove a shared access policy from an Event Hub?
  - id: EventHubs_ListKeys
    intent: Get connection strings for an Event Hub authorization rule
    question: Where do I find the SAS connection string for my Event Hub?
  - id: EventHubs_RegenerateKeys
    intent: Regenerate an Event Hub authorization rule's keys
    question: How do I rotate the SAS key on an Event Hub?
  - id: EventHubs_ListByNamespace
    intent: List Event Hubs in a namespace
    question: Which Event Hubs exist in my Event Hubs namespace?
  - id: EventHubs_Get
    intent: Get an Event Hub's description
    question: What are the settings of a specific Event Hub?
  phrasing_ops: 10
  slug: microsoft-azure-event-hubs-eventhubs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkRuleSets API from Azure Event Hubs — 2 operation(s) for networkrulesets.
  name: Azure Event Hubs Network Rule Sets API
  phrasing_intents:
  - id: Namespaces_ListNetworkRuleSet
    intent: List a namespace's network rule set
    question: What IP and virtual network rules are configured on my Event Hubs namespace?
  - id: Namespaces_GetNetworkRuleSet
    intent: Get a namespace's network rule set
    question: Which IP and virtual network rules apply to my Event Hubs namespace?
  - id: Namespaces_CreateOrUpdateNetworkRuleSet
    intent: Set a namespace's network rule set
    question: How do I allow only certain IPs to reach my Event Hubs namespace?
  phrasing_ops: 3
  slug: microsoft-azure-event-hubs-networkrulesets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterConfigurations API from Azure Event Hubs — 3 operation(s) for networksecurityperimeterconfigurations.
  name: Azure Event Hubs Network Security Perimeter Configurations API
  phrasing_intents:
  - id: NetworkSecurityPerimeterConfiguration_List
    intent: List network security perimeter configurations
    question: Which network security perimeter configurations exist for my Event Hubs namespace?
  - id: NetworkSecurityPerimeterConfigurations_GetResourceAssociationName
    intent: Get a network security perimeter configuration
    question: What does one network security perimeter configuration on my namespace contain?
  - id: NetworkSecurityPerimeterConfigurations_CreateOrUpdate
    intent: Refresh a network security perimeter configuration
    question: How do I reconcile a network security perimeter configuration with its target?
  phrasing_ops: 3
  slug: microsoft-azure-event-hubs-networksecurityperimeterconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SchemaGroups API from Azure Event Hubs — 2 operation(s) for schemagroups.
  name: Azure Event Hubs Schema Groups API
  phrasing_intents:
  - id: SchemaRegistry_ListByNamespace
    intent: List schema groups in an Event Hubs namespace
    question: Which schema groups are defined in my Event Hubs namespace?
  - id: SchemaRegistry_Get
    intent: Get an Event Hubs schema group
    question: What properties does a particular schema group have?
  - id: SchemaRegistry_CreateOrUpdate
    intent: Create or update an Event Hubs schema group
    question: How do I create a new schema group for my Event Hubs namespace?
  - id: SchemaRegistry_Delete
    intent: Delete an Event Hubs schema group
    question: Can I delete a schema group I no longer use?
  phrasing_ops: 4
  slug: microsoft-azure-event-hubs-schemagroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Event Hubs — 2 operation(s) for subscriptions.
  name: Azure Event Hubs Subscriptions API
  phrasing_intents:
  - id: Clusters_ListAvailableClusterRegion
    intent: List regions with pre-provisioned Event Hubs clusters
    question: In which Azure regions can I pre-provision an Event Hubs cluster?
  - id: Namespaces_CheckNameAvailability
    intent: Check if an Event Hubs namespace name is available
    question: Is an Event Hubs namespace name already taken?
  phrasing_ops: 2
  slug: microsoft-azure-event-hubs-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Application Groups API from Azure Event Hubs — 2 operation(s) for application groups.
  name: Azure Event Hubs Application Groups API
  phrasing_intents:
  - id: ApplicationGroup_ListByNamespace
    intent: List application groups in an Event Hubs namespace
    question: Which application groups are defined in my Event Hubs namespace?
  - id: ApplicationGroup_Get
    intent: Get an application group
    question: What are the details of one application group?
  - id: ApplicationGroup_CreateOrUpdateApplicationGroup
    intent: Create or update an application group
    question: How do I create an application group for my Event Hubs namespace?
  - id: ApplicationGroup_Delete
    intent: Delete an application group
    question: How do I delete an application group from a namespace?
  phrasing_ops: 4
  slug: microsoft-azure-event-hubs-application-groups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Consumer Groups API from Azure Event Hubs — 2 operation(s) for consumer groups.
  name: Azure Event Hubs Consumer Groups API
  phrasing_intents:
  - id: ConsumerGroups_ListByEventHub
    intent: List consumer groups on an event hub
    question: Which consumer groups exist on my Event Hubs event hub?
  - id: ConsumerGroups_Get
    intent: Get a consumer group on an event hub
    question: What are the settings of one consumer group on my event hub?
  - id: ConsumerGroups_CreateOrUpdate
    intent: Create or update a consumer group
    question: How do I create a consumer group on an event hub?
  - id: ConsumerGroups_Delete
    intent: Delete a consumer group
    question: How do I remove a consumer group from an event hub?
  phrasing_ops: 4
  slug: microsoft-azure-event-hubs-consumer-groups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Event Hubs — 2 operation(s) for private endpoint connections.
  name: Azure Event Hubs Private Endpoint Connections API
  phrasing_intents:
  - id: PrivateEndpointConnections_List
    intent: List private endpoint connections on an Event Hubs namespace
    question: Which private endpoint connections are attached to my Event Hubs namespace?
  - id: PrivateEndpointConnections_Get
    intent: Get a private endpoint connection on an Event Hubs namespace
    question: What is the approval state of one private endpoint connection on my namespace?
  - id: PrivateEndpointConnections_CreateOrUpdate
    intent: Create or accept a private endpoint connection
    question: How do I approve a private endpoint connection to an Event Hubs namespace?
  - id: PrivateEndpointConnections_Delete
    intent: Delete a private endpoint connection
    question: How do I revoke a private endpoint connection to my namespace?
  phrasing_ops: 4
  slug: microsoft-azure-event-hubs-private-endpoint-connections-api
arazzos:
- description: Create a Geo-DR alias pairing a primary namespace to a secondary, then poll the configuration until replication provisioning succeeds.
  name: Microsoft Azure Event Hubs Configure Geo-Disaster Recovery Pairing
  slug: microsoft-azure-event-hubs-configure-disaster-recovery-pairing-workflow
- description: Create an event hub with Avro capture enabled to an Azure Blob container, then read it back to confirm capture is active.
  name: Microsoft Azure Event Hubs Configure Event Hub Capture to Blob Storage
  slug: microsoft-azure-event-hubs-configure-event-hub-capture-workflow
- description: Create an event hub in an existing namespace, add a consumer group, and confirm the consumer group is listed.
  name: Microsoft Azure Event Hubs Create an Event Hub with a Consumer Group
  slug: microsoft-azure-event-hubs-create-event-hub-with-consumer-group-workflow
- description: Apply a default-deny network rule set with an IP allow rule to a namespace, then read it back to confirm the deny posture.
  name: Microsoft Azure Event Hubs Lock Down a Namespace Network
  slug: microsoft-azure-event-hubs-lock-down-namespace-network-workflow
- description: Create a namespace shared access authorization rule with the requested rights, then fetch its connection strings and keys.
  name: Microsoft Azure Event Hubs Provision an Authorization Rule and Retrieve Keys
  slug: microsoft-azure-event-hubs-provision-authorization-rule-and-keys-workflow
- description: Create an Event Hubs namespace, wait for it to finish provisioning, then create an event hub inside it.
  name: Microsoft Azure Event Hubs Provision a Namespace with an Event Hub
  slug: microsoft-azure-event-hubs-provision-namespace-with-event-hub-workflow
- description: Create an Avro schema group in a namespace's schema registry with a compatibility mode, then read it back to confirm registration.
  name: Microsoft Azure Event Hubs Register a Schema Registry Group
  slug: microsoft-azure-event-hubs-register-schema-group-workflow
- description: Capture the current connection strings for an authorization rule, regenerate one of the keys, and read back the new credentials.
  name: Microsoft Azure Event Hubs Rotate Namespace Keys
  slug: microsoft-azure-event-hubs-rotate-namespace-keys-workflow
artifact_total: 94
asyncapis:
- description: Azure Event Hubs is a big data streaming platform and event ingestion service that can receive and process millions of events per second. This AsyncAPI specification describes the event-driven messagi
  name: Azure Event Hubs Messaging API
  slug: azure-event-hubs-messaging-asyncapi
collections:
- collection_type: postman
  name: Azure Event Hubs Data Plane REST API
  slug: postman-azure-event-hubs-data-plane
- collection_type: postman
  name: Azure Event Hubs Management REST API
  slug: postman-azure-event-hubs-management
- collection_type: open
  name: Azure Event Hubs Data Plane REST API
  slug: open-azure-event-hubs-data-plane
- collection_type: open
  name: Azure Event Hubs Management REST API
  slug: open-azure-event-hubs-management
- collection_type: open
  name: Azure Event Hubs Data Plane REST Authorization Rules API
  slug: open-microsoft-azure-event-hubs-authorization-rules-api
- collection_type: open
  name: Azure Event Hubs Data Plane REST Authorization Rules Consumer Groups API
  slug: open-microsoft-azure-event-hubs-consumer-groups-api
- collection_type: open
  name: Azure Event Hubs Data Plane REST Authorization Rules Disaster Recovery Configs API
  slug: open-microsoft-azure-event-hubs-disaster-recovery-configs-api
- collection_type: open
  name: Azure Data Plane REST Authorization Rules Event Hubs API
  slug: open-microsoft-azure-event-hubs-event-hubs-api
- collection_type: open
  name: Azure Event Hubs Data Plane REST Authorization Rules Events API
  slug: open-microsoft-azure-event-hubs-events-api
- collection_type: open
  name: Azure Event Hubs Data Plane REST Authorization Rules Namespaces API
  slug: open-microsoft-azure-event-hubs-namespaces-api
- collection_type: open
  name: Azure Event Hubs Data Plane REST Authorization Rules Operations API
  slug: open-microsoft-azure-event-hubs-operations-api
- collection_type: open
  name: Azure Event Hubs Data Plane REST Authorization Rules Schema Registry API
  slug: open-microsoft-azure-event-hubs-schema-registry-api
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/rate-limits/microsoft-azure-event-hubs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-event-hubs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/rules/microsoft-azure-event-hubs-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-event-hubs-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/rules/microsoft-azure-event-hubs-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-event-hubs-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/rules/microsoft-azure-event-hubs-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-event-hubs-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/json-ld/microsoft-azure-event-hubs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-event-hubs-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/json-ld/azure-event-hubs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-event-hubs-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/vocabulary/microsoft-azure-event-hubs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-event-hubs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/data-model/microsoft-azure-event-hubs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-event-hubs-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/cli/microsoft-azure-event-hubs-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-event-hubs-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/conventions/microsoft-azure-event-hubs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-event-hubs-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/conventions/microsoft-azure-event-hubs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-event-hubs-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://azure.microsoft.com/en-us/updates/
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/lifecycle/microsoft-azure-event-hubs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-event-hubs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/errors/microsoft-azure-event-hubs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-event-hubs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/errors/microsoft-azure-event-hubs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-event-hubs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/conformance/microsoft-azure-event-hubs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-event-hubs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/llms/microsoft-azure-event-hubs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-event-hubs-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/mcp/microsoft-azure-event-hubs-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-event-hubs-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/mcp/microsoft-azure-event-hubs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-event-hubs-mcp.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/hosts/microsoft-azure-event-hubs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-event-hubs-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/integrations/microsoft-azure-event-hubs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-azure-event-hubs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/vendors/microsoft-azure-event-hubs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-event-hubs-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/packages/microsoft-azure-event-hubs-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-event-hubs-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/plans/microsoft-azure-event-hubs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-event-hubs-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/finops/microsoft-azure-event-hubs-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-event-hubs-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/capabilities/microsoft-azure-event-hubs-capability-edges.yml
  title: Azure Event Hubs Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-event-hubs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/agentic-access/microsoft-azure-event-hubs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-event-hubs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/security/microsoft-azure-event-hubs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-event-hubs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/authentication/microsoft-azure-event-hubs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-event-hubs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/scopes/microsoft-azure-event-hubs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-event-hubs-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-event-hubs/overview
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/arazzo/microsoft-azure-event-hubs-configure-disaster-recovery-pairing-workflow.yml
  title: Microsoft Azure Event Hubs Configure Geo-Disaster Recovery Pairing
  type: Arazzo
  url: arazzo/microsoft-azure-event-hubs-configure-disaster-recovery-pairing-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/arazzo/microsoft-azure-event-hubs-configure-event-hub-capture-workflow.yml
  title: Microsoft Azure Event Hubs Configure Event Hub Capture to Blob Storage
  type: Arazzo
  url: arazzo/microsoft-azure-event-hubs-configure-event-hub-capture-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/arazzo/microsoft-azure-event-hubs-create-event-hub-with-consumer-group-workflow.yml
  title: Microsoft Azure Event Hubs Create an Event Hub with a Consumer Group
  type: Arazzo
  url: arazzo/microsoft-azure-event-hubs-create-event-hub-with-consumer-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/arazzo/microsoft-azure-event-hubs-lock-down-namespace-network-workflow.yml
  title: Microsoft Azure Event Hubs Lock Down a Namespace Network
  type: Arazzo
  url: arazzo/microsoft-azure-event-hubs-lock-down-namespace-network-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/arazzo/microsoft-azure-event-hubs-provision-authorization-rule-and-keys-workflow.yml
  title: Microsoft Azure Event Hubs Provision an Authorization Rule and Retrieve Keys
  type: Arazzo
  url: arazzo/microsoft-azure-event-hubs-provision-authorization-rule-and-keys-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/arazzo/microsoft-azure-event-hubs-provision-namespace-with-event-hub-workflow.yml
  title: Microsoft Azure Event Hubs Provision a Namespace with an Event Hub
  type: Arazzo
  url: arazzo/microsoft-azure-event-hubs-provision-namespace-with-event-hub-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/arazzo/microsoft-azure-event-hubs-register-schema-group-workflow.yml
  title: Microsoft Azure Event Hubs Register a Schema Registry Group
  type: Arazzo
  url: arazzo/microsoft-azure-event-hubs-register-schema-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/arazzo/microsoft-azure-event-hubs-rotate-namespace-keys-workflow.yml
  title: Microsoft Azure Event Hubs Rotate Namespace Keys
  type: Arazzo
  url: arazzo/microsoft-azure-event-hubs-rotate-namespace-keys-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/#blade/HubsExtension/BrowseResource/resourceType/Microsoft.EventHub%2Fnamespaces
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-quickstart-portal
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/event-hubs/
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://azure.microsoft.com/en-us/support/legal/sla/event-hubs/
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/event-hubs/authenticate-application
- group: build
  title: ''
  type: Examples
  url: https://github.com/Azure/azure-event-hubs/tree/master/samples
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/messaging-on-azure-and-net/bg-p/MessagingonAzureBlog
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/event-hubs/
- group: operate
  title: ''
  type: RateLimits
  url: https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-quotas
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/azure/event-hubs/sdks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/services/event-hubs/
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: operate
  title: ''
  type: Community
  url: https://learn.microsoft.com/en-us/answers/tags/165/azure-event-hubs/
- group: auth
  title: ''
  type: Security
  url: https://learn.microsoft.com/en-us/azure/event-hubs/network-security
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/json-schema/azure-event-hubs-namespace.json
  title: ''
  type: JSONSchema
  url: json-schema/azure-event-hubs-namespace.json
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/json-schema/azure-event-hubs-eventhub.json
  title: ''
  type: JSONSchema
  url: json-schema/azure-event-hubs-eventhub.json
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/json-schema/azure-event-hubs-consumer-group.json
  title: ''
  type: JSONSchema
  url: json-schema/azure-event-hubs-consumer-group.json
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/json-schema/azure-event-hubs-event-data.json
  title: ''
  type: JSONSchema
  url: json-schema/azure-event-hubs-event-data.json
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/json-schema/azure-event-hubs-schema-group.json
  title: ''
  type: JSONSchema
  url: json-schema/azure-event-hubs-schema-group.json
- group: design
  href: https://artifacts.apis.io/microsoft-azure-event-hubs/json-ld/azure-event-hubs-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/azure-event-hubs-context.jsonld
created: '2024-01-01'
description: Azure Event Hubs is a big data streaming platform and event ingestion service that can receive and process millions of events per second. It provides a distributed stream processing platform with low latency and seamless integration with Azure data and analytics services.
finops:
- has_sources: true
  method: derived
  name: Azure Event Hubs Finops
  primary_unit: gb replicated
  service_category: ''
  slug: microsoft-azure-event-hubs-finops
  template: false
image: https://azure.microsoft.com/svghandler/event-hubs/
json_schemas:
- name: Azure Event Hubs Consumer Group
  property_count: 6
  slug: azure-event-hubs-consumer-group
- name: Azure Event Hubs Event Data
  property_count: 3
  slug: azure-event-hubs-event-data
- name: Azure Event Hub
  property_count: 6
  slug: azure-event-hubs-eventhub
- name: Azure Event Hubs Namespace
  property_count: 9
  slug: azure-event-hubs-namespace
- name: Azure Event Hubs Schema Group
  property_count: 5
  slug: azure-event-hubs-schema-group
- name: AccessKeys
  property_count: 7
  slug: microsoft-azure-event-hubs-access-keys
- name: ApplicationGroupListResult
  property_count: 2
  slug: microsoft-azure-event-hubs-application-group-list-result
- name: ApplicationGroup
  property_count: 2
  slug: microsoft-azure-event-hubs-application-group
- name: ArmDisasterRecoveryListResult
  property_count: 2
  slug: microsoft-azure-event-hubs-arm-disaster-recovery-list-result
- name: ArmDisasterRecovery
  property_count: 5
  slug: microsoft-azure-event-hubs-arm-disaster-recovery
- name: AuthorizationRuleListResult
  property_count: 2
  slug: microsoft-azure-event-hubs-authorization-rule-list-result
- name: AuthorizationRule
  property_count: 5
  slug: microsoft-azure-event-hubs-authorization-rule
- name: AvailableClustersList
  property_count: 1
  slug: microsoft-azure-event-hubs-available-clusters-list
- name: BatchEventPayload
  property_count: 0
  slug: microsoft-azure-event-hubs-batch-event-payload
- name: CheckNameAvailabilityParameter
  property_count: 1
  slug: microsoft-azure-event-hubs-check-name-availability-parameter
- name: CheckNameAvailabilityResult
  property_count: 3
  slug: microsoft-azure-event-hubs-check-name-availability-result
- name: ClusterListResult
  property_count: 2
  slug: microsoft-azure-event-hubs-cluster-list-result
- name: ClusterQuotaConfigurationProperties
  property_count: 1
  slug: microsoft-azure-event-hubs-cluster-quota-configuration-properties
- name: Cluster
  property_count: 4
  slug: microsoft-azure-event-hubs-cluster
- name: ConsumerGroupListResult
  property_count: 2
  slug: microsoft-azure-event-hubs-consumer-group-list-result
- name: ConsumerGroup
  property_count: 6
  slug: microsoft-azure-event-hubs-consumer-group
- name: EHNamespaceIdListResult
  property_count: 1
  slug: microsoft-azure-event-hubs-ehnamespace-id-list-result
- name: EHNamespaceListResult
  property_count: 2
  slug: microsoft-azure-event-hubs-ehnamespace-list-result
- name: EHNamespace
  property_count: 9
  slug: microsoft-azure-event-hubs-ehnamespace
- name: EventBody
  property_count: 0
  slug: microsoft-azure-event-hubs-event-body
- name: EventHubListResult
  property_count: 2
  slug: microsoft-azure-event-hubs-event-hub-list-result
- name: Eventhub
  property_count: 6
  slug: microsoft-azure-event-hubs-eventhub
- name: NetworkRuleSet
  property_count: 5
  slug: microsoft-azure-event-hubs-network-rule-set
- name: NetworkSecurityPerimeterConfigurationList
  property_count: 1
  slug: microsoft-azure-event-hubs-network-security-perimeter-configuration-list
- name: NetworkSecurityPerimeterConfiguration
  property_count: 2
  slug: microsoft-azure-event-hubs-network-security-perimeter-configuration
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-event-hubs-operation-list-result
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: microsoft-azure-event-hubs-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 2
  slug: microsoft-azure-event-hubs-private-endpoint-connection
- name: RegenerateAccessKeyParameters
  property_count: 2
  slug: microsoft-azure-event-hubs-regenerate-access-key-parameters
- name: SchemaGroupListResult
  property_count: 2
  slug: microsoft-azure-event-hubs-schema-group-list-result
- name: SchemaGroup
  property_count: 5
  slug: microsoft-azure-event-hubs-schema-group
jsonld:
- class_count: 0
  name: Azure Event Hubs Context
  property_count: 15
  slug: azure-event-hubs-context
- class_count: 32
  name: Microsoft Azure Event Hubs Context
  property_count: 60
  slug: microsoft-azure-event-hubs-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 9 tools listed.
  name: Azure MCP Server - Event Hubs tools
  slug: azure-mcp-server---event-hubs-tools
modified: '2026-05-19'
name: Azure Event Hubs
nav: Providers
network: true
overview: 'Azure Event Hubs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Messaging API, Operations API, Arm Disaster Recoveries API, and 13 more. Tagged areas include Big Data, Event Streaming, IoT, Message Ingestion, and Real-Time Processing.


  The Azure Event Hubs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 3 Spectral governance rulesets.


  Azure Event Hubs'' developer surface includes CLI, changelog, authentication, developer portal, getting-started guide, pricing, code examples, and 60 more developer resources.'
plans:
- name: Azure Event Hubs Plans Pricing
  plan_count: 7
  slug: microsoft-azure-event-hubs-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 7
  name: Azure Event Hubs Rate Limits
  slug: microsoft-azure-event-hubs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Azure Event Hubs — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 7
  slug: microsoft-azure-event-hubs-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Azure Event Hubs — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-azure-event-hubs-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Azure Event Hubs API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 6
  slug: microsoft-azure-event-hubs-rules
scopes:
- name: Azure Event Hubs Scopes
  scope_count: 1
  slug: microsoft-azure-event-hubs-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.57
  coverage:
    artifact_dirs: 44
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 77.3
    discoverability: 71.7
    operational_transparency: 57.1
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-event-hubs/microsoft-azure-event-hubs-2026-06-20T185412.png
security:
- kind: authentication
  name: Azure Event Hubs Authentication
  slug: microsoft-azure-event-hubs-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Azure Event Hubs Domain Security
  slug: microsoft-azure-event-hubs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 8
skills:
- name: azure-event-hubs-configure-disaster-recovery-pairing
  slug: microsoft-azure-event-hubs-configure-disaster-recovery-pairing
  url: https://artifacts.apis.io/microsoft-azure-event-hubs/skills/microsoft-azure-event-hubs-configure-disaster-recovery-pairing.md
- name: azure-event-hubs-configure-event-hub-capture
  slug: microsoft-azure-event-hubs-configure-event-hub-capture
  url: https://artifacts.apis.io/microsoft-azure-event-hubs/skills/microsoft-azure-event-hubs-configure-event-hub-capture.md
- name: azure-event-hubs-create-event-hub-with-consumer-group
  slug: microsoft-azure-event-hubs-create-event-hub-with-consumer-group
  url: https://artifacts.apis.io/microsoft-azure-event-hubs/skills/microsoft-azure-event-hubs-create-event-hub-with-consumer-group.md
- name: azure-event-hubs-lock-down-namespace-network
  slug: microsoft-azure-event-hubs-lock-down-namespace-network
  url: https://artifacts.apis.io/microsoft-azure-event-hubs/skills/microsoft-azure-event-hubs-lock-down-namespace-network.md
- name: azure-event-hubs-provision-authorization-rule-and-keys
  slug: microsoft-azure-event-hubs-provision-authorization-rule-and-keys
  url: https://artifacts.apis.io/microsoft-azure-event-hubs/skills/microsoft-azure-event-hubs-provision-authorization-rule-and-keys.md
- name: azure-event-hubs-provision-namespace-with-event-hub
  slug: microsoft-azure-event-hubs-provision-namespace-with-event-hub
  url: https://artifacts.apis.io/microsoft-azure-event-hubs/skills/microsoft-azure-event-hubs-provision-namespace-with-event-hub.md
- name: azure-event-hubs-register-schema-group
  slug: microsoft-azure-event-hubs-register-schema-group
  url: https://artifacts.apis.io/microsoft-azure-event-hubs/skills/microsoft-azure-event-hubs-register-schema-group.md
- name: azure-event-hubs-rotate-namespace-keys
  slug: microsoft-azure-event-hubs-rotate-namespace-keys
  url: https://artifacts.apis.io/microsoft-azure-event-hubs/skills/microsoft-azure-event-hubs-rotate-namespace-keys.md
slug: microsoft-azure-event-hubs
tags:
- Big Data
- Event Streaming
- IoT
- Message Ingestion
- Real-Time Processing
- Real-Time
website: https://azure.microsoft.com/en-us/services/event-hubs/
---
