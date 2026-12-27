---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 611
  human_in_the_loop: 2
  name: Microsoft Azure Integration Services Agentic Access
  operation_count: 1271
  slug: microsoft-azure-integration-services-agentic-access
  summary_line: 1271 operations · 611 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ArmDisasterRecoveries API from Microsoft Azure Integration Services — 4 operation(s) for armdisasterrecoveries.
  name: Microsoft Azure Integration Services Arm Disaster Recoveries API
  phrasing_intents:
  - id: DisasterRecoveryConfigs_List
    intent: List Service Bus disaster recovery configs
    question: Which disaster recovery aliases are configured for my Service Bus namespace?
  - id: DisasterRecoveryConfigs_Get
    intent: Get a Service Bus disaster recovery config
    question: What are the details of one disaster recovery alias?
  - id: DisasterRecoveryConfigs_CreateOrUpdate
    intent: Create or update a Service Bus disaster recovery config
    question: How do I set up disaster recovery from my primary Service Bus namespace to a secondary?
  - id: DisasterRecoveryConfigs_Delete
    intent: Delete a Service Bus disaster recovery config
    question: Can I remove a disaster recovery alias from my namespace?
  - id: DisasterRecoveryConfigs_BreakPairing
    intent: Break disaster recovery pairing
    question: How do I stop replicating changes from my primary to secondary Service Bus namespace?
  - id: DisasterRecoveryConfigs_FailOver
    intent: Fail over to the secondary Service Bus namespace
    question: Can I switch my Service Bus namespace to the secondary in a disaster?
  phrasing_ops: 6
  slug: microsoft-azure-integration-services-armdisasterrecoveries-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CaCertificates API from Microsoft Azure Integration Services — 2 operation(s) for cacertificates.
  name: Microsoft Azure Integration Services Ca Certificates API
  phrasing_intents:
  - id: CaCertificates_Get
    intent: Get an Event Grid CA certificate
    question: What are the properties of a CA certificate on my Event Grid namespace?
  - id: CaCertificates_CreateOrUpdate
    intent: Create or update a CA certificate
    question: How do I add a trusted CA certificate to an Event Grid namespace?
  - id: CaCertificates_Delete
    intent: Delete a CA certificate
    question: How do I remove a trusted CA certificate from an Event Grid namespace?
  - id: CaCertificates_ListByNamespace
    intent: List CA certificates on a namespace
    question: Which CA certificates are trusted on my Event Grid namespace?
  phrasing_ops: 4
  slug: microsoft-azure-integration-services-cacertificates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Channels API from Microsoft Azure Integration Services — 3 operation(s) for channels.
  name: Microsoft Azure Integration Services Channels API
  phrasing_intents:
  - id: Channels_Get
    intent: Get a partner destination channel
    question: What are the properties of a partner destination channel?
  - id: Channels_CreateOrUpdate
    intent: Create or update a partner destination channel
    question: How do I create a new partner destination channel?
  - id: Channels_Delete
    intent: Delete a partner destination channel
    question: How do I delete a partner destination channel?
  - id: Channels_Update
    intent: Update a partner destination channel
    question: Can I change the properties of an existing partner channel?
  - id: Channels_ListByPartnerNamespace
    intent: List partner destination channels
    question: Which partner destination channels exist in my namespace?
  - id: Channels_GetFullUrl
    intent: Get the full URL of a partner destination channel
    question: What is the full endpoint URL of a partner destination channel?
  phrasing_ops: 6
  slug: microsoft-azure-integration-services-channels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ClientGroups API from Microsoft Azure Integration Services — 2 operation(s) for clientgroups.
  name: Microsoft Azure Integration Services Client Groups API
  phrasing_intents:
  - id: ClientGroups_Get
    intent: Get an Event Grid client group
    question: How do I view the properties of one client group in an Event Grid namespace?
  - id: ClientGroups_CreateOrUpdate
    intent: Create or update an Event Grid client group
    question: How do I create a new client group for Event Grid clients?
  - id: ClientGroups_Delete
    intent: Delete an Event Grid client group
    question: How do I delete a client group from an Event Grid namespace?
  - id: ClientGroups_ListByNamespace
    intent: List client groups in an Event Grid namespace
    question: Which client groups exist under my Event Grid namespace?
  phrasing_ops: 4
  slug: microsoft-azure-integration-services-clientgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Clients API from Microsoft Azure Integration Services — 2 operation(s) for clients.
  name: Microsoft Azure Integration Services Clients API
  phrasing_intents:
  - id: Clients_Get
    intent: Get an Event Grid client
    question: What are the properties of an Event Grid client in my namespace?
  - id: Clients_CreateOrUpdate
    intent: Create or update an Event Grid client
    question: How do I create a new Event Grid client in a namespace?
  - id: Clients_Delete
    intent: Delete an Event Grid client
    question: How do I delete an Event Grid client from a namespace?
  - id: Clients_ListByNamespace
    intent: List Event Grid clients in a namespace
    question: Which Event Grid clients exist in my namespace?
  phrasing_ops: 4
  slug: microsoft-azure-integration-services-clients-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DisasterRecoveryConfigs API from Microsoft Azure Integration Services — 3 operation(s) for disasterrecoveryconfigs.
  name: Microsoft Azure Integration Services Disaster Recovery Configs API
  phrasing_intents:
  - id: DisasterRecoveryConfigs_ListAuthorizationRules
    intent: List authorization rules of a DR alias
    question: Which authorization rules exist on a Service Bus disaster recovery alias?
  - id: DisasterRecoveryConfigs_GetAuthorizationRule
    intent: Get one authorization rule of a DR alias
    question: What permissions does a specific SAS rule on a DR alias grant?
  - id: DisasterRecoveryConfigs_ListKeys
    intent: Get connection strings for a DR alias rule
    question: How do I get the primary and secondary connection strings for a DR alias?
  phrasing_ops: 3
  slug: microsoft-azure-integration-services-disasterrecoveryconfigs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Domains API from Microsoft Azure Integration Services — 5 operation(s) for domains.
  name: Microsoft Azure Integration Services Domains API
  phrasing_intents:
  - id: Domains_Get
    intent: Get an Event Grid domain
    question: What are the properties of an Event Grid domain?
  - id: Domains_CreateOrUpdate
    intent: Create or update an Event Grid domain
    question: How do I create a new Event Grid domain?
  - id: Domains_Delete
    intent: Delete an Event Grid domain
    question: How do I delete an Event Grid domain?
  - id: Domains_Update
    intent: Update an Event Grid domain
    question: How do I change the tags on an existing domain?
  - id: Domains_ListBySubscription
    intent: List Event Grid domains in a subscription
    question: Which Event Grid domains exist across my subscription?
  - id: Domains_ListByResourceGroup
    intent: List Event Grid domains in a resource group
    question: What domains are in one resource group?
  - id: Domains_ListSharedAccessKeys
    intent: List keys for a domain
    question: What are the two publish keys for an Event Grid domain?
  - id: Domains_RegenerateKey
    intent: Regenerate a domain's shared access key
    question: How do I rotate the publish key of an Event Grid domain?
  phrasing_ops: 8
  slug: microsoft-azure-integration-services-domains-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DomainTopics API from Microsoft Azure Integration Services — 2 operation(s) for domaintopics.
  name: Microsoft Azure Integration Services Domain Topics API
  phrasing_intents:
  - id: DomainTopics_Get
    intent: Get a domain topic
    question: What are the properties of a topic in an Event Grid domain?
  - id: DomainTopics_CreateOrUpdate
    intent: Create or update a domain topic
    question: How do I create a new topic in an Event Grid domain?
  - id: DomainTopics_Delete
    intent: Delete a domain topic
    question: How do I delete a topic from an Event Grid domain?
  - id: DomainTopics_ListByDomain
    intent: List topics in a domain
    question: Which topics exist in my Event Grid domain?
  phrasing_ops: 4
  slug: microsoft-azure-integration-services-domaintopics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MigrationConfigs API from Microsoft Azure Integration Services — 4 operation(s) for migrationconfigs.
  name: Microsoft Azure Integration Services Migration Configs API
  phrasing_intents:
  - id: MigrationConfigs_List
    intent: List migration configurations for a namespace
    question: Which migration configurations exist for a Service Bus namespace?
  - id: MigrationConfigs_Get
    intent: Get a migration configuration
    question: What are the settings of a specific migration configuration?
  - id: MigrationConfigs_CreateAndStartMigration
    intent: Create and start a migration configuration
    question: How do I start migrating entities from a standard to a premium namespace?
  - id: MigrationConfigs_Delete
    intent: Delete a migration configuration
    question: Can I remove a migration configuration I no longer need?
  - id: MigrationConfigs_Revert
    intent: Revert a migration
    question: Can I undo a migration and go back to the standard namespace?
  - id: MigrationConfigs_CompleteMigration
    intent: Complete a migration and point to the premium namespace
    question: How do I finish a migration and point connection strings at the premium namespace?
  phrasing_ops: 6
  slug: microsoft-azure-integration-services-migrationconfigs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Namespaces AuthorizationRule API from Microsoft Azure Integration Services — 4 operation(s) for namespaces authorizationrule.
  name: Microsoft Azure Integration Services Namespaces AuthorizationRule API
  phrasing_intents:
  - id: Namespaces_ListAuthorizationRules
    intent: List authorization rules on a namespace
    question: Which authorization rules exist on my Service Bus namespace?
  - id: Namespaces_GetAuthorizationRule
    intent: Get an authorization rule on a namespace
    question: What permissions does one authorization rule on my namespace grant?
  - id: Namespaces_CreateOrUpdateAuthorizationRule
    intent: Create or update an authorization rule on a namespace
    question: How do I create a new shared access policy on a namespace?
  - id: Namespaces_DeleteAuthorizationRule
    intent: Delete an authorization rule from a namespace
    question: How do I remove a shared access policy from my namespace?
  - id: Namespaces_ListKeys
    intent: Get connection strings for a namespace rule
    question: What are the primary and secondary connection strings for my namespace?
  - id: Namespaces_RegenerateKeys
    intent: Regenerate a namespace rule's connection string
    question: How do I rotate the primary connection string of a namespace rule?
  phrasing_ops: 6
  slug: microsoft-azure-integration-services-namespaces-authorizationrule-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NamespaceTopics API from Microsoft Azure Integration Services — 4 operation(s) for namespacetopics.
  name: Microsoft Azure Integration Services Namespace Topics API
  phrasing_intents:
  - id: NamespaceTopics_Get
    intent: Get an Event Grid namespace topic
    question: What are the properties of an Event Grid namespace topic?
  - id: NamespaceTopics_CreateOrUpdate
    intent: Create an Event Grid namespace topic
    question: How do I create a new namespace topic in Event Grid?
  - id: NamespaceTopics_Delete
    intent: Delete an Event Grid namespace topic
    question: How do I delete a namespace topic?
  - id: NamespaceTopics_Update
    intent: Update an Event Grid namespace topic
    question: How do I change the properties of an existing namespace topic?
  - id: NamespaceTopics_ListByNamespace
    intent: List namespace topics in a namespace
    question: Which namespace topics exist in my Event Grid namespace?
  - id: NamespaceTopics_ListSharedAccessKeys
    intent: List publish keys for a namespace topic
    question: What keys do I use to publish to a namespace topic?
  - id: NamespaceTopics_RegenerateKey
    intent: Regenerate a namespace topic key
    question: How do I rotate the publish key of an Event Grid topic?
  phrasing_ops: 7
  slug: microsoft-azure-integration-services-namespacetopics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterConfigurations API from Microsoft Azure Integration Services — 3 operation(s) for networksecurityperimeterconfigurations.
  name: Microsoft Azure Integration Services Network Security Perimeter Configurations API
  phrasing_intents:
  - id: NetworkSecurityPerimeterConfiguration_List
    intent: List network security perimeter configurations
    question: Which network security perimeter configurations exist for my Service Bus namespace?
  - id: NetworkSecurityPerimeterConfigurations_GetResourceAssociationName
    intent: Get a network security perimeter configuration
    question: What does a specific network security perimeter configuration contain?
  - id: NetworkSecurityPerimeterConfigurations_Reconcile
    intent: Refresh a network security perimeter configuration
    question: Can I refresh the information about a network security perimeter configuration?
  phrasing_ops: 3
  slug: microsoft-azure-integration-services-networksecurityperimeterconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PartnerNamespaces API from Microsoft Azure Integration Services — 5 operation(s) for partnernamespaces.
  name: Microsoft Azure Integration Services Partner Namespaces API
  phrasing_intents:
  - id: PartnerNamespaces_Get
    intent: Get a partner namespace
    question: What are the properties of a partner namespace?
  - id: PartnerNamespaces_CreateOrUpdate
    intent: Create a partner namespace
    question: How do I create a partner namespace for my partner?
  - id: PartnerNamespaces_Delete
    intent: Delete a partner namespace
    question: How do I delete a partner namespace?
  - id: PartnerNamespaces_Update
    intent: Update a partner namespace
    question: Can I change the tags on a partner namespace?
  - id: PartnerNamespaces_ListBySubscription
    intent: List partner namespaces in a subscription
    question: Which partner namespaces exist across my subscription?
  - id: PartnerNamespaces_ListByResourceGroup
    intent: List partner namespaces in a resource group
    question: What partner namespaces are in one resource group?
  - id: PartnerNamespaces_ListSharedAccessKeys
    intent: List keys for a partner namespace
    question: What keys do I need to publish to a partner namespace?
  - id: PartnerNamespaces_RegenerateKey
    intent: Regenerate a key for a partner namespace
    question: How do I rotate the key on a partner namespace?
  phrasing_ops: 8
  slug: microsoft-azure-integration-services-partnernamespaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PartnerRegistrations API from Microsoft Azure Integration Services — 3 operation(s) for partnerregistrations.
  name: Microsoft Azure Integration Services Partner Registrations API
  phrasing_intents:
  - id: PartnerRegistrations_Get
    intent: Get an Event Grid partner registration
    question: How do I look up an Event Grid partner registration by name?
  - id: PartnerRegistrations_CreateOrUpdate
    intent: Create or update an Event Grid partner registration
    question: How do I register my partner with Event Grid?
  - id: PartnerRegistrations_Delete
    intent: Delete an Event Grid partner registration
    question: How do I remove a partner registration from Event Grid?
  - id: PartnerRegistrations_Update
    intent: Update tags on an Event Grid partner registration
    question: Can I change the tags on an existing partner registration?
  - id: PartnerRegistrations_ListBySubscription
    intent: List Event Grid partner registrations in a subscription
    question: Which partner registrations exist across my whole subscription?
  - id: PartnerRegistrations_ListByResourceGroup
    intent: List Event Grid partner registrations in a resource group
    question: Which partner registrations are set up in my Event Grid resource group?
  phrasing_ops: 6
  slug: microsoft-azure-integration-services-partnerregistrations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PartnerTopics API from Microsoft Azure Integration Services — 5 operation(s) for partnertopics.
  name: Microsoft Azure Integration Services Partner Topics API
  phrasing_intents:
  - id: PartnerTopics_Get
    intent: Get a partner topic
    question: What are the properties of a partner topic I created for Event Grid?
  - id: PartnerTopics_CreateOrUpdate
    intent: Create a partner topic
    question: How do I create a partner topic for my Event Grid partner?
  - id: PartnerTopics_Delete
    intent: Delete a partner topic
    question: How do I delete a partner topic I no longer use?
  - id: PartnerTopics_Update
    intent: Update a partner topic
    question: Can I change the tags on an existing partner topic?
  - id: PartnerTopics_ListBySubscription
    intent: List partner topics in a subscription
    question: Which partner topics exist across my whole subscription?
  - id: PartnerTopics_ListByResourceGroup
    intent: List partner topics in a resource group
    question: What partner topics are in one resource group?
  - id: PartnerTopics_Activate
    intent: Activate a partner topic
    question: How do I activate a partner topic after creating it?
  - id: PartnerTopics_Deactivate
    intent: Deactivate a partner topic
    question: How do I deactivate a partner topic?
  phrasing_ops: 8
  slug: microsoft-azure-integration-services-partnertopics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PermissionBindings API from Microsoft Azure Integration Services — 2 operation(s) for permissionbindings.
  name: Microsoft Azure Integration Services Permission Bindings API
  phrasing_intents:
  - id: PermissionBindings_Get
    intent: Get an Event Grid permission binding
    question: What role and scope does a given permission binding grant?
  - id: PermissionBindings_CreateOrUpdate
    intent: Create or update an Event Grid permission binding
    question: How do I grant a principal access to an Event Grid namespace through a permission binding?
  - id: PermissionBindings_Delete
    intent: Delete an Event Grid permission binding
    question: How do I revoke a principal's access to an Event Grid namespace?
  - id: PermissionBindings_ListByNamespace
    intent: List permission bindings in an Event Grid namespace
    question: Which principals have permission bindings on my Event Grid namespace?
  phrasing_ops: 4
  slug: microsoft-azure-integration-services-permissionbindings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Microsoft Azure Integration Services — 2 operation(s) for privatelinkresources.
  name: Microsoft Azure Integration Services Private Link Resources API
  phrasing_intents:
  - id: PrivateLinkResources_Get
    intent: Get a private link resource
    question: What properties does a private link resource on my Event Grid topic have?
  - id: PrivateLinkResources_ListByResource
    intent: List private link resources on a topic, domain or namespace
    question: Which private link resources exist on my Event Grid domain?
  phrasing_ops: 2
  slug: microsoft-azure-integration-services-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Queues API from Microsoft Azure Integration Services — 6 operation(s) for queues.
  name: Microsoft Azure Integration Services Queues API
  phrasing_intents:
  - id: Queues_ListByNamespace
    intent: List queues in a Service Bus namespace
    question: Which queues exist in my Service Bus namespace?
  - id: Queues_Get
    intent: Get a Service Bus queue
    question: What are the settings of one Service Bus queue?
  - id: Queues_CreateOrUpdate
    intent: Create or update a Service Bus queue
    question: How do I create a new Service Bus queue?
  - id: Queues_Delete
    intent: Delete a Service Bus queue
    question: How do I delete a queue from a Service Bus namespace?
  - id: Queues_ListAuthorizationRules
    intent: List authorization rules on a queue
    question: Which authorization rules are set on a Service Bus queue?
  - id: Queues_GetAuthorizationRule
    intent: Get an authorization rule on a queue
    question: What permissions does one authorization rule on a queue grant?
  - id: Queues_CreateOrUpdateAuthorizationRule
    intent: Create or update a queue authorization rule
    question: How do I add a new access rule to a Service Bus queue?
  - id: Queues_DeleteAuthorizationRule
    intent: Delete a queue authorization rule
    question: How do I remove an access rule from a Service Bus queue?
  phrasing_ops: 10
  slug: microsoft-azure-integration-services-queues-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Rules API from Microsoft Azure Integration Services — 2 operation(s) for rules.
  name: Microsoft Azure Integration Services Rules API
  phrasing_intents:
  - id: Rules_ListBySubscriptions
    intent: List a topic subscription's rules
    question: What rules are set up on a Service Bus topic subscription?
  - id: Rules_Get
    intent: Get a topic subscription rule
    question: How do I read the filter and action of one rule on a subscription?
  - id: Rules_CreateOrUpdate
    intent: Create or update a topic subscription rule
    question: How do I add a new filter rule to a Service Bus subscription?
  - id: Rules_Delete
    intent: Delete a topic subscription rule
    question: How do I remove a rule from a Service Bus subscription?
  phrasing_ops: 4
  slug: microsoft-azure-integration-services-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Microsoft Azure Integration Services — 3 operation(s) for subscriptions.
  name: Microsoft Azure Integration Services Subscriptions API
  phrasing_intents:
  - id: Namespaces_CheckNameAvailability
    intent: Check if a Service Bus namespace name is available
    question: Is a Service Bus namespace name still free to use?
  - id: Subscriptions_ListByTopic
    intent: List subscriptions on a Service Bus topic
    question: Which subscriptions exist on a Service Bus topic?
  - id: Subscriptions_Get
    intent: Get a Service Bus topic subscription
    question: What are the settings of one subscription on a Service Bus topic?
  - id: Subscriptions_CreateOrUpdate
    intent: Create or update a Service Bus topic subscription
    question: How do I create a new subscription on a Service Bus topic?
  - id: Subscriptions_Delete
    intent: Delete a Service Bus topic subscription
    question: How do I remove a subscription from a Service Bus topic?
  phrasing_ops: 5
  slug: microsoft-azure-integration-services-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SystemTopics API from Microsoft Azure Integration Services — 3 operation(s) for systemtopics.
  name: Microsoft Azure Integration Services System Topics API
  phrasing_intents:
  - id: SystemTopics_Get
    intent: Get a system topic
    question: What are the properties of an Event Grid system topic?
  - id: SystemTopics_CreateOrUpdate
    intent: Create a system topic
    question: How do I create a new Event Grid system topic?
  - id: SystemTopics_Delete
    intent: Delete a system topic
    question: How do I delete an Event Grid system topic?
  - id: SystemTopics_Update
    intent: Update a system topic
    question: Can I change the tags on an existing system topic?
  - id: SystemTopics_ListBySubscription
    intent: List system topics in a subscription
    question: Which Event Grid system topics exist across my whole subscription?
  - id: SystemTopics_ListByResourceGroup
    intent: List system topics in a resource group
    question: What system topics are in one resource group?
  phrasing_ops: 6
  slug: microsoft-azure-integration-services-systemtopics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TopicSpaces API from Microsoft Azure Integration Services — 2 operation(s) for topicspaces.
  name: Microsoft Azure Integration Services Topic Spaces API
  phrasing_intents:
  - id: TopicSpaces_Get
    intent: Get an Event Grid topic space
    question: What are the properties of a topic space in my Event Grid namespace?
  - id: TopicSpaces_CreateOrUpdate
    intent: Create or update an Event Grid topic space
    question: How do I create a new topic space for organizing my Event Grid topics?
  - id: TopicSpaces_Delete
    intent: Delete an Event Grid topic space
    question: How do I delete a topic space I no longer use?
  - id: TopicSpaces_ListByNamespace
    intent: List topic spaces in an Event Grid namespace
    question: Which topic spaces exist in my Event Grid namespace?
  phrasing_ops: 4
  slug: microsoft-azure-integration-services-topicspaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TopicTypes API from Microsoft Azure Integration Services — 3 operation(s) for topictypes.
  name: Microsoft Azure Integration Services Topic Types API
  phrasing_intents:
  - id: TopicTypes_List
    intent: List Event Grid topic types
    question: Which topic types are registered in Event Grid?
  - id: TopicTypes_Get
    intent: Get an Event Grid topic type
    question: What information is available about a specific topic type?
  - id: TopicTypes_ListEventTypes
    intent: List event types for a topic type
    question: Which event types can a given topic type emit?
  phrasing_ops: 3
  slug: microsoft-azure-integration-services-topictypes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VerifiedPartners API from Microsoft Azure Integration Services — 2 operation(s) for verifiedpartners.
  name: Microsoft Azure Integration Services Verified Partners API
  phrasing_intents:
  - id: VerifiedPartners_Get
    intent: Get a verified partner
    question: What properties does a verified partner have?
  - id: VerifiedPartners_List
    intent: List verified partners
    question: Which partners are verified for Event Grid?
  phrasing_ops: 2
  slug: microsoft-azure-integration-services-verifiedpartners-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Event Subscriptions API from Microsoft Azure Integration Services — 37 operation(s) for event subscriptions.
  name: Microsoft Azure Integration Services Event Subscriptions API
  phrasing_intents:
  - id: TopicEventSubscriptions_GetDeliveryAttributes
    intent: Get delivery attributes for a topic event subscription
    question: Which endpoints and retry settings does a topic event subscription use?
  - id: DomainEventSubscriptions_GetDeliveryAttributes
    intent: Get delivery attributes for a domain event subscription
    question: What delivery settings does a domain event subscription have?
  - id: NamespaceTopicEventSubscriptions_Get
    intent: Get a namespace topic event subscription
    question: How do I read the properties of an event subscription on a namespace topic?
  - id: NamespaceTopicEventSubscriptions_CreateOrUpdate
    intent: Create or update a namespace topic event subscription
    question: How do I create an event subscription on a namespace topic?
  - id: NamespaceTopicEventSubscriptions_Delete
    intent: Delete a namespace topic event subscription
    question: How do I delete an event subscription from a namespace topic?
  - id: NamespaceTopicEventSubscriptions_Update
    intent: Update a namespace topic's event subscription
    question: How do I change the delivery settings of an event subscription on a namespace topic?
  - id: NamespaceTopicEventSubscriptions_ListByNamespaceTopic
    intent: List namespace topic event subscriptions
    question: Which event subscriptions exist on a namespace topic?
  - id: NamespaceTopicEventSubscriptions_GetDeliveryAttributes
    intent: Get delivery attributes for a namespace topic subscription
    question: What delivery settings does a namespace topic subscription use?
  phrasing_ops: 58
  slug: microsoft-azure-integration-services-event-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Namespaces API from Microsoft Azure Integration Services — 14 operation(s) for namespaces.
  name: Microsoft Azure Integration Services Namespaces API
  phrasing_intents:
  - id: Namespaces_Get
    intent: Get an Event Grid namespace
    question: What are the settings of an Event Grid namespace I created?
  - id: Namespaces_CreateOrUpdate
    intent: Create or update an Event Grid namespace
    question: How do I create a new Event Grid namespace?
  - id: Namespaces_Delete
    intent: Delete an Event Grid namespace
    question: How do I delete an Event Grid namespace I no longer need?
  - id: Namespaces_Update
    intent: Update an Event Grid namespace
    question: How do I change the tags on an Event Grid namespace?
  - id: Namespaces_ListBySubscription
    intent: List Event Grid namespaces in a subscription
    question: Which Event Grid namespaces exist across my subscription?
  - id: Namespaces_ListByResourceGroup
    intent: List Event Grid namespaces in a resource group
    question: What Event Grid namespaces exist in one resource group?
  - id: Namespaces_ListSharedAccessKeys
    intent: List the publish keys of an Event Grid namespace
    question: Where do I find the two keys used to publish to an Event Grid namespace?
  - id: Namespaces_RegenerateKey
    intent: Regenerate an Event Grid namespace key
    question: How do I rotate the primary or secondary key of an Event Grid namespace?
  phrasing_ops: 21
  slug: microsoft-azure-integration-services-namespaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Microsoft Azure Integration Services — 2 operation(s) for operations.
  name: Microsoft Azure Integration Services Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Event Grid provider operations
    question: Which operations does the Microsoft.EventGrid resource provider support?
  - id: Operations_List
    intent: List Service Bus provider operations
    question: Which operations does the Microsoft.ServiceBus resource provider support?
  phrasing_ops: 2
  slug: microsoft-azure-integration-services-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Partner Configurations API from Microsoft Azure Integration Services — 5 operation(s) for partner configurations.
  name: Microsoft Azure Integration Services Partner Configurations API
  phrasing_intents:
  - id: PartnerConfigurations_Get
    intent: Get the partner configuration
    question: What partner configuration is set up for my Event Grid namespace?
  - id: PartnerConfigurations_CreateOrUpdate
    intent: Create or update the partner configuration
    question: How do I set up a partner configuration for my Event Grid namespace?
  - id: PartnerConfigurations_Delete
    intent: Delete the partner configuration
    question: How do I remove the partner configuration from my Event Grid namespace?
  - id: PartnerConfigurations_Update
    intent: Update the partner configuration
    question: Can I change the partner configuration tags without recreating it?
  - id: PartnerConfigurations_ListByResourceGroup
    intent: List partner configurations in a resource group
    question: Which partner configurations exist in my resource group?
  - id: PartnerConfigurations_ListBySubscription
    intent: List partner configurations in a subscription
    question: What partner configurations are set up across my whole subscription?
  - id: PartnerConfigurations_AuthorizePartner
    intent: Authorize a partner for Event Grid
    question: How do I let a partner publish events to my Event Grid namespace?
  - id: PartnerConfigurations_UnauthorizePartner
    intent: Unauthorize a partner for Event Grid
    question: How do I stop a partner from publishing events to my namespace?
  phrasing_ops: 8
  slug: microsoft-azure-integration-services-partner-configurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Microsoft Azure Integration Services — 4 operation(s) for private endpoint connections.
  name: Microsoft Azure Integration Services Private Endpoint Connections API
  phrasing_intents:
  - id: PrivateEndpointConnections_Get
    intent: Get an Event Grid private endpoint connection
    question: How do I check the approval state of a private endpoint connection on an Event Grid topic?
  - id: PrivateEndpointConnections_Update
    intent: Update an Event Grid private endpoint connection
    question: How do I approve or reject a private endpoint connection on an Event Grid topic?
  - id: PrivateEndpointConnections_Delete
    intent: Delete an Event Grid private endpoint connection
    question: How do I remove a private endpoint connection from an Event Grid topic?
  - id: PrivateEndpointConnections_ListByResource
    intent: List private endpoint connections on an Event Grid resource
    question: Which private endpoint connections are attached to my Event Grid topic?
  - id: PrivateEndpointConnections_List
    intent: List private endpoint connections on a Service Bus namespace
    question: What private endpoint connections exist on my Service Bus namespace?
  - id: PrivateEndpointConnections_Get
    intent: Get a Service Bus private endpoint connection
    question: How do I check the approval state of a private endpoint connection on a Service Bus namespace?
  - id: PrivateEndpointConnections_CreateOrUpdate
    intent: Create or update a Service Bus private endpoint connection
    question: How do I approve a private endpoint connection on a Service Bus namespace?
  - id: PrivateEndpointConnections_Delete
    intent: Delete a Service Bus private endpoint connection
    question: How do I remove a private endpoint connection from a Service Bus namespace?
  phrasing_ops: 8
  slug: microsoft-azure-integration-services-private-endpoint-connections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Topics API from Microsoft Azure Integration Services — 13 operation(s) for topics.
  name: Microsoft Azure Integration Services Topics API
  slug: microsoft-azure-integration-services-topics-api
artifact_total: 134
collections:
- collection_type: open
  name: Azure API Management REST Operations API
  slug: open-microsoft-azure-integration-services-operations-api
- collection_type: open
  name: Azure API Management REST Operations Services API
  slug: open-microsoft-azure-integration-services-services-api
- collection_type: open
  name: Azure API Management REST API
  slug: open-microsoft-azure-integration-services
common:
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-integration-services/well-known/microsoft-azure-integration-services-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-integration-services-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-integration-services/well-known/microsoft-azure-integration-services-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-integration-services-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-integration-services/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-integration-services/rules/microsoft-azure-integration-services-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-integration-services-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-integration-services/json-ld/microsoft-azure-integration-services-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-integration-services-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-integration-services/vocabulary/microsoft-azure-integration-services-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-integration-services-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-integration-services/data-model/microsoft-azure-integration-services-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-integration-services-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-integration-services/cli/microsoft-azure-integration-services-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-integration-services-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-integration-services/conventions/microsoft-azure-integration-services-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-integration-services-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-integration-services/conventions/microsoft-azure-integration-services-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-integration-services-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/lifecycle/policies/modern
- group: design
  href: https://artifacts.apis.io/microsoft-azure-integration-services/lifecycle/microsoft-azure-integration-services-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-integration-services-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-integration-services/errors/microsoft-azure-integration-services-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-integration-services-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-integration-services/conformance/microsoft-azure-integration-services-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-integration-services-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-integration-services/llms/microsoft-azure-integration-services-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-integration-services-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-integration-services/mcp/microsoft-azure-integration-services-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-integration-services-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-integration-services/mcp/microsoft-azure-integration-services-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-integration-services-mcp.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-integration-services/hosts/microsoft-azure-integration-services-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-integration-services-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-integration-services/vendors/microsoft-azure-integration-services-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-integration-services-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-integration-services/packages/microsoft-azure-integration-services-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-integration-services-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-integration-services/packages/microsoft-azure-integration-services-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-integration-services-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/azure/
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-integration-services/rate-limits/microsoft-azure-integration-services-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-integration-services-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-integration-services/finops/microsoft-azure-integration-services-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-integration-services-finops.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-integration-services/plans/microsoft-azure-integration-services-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-integration-services-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-integration-services/capabilities/microsoft-azure-integration-services-capability-edges.yml
  title: Microsoft Azure Integration Services Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-integration-services-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-integration-services/agentic-access/microsoft-azure-integration-services-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-integration-services-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-integration-services/security/microsoft-azure-integration-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-integration-services-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-integration-services/authentication/microsoft-azure-integration-services-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-integration-services-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-integration-services/scopes/microsoft-azure-integration-services-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-integration-services-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/category/integration
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/?product=integration
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azure/blog/integrationsonazureblog
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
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
  type: GitHubOrganization
  url: https://github.com/Azure
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@MicrosoftAzure
- group: operate
  title: ''
  type: Community
  url: https://techcommunity.microsoft.com/category/azure
- group: start
  title: ''
  type: Console
  url: https://portal.azure.com/
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-integration-services/deprecation/microsoft-azure-integration-services-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-azure-integration-services-deprecation-policy.yml
created: '2026-03-16'
description: Microsoft Azure Integration Services is a collection of cloud-based integration capabilities that connect applications, data, and processes across cloud and on-premises environments. It includes API Management, Logic Apps, Service Bus, Event Grid, and Event Hubs to enable enterprise integration, messaging, and event-driven architectures.
finops:
- has_sources: true
  method: derived
  name: Microsoft Azure Integration Services Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-integration-services-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-integration-services.png
json_schemas:
- name: AccessKeys
  property_count: 7
  slug: microsoft-azure-integration-services-access-keys
- name: ArmDisasterRecoveryListResult
  property_count: 2
  slug: microsoft-azure-integration-services-arm-disaster-recovery-list-result
- name: ArmDisasterRecovery
  property_count: 6
  slug: microsoft-azure-integration-services-arm-disaster-recovery
- name: CaCertificate
  property_count: 5
  slug: microsoft-azure-integration-services-ca-certificate
- name: CaCertificatesListResult
  property_count: 2
  slug: microsoft-azure-integration-services-ca-certificates-list-result
- name: Channel
  property_count: 5
  slug: microsoft-azure-integration-services-channel
- name: ChannelUpdateParameters
  property_count: 1
  slug: microsoft-azure-integration-services-channel-update-parameters
- name: ChannelsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-channels-list-result
- name: CheckNameAvailabilityResult
  property_count: 3
  slug: microsoft-azure-integration-services-check-name-availability-result
- name: CheckNameAvailability
  property_count: 1
  slug: microsoft-azure-integration-services-check-name-availability
- name: ClientGroup
  property_count: 5
  slug: microsoft-azure-integration-services-client-group
- name: ClientGroupsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-client-groups-list-result
- name: Client
  property_count: 5
  slug: microsoft-azure-integration-services-client
- name: ClientsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-clients-list-result
- name: CustomDomainOwnershipValidationResult
  property_count: 2
  slug: microsoft-azure-integration-services-custom-domain-ownership-validation-result
- name: DeliveryAttributeListResult
  property_count: 1
  slug: microsoft-azure-integration-services-delivery-attribute-list-result
- name: DomainRegenerateKeyRequest
  property_count: 1
  slug: microsoft-azure-integration-services-domain-regenerate-key-request
- name: Domain
  property_count: 8
  slug: microsoft-azure-integration-services-domain
- name: DomainSharedAccessKeys
  property_count: 2
  slug: microsoft-azure-integration-services-domain-shared-access-keys
- name: DomainTopic
  property_count: 5
  slug: microsoft-azure-integration-services-domain-topic
- name: DomainTopicsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-domain-topics-list-result
- name: DomainUpdateParameters
  property_count: 3
  slug: microsoft-azure-integration-services-domain-update-parameters
- name: DomainsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-domains-list-result
- name: EventSubscriptionFullUrl
  property_count: 1
  slug: microsoft-azure-integration-services-event-subscription-full-url
- name: EventSubscription
  property_count: 5
  slug: microsoft-azure-integration-services-event-subscription
- name: EventSubscriptionUpdateParameters
  property_count: 9
  slug: microsoft-azure-integration-services-event-subscription-update-parameters
- name: EventSubscriptionsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-event-subscriptions-list-result
- name: EventTypesListResult
  property_count: 1
  slug: microsoft-azure-integration-services-event-types-list-result
- name: ExtensionTopic
  property_count: 5
  slug: microsoft-azure-integration-services-extension-topic
- name: MigrationConfigListResult
  property_count: 2
  slug: microsoft-azure-integration-services-migration-config-list-result
- name: MigrationConfigProperties
  property_count: 6
  slug: microsoft-azure-integration-services-migration-config-properties
- name: NamespaceFailoverProperties
  property_count: 1
  slug: microsoft-azure-integration-services-namespace-failover-properties
- name: Namespace
  property_count: 9
  slug: microsoft-azure-integration-services-namespace
- name: NamespaceTopic
  property_count: 5
  slug: microsoft-azure-integration-services-namespace-topic
- name: NamespaceTopicUpdateParameters
  property_count: 1
  slug: microsoft-azure-integration-services-namespace-topic-update-parameters
- name: NamespaceTopicsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-namespace-topics-list-result
- name: NamespaceUpdateParameters
  property_count: 4
  slug: microsoft-azure-integration-services-namespace-update-parameters
- name: NetworkSecurityPerimeterConfigurationList
  property_count: 2
  slug: microsoft-azure-integration-services-network-security-perimeter-configuration-list
- name: NetworkSecurityPerimeterConfiguration
  property_count: 6
  slug: microsoft-azure-integration-services-network-security-perimeter-configuration
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-integration-services-operation-list-result
- name: OperationList
  property_count: 2
  slug: microsoft-azure-integration-services-operation-list
- name: OperationsListResult
  property_count: 1
  slug: microsoft-azure-integration-services-operations-list-result
- name: PartnerConfiguration
  property_count: 7
  slug: microsoft-azure-integration-services-partner-configuration
- name: PartnerConfigurationUpdateParameters
  property_count: 2
  slug: microsoft-azure-integration-services-partner-configuration-update-parameters
- name: PartnerConfigurationsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-partner-configurations-list-result
- name: PartnerNamespaceRegenerateKeyRequest
  property_count: 1
  slug: microsoft-azure-integration-services-partner-namespace-regenerate-key-request
- name: PartnerNamespace
  property_count: 7
  slug: microsoft-azure-integration-services-partner-namespace
- name: PartnerNamespaceSharedAccessKeys
  property_count: 2
  slug: microsoft-azure-integration-services-partner-namespace-shared-access-keys
- name: PartnerNamespaceUpdateParameters
  property_count: 2
  slug: microsoft-azure-integration-services-partner-namespace-update-parameters
- name: PartnerNamespacesListResult
  property_count: 2
  slug: microsoft-azure-integration-services-partner-namespaces-list-result
- name: PartnerRegistration
  property_count: 7
  slug: microsoft-azure-integration-services-partner-registration
- name: PartnerRegistrationUpdateParameters
  property_count: 1
  slug: microsoft-azure-integration-services-partner-registration-update-parameters
- name: PartnerRegistrationsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-partner-registrations-list-result
- name: Partner
  property_count: 3
  slug: microsoft-azure-integration-services-partner
- name: PartnerTopic
  property_count: 8
  slug: microsoft-azure-integration-services-partner-topic
- name: PartnerTopicUpdateParameters
  property_count: 2
  slug: microsoft-azure-integration-services-partner-topic-update-parameters
- name: PartnerTopicsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-partner-topics-list-result
- name: PermissionBinding
  property_count: 5
  slug: microsoft-azure-integration-services-permission-binding
- name: PermissionBindingsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-permission-bindings-list-result
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: microsoft-azure-integration-services-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 4
  slug: microsoft-azure-integration-services-private-endpoint-connection
- name: PrivateLinkResource
  property_count: 4
  slug: microsoft-azure-integration-services-private-link-resource
- name: PrivateLinkResourcesListResult
  property_count: 2
  slug: microsoft-azure-integration-services-private-link-resources-list-result
- name: RegenerateAccessKeyParameters
  property_count: 2
  slug: microsoft-azure-integration-services-regenerate-access-key-parameters
- name: RuleListResult
  property_count: 2
  slug: microsoft-azure-integration-services-rule-list-result
- name: Rule
  property_count: 6
  slug: microsoft-azure-integration-services-rule
- name: SBAuthorizationRuleListResult
  property_count: 2
  slug: microsoft-azure-integration-services-sbauthorization-rule-list-result
- name: SBAuthorizationRule
  property_count: 6
  slug: microsoft-azure-integration-services-sbauthorization-rule
- name: SBNamespace
  property_count: 8
  slug: microsoft-azure-integration-services-sbnamespace
- name: SBNamespaceUpdateParameters
  property_count: 8
  slug: microsoft-azure-integration-services-sbnamespace-update-parameters
- name: SBQueueListResult
  property_count: 2
  slug: microsoft-azure-integration-services-sbqueue-list-result
- name: SBQueue
  property_count: 6
  slug: microsoft-azure-integration-services-sbqueue
- name: SBSubscriptionListResult
  property_count: 2
  slug: microsoft-azure-integration-services-sbsubscription-list-result
- name: SBSubscription
  property_count: 6
  slug: microsoft-azure-integration-services-sbsubscription
- name: Subscription
  property_count: 5
  slug: microsoft-azure-integration-services-subscription
- name: SubscriptionsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-subscriptions-list-result
- name: SystemTopic
  property_count: 8
  slug: microsoft-azure-integration-services-system-topic
- name: SystemTopicUpdateParameters
  property_count: 2
  slug: microsoft-azure-integration-services-system-topic-update-parameters
- name: SystemTopicsListResult
  property_count: 2
  slug: microsoft-azure-integration-services-system-topics-list-result
- name: TopicRegenerateKeyRequest
  property_count: 1
  slug: microsoft-azure-integration-services-topic-regenerate-key-request
- name: Topic
  property_count: 8
  slug: microsoft-azure-integration-services-topic
- name: TopicSharedAccessKeys
  property_count: 2
  slug: microsoft-azure-integration-services-topic-shared-access-keys
- name: TopicSpace
  property_count: 5
  slug: microsoft-azure-integration-services-topic-space
- name: TopicTypeInfo
  property_count: 4
  slug: microsoft-azure-integration-services-topic-type-info
- name: TopicTypesListResult
  property_count: 1
  slug: microsoft-azure-integration-services-topic-types-list-result
- name: TopicUpdateParameters
  property_count: 3
  slug: microsoft-azure-integration-services-topic-update-parameters
- name: VerifiedPartner
  property_count: 5
  slug: microsoft-azure-integration-services-verified-partner
- name: VerifiedPartnersListResult
  property_count: 2
  slug: microsoft-azure-integration-services-verified-partners-list-result
jsonld:
- class_count: 5
  name: Microsoft Azure Integration Services Context
  property_count: 11
  slug: microsoft-azure-integration-services-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 14 tools listed.
  name: Azure MCP Server
  slug: azure-mcp-server
modified: '2026-09-16'
name: Microsoft Azure Integration Services
nav: Providers
network: true
overview: 'Microsoft Azure Integration Services publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Arm Disaster Recoveries API, Ca Certificates API, Channels API, and 27 more. Tagged areas include API Management, Enterprise, Event-Driven, Integration, and Messaging.


  The Microsoft Azure Integration Services catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Azure Integration Services'' developer surface includes changelog, getting-started guide, CLI, API reference, authentication, developer portal, documentation, and 42 more developer resources.'
plans:
- name: Microsoft Azure Integration Services Plans Pricing
  plan_count: 0
  slug: microsoft-azure-integration-services-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 7
  name: Microsoft Azure Integration Services Rate Limits
  slug: microsoft-azure-integration-services-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Microsoft Azure Integration Services API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 10
  slug: microsoft-azure-integration-services-rules
scopes:
- name: Microsoft Azure Integration Services Scopes
  scope_count: 1
  slug: microsoft-azure-integration-services-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 65.7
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
    base: 61.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.73
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 59.6
    developer_ergonomics: 90.1
    discoverability: 75.0
    operational_transparency: 83.3
  previous_composite: 65.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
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
screenshot: https://apis.io/screenshots/microsoft-azure-integration-services/microsoft-azure-integration-services-2026-06-20T185419.png
security:
- kind: authentication
  name: Microsoft Azure Integration Services Authentication
  slug: microsoft-azure-integration-services-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Azure Integration Services Domain Security
  slug: microsoft-azure-integration-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: provision-service-bus-queue
  slug: microsoft-azure-integration-services-provision-service-bus-queue
  url: https://artifacts.apis.io/microsoft-azure-integration-services/skills/microsoft-azure-integration-services-provision-service-bus-queue.md
- name: run-logic-app-trigger
  slug: microsoft-azure-integration-services-run-logic-app-trigger
  url: https://artifacts.apis.io/microsoft-azure-integration-services/skills/microsoft-azure-integration-services-run-logic-app-trigger.md
- name: subscribe-event-grid-topic
  slug: microsoft-azure-integration-services-subscribe-event-grid-topic
  url: https://artifacts.apis.io/microsoft-azure-integration-services/skills/microsoft-azure-integration-services-subscribe-event-grid-topic.md
slug: microsoft-azure-integration-services
tags:
- API Management
- Enterprise
- Event-Driven
- Integration
- Messaging
website: https://azure.microsoft.com/en-us/products/category/integration
---
