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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: Azure Service Bus Agentic Access
  operation_count: 75
  slug: azure-service-bus-agentic-access
  summary_line: 75 operations · 44 acting
api_count: 2
apis:
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: Service Bus namespace operations
  name: Azure Service Bus Namespaces API
  phrasing_intents:
  - id: Namespaces_List
    intent: List all Service Bus namespaces in a subscription
    question: Which Service Bus namespaces exist across my whole Azure subscription?
  - id: Namespaces_ListByResourceGroup
    intent: List namespaces in a resource group
    question: What Service Bus namespaces are in this particular resource group?
  - id: Namespaces_Get
    intent: Get details of a namespace
    question: How do I look up the configuration of one specific Service Bus namespace?
  - id: Namespaces_CreateOrUpdate
    intent: Create or update a Service Bus namespace
    question: How do I provision a new Service Bus namespace in a region?
  - id: Namespaces_Delete
    intent: Delete a Service Bus namespace
    question: How do I tear down a Service Bus namespace I no longer need?
  phrasing_ops: 5
  slug: azure-service-bus-namespaces-api
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: Service Bus queue operations
  name: Azure Service Bus Queues API
  phrasing_intents:
  - id: Queues_ListByNamespace
    intent: List the queues in a namespace
    question: Which queues are defined in my Service Bus namespace?
  - id: Queues_Get
    intent: Get a queue's description
    question: How do I check the settings of a single Service Bus queue?
  - id: Queues_CreateOrUpdate
    intent: Create or update a queue
    question: How do I add a new queue to a Service Bus namespace?
  - id: Queues_Delete
    intent: Delete a queue
    question: How do I remove a queue from a Service Bus namespace?
  phrasing_ops: 4
  slug: azure-service-bus-queues-api
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: Service Bus topic subscription operations
  name: Azure Service Bus Subscriptions API
  phrasing_intents:
  - id: Subscriptions_ListByTopic
    intent: List the subscriptions on a topic
    question: Which subscriptions are listening on my Service Bus topic?
  - id: Subscriptions_Get
    intent: Get a topic subscription's description
    question: How do I look up the settings of one subscription on a topic?
  - id: Subscriptions_CreateOrUpdate
    intent: Create or update a topic subscription
    question: How do I subscribe a new consumer to a Service Bus topic?
  - id: Subscriptions_Delete
    intent: Delete a topic subscription
    question: How do I stop a subscriber from receiving a topic's messages by removing its subscription?
  phrasing_ops: 4
  slug: azure-service-bus-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: Service Bus topic operations
  name: Azure Service Bus Topics API
  phrasing_intents:
  - id: Topics_ListByNamespace
    intent: List the topics in a namespace
    question: Which topics are defined in my Service Bus namespace?
  - id: Topics_Get
    intent: Get a topic's description
    question: How do I check how a single Service Bus topic is configured?
  - id: Topics_CreateOrUpdate
    intent: Create or update a topic
    question: How do I add a new publish-subscribe topic to a Service Bus namespace?
  - id: Topics_Delete
    intent: Delete a topic
    question: How do I remove a topic from a Service Bus namespace?
  phrasing_ops: 4
  slug: azure-service-bus-topics-api
- description: The management REST API enables namespace, queue, topic, and subscription configuration through Azure Resource Manager, including SKU, network rules, authorization rules, and disaster recovery configu
  name: Azure Service Bus Management REST API
  slug: management-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ArmDisasterRecoveries API from Azure Service Bus — 4 operation(s) for armdisasterrecoveries.
  name: Azure Service Bus Arm Disaster Recoveries API
  phrasing_intents:
  - id: DisasterRecoveryConfigs_List
    intent: List disaster recovery configurations
    question: Which disaster recovery aliases exist for my Service Bus namespace?
  - id: DisasterRecoveryConfigs_Get
    intent: Get a disaster recovery configuration
    question: What are the settings of one disaster recovery alias?
  - id: DisasterRecoveryConfigs_CreateOrUpdate
    intent: Create or update a disaster recovery alias
    question: How do I set up a disaster recovery alias between two namespaces?
  - id: DisasterRecoveryConfigs_Delete
    intent: Delete a disaster recovery configuration
    question: Can I remove a disaster recovery alias?
  - id: DisasterRecoveryConfigs_BreakPairing
    intent: Break the disaster recovery pairing
    question: Can I stop replication between a primary and secondary namespace?
  - id: DisasterRecoveryConfigs_FailOver
    intent: Fail over to the secondary namespace
    question: How do I switch to the secondary namespace in a disaster?
  phrasing_ops: 6
  slug: azure-service-bus-armdisasterrecoveries-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DisasterRecoveryConfigs API from Azure Service Bus — 3 operation(s) for disasterrecoveryconfigs.
  name: Azure Service Bus Disaster Recovery Configs API
  phrasing_intents:
  - id: DisasterRecoveryConfigs_ListAuthorizationRules
    intent: List authorization rules for a DR alias
    question: Which authorization rules exist on my Service Bus disaster recovery alias?
  - id: DisasterRecoveryConfigs_GetAuthorizationRule
    intent: Get one authorization rule on a DR alias
    question: What are the permissions of a single SAS rule on my DR alias?
  - id: DisasterRecoveryConfigs_ListKeys
    intent: Get connection strings for a DR alias rule
    question: How do I get the primary and secondary connection strings for a DR alias rule?
  phrasing_ops: 3
  slug: azure-service-bus-disasterrecoveryconfigs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MigrationConfigs API from Azure Service Bus — 4 operation(s) for migrationconfigs.
  name: Azure Service Bus Migration Configs API
  phrasing_intents:
  - id: MigrationConfigs_List
    intent: List migration configurations
    question: Which migration configurations exist for my Service Bus namespace?
  - id: MigrationConfigs_Get
    intent: Get a migration configuration
    question: What are the settings of a specific migration configuration?
  - id: MigrationConfigs_CreateAndStartMigration
    intent: Create and start a migration config
    question: How do I migrate my Service Bus entities from Standard to Premium?
  - id: MigrationConfigs_Delete
    intent: Delete a migration configuration
    question: Can I remove a migration configuration I no longer need?
  - id: MigrationConfigs_Revert
    intent: Revert a migration
    question: Can I undo a migration and go back to the original namespace?
  - id: MigrationConfigs_CompleteMigration
    intent: Complete a migration
    question: How do I finish a migration and point everything to the Premium namespace?
  phrasing_ops: 6
  slug: azure-service-bus-migrationconfigs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Namespaces AuthorizationRule API from Azure Service Bus — 4 operation(s) for namespaces authorizationrule.
  name: Azure Service Bus Namespaces AuthorizationRule API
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
    question: Can I remove a shared access policy from my namespace?
  - id: Namespaces_ListKeys
    intent: Get connection strings for a namespace authorization rule
    question: Where do I find the primary and secondary connection strings for a namespace rule?
  - id: Namespaces_RegenerateKeys
    intent: Regenerate a namespace authorization rule's keys
    question: How do I rotate the primary or secondary key of a namespace rule?
  phrasing_ops: 6
  slug: azure-service-bus-namespaces-authorizationrule-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterConfigurations API from Azure Service Bus — 3 operation(s) for networksecurityperimeterconfigurations.
  name: Azure Service Bus Network Security Perimeter Configurations API
  phrasing_intents:
  - id: NetworkSecurityPerimeterConfiguration_List
    intent: List network security perimeter configurations
    question: Which network security perimeter configurations exist for my Service Bus namespace?
  - id: NetworkSecurityPerimeterConfigurations_GetResourceAssociationName
    intent: Get a network security perimeter configuration
    question: What does a specific network security perimeter configuration contain?
  - id: NetworkSecurityPerimeterConfigurations_Reconcile
    intent: Refresh a network security perimeter configuration
    question: How do I refresh the information about a network security perimeter association?
  phrasing_ops: 3
  slug: azure-service-bus-networksecurityperimeterconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Service Bus — 1 operation(s) for operations.
  name: Azure Service Bus Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Service Bus provider operations
    question: Which operations does the Service Bus resource provider support?
  phrasing_ops: 1
  slug: azure-service-bus-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Rules API from Azure Service Bus — 2 operation(s) for rules.
  name: Azure Service Bus Rules API
  phrasing_intents:
  - id: Rules_ListBySubscriptions
    intent: List a topic subscription's rules
    question: What filter rules are set on a Service Bus topic subscription?
  - id: Rules_Get
    intent: Get a topic subscription rule
    question: How do I read one rule on a subscription?
  - id: Rules_CreateOrUpdate
    intent: Create or update a topic subscription rule
    question: How do I add a filter rule to a subscription?
  - id: Rules_Delete
    intent: Delete a topic subscription rule
    question: How do I remove a rule from a subscription?
  phrasing_ops: 4
  slug: azure-service-bus-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Service Bus — 2 operation(s) for private endpoint connections.
  name: Azure Service Bus Private Endpoint Connections API
  phrasing_intents:
  - id: PrivateEndpointConnections_List
    intent: List private endpoint connections on a namespace
    question: Which private endpoint connections are attached to my Service Bus namespace?
  - id: PrivateEndpointConnections_Get
    intent: Get a private endpoint connection
    question: What is the approval state of one private endpoint connection?
  - id: PrivateEndpointConnections_CreateOrUpdate
    intent: Approve or reject a private endpoint connection
    question: How do I approve a private endpoint connection on my namespace?
  - id: PrivateEndpointConnections_Delete
    intent: Delete a private endpoint connection
    question: Can I remove a private endpoint connection from my namespace?
  phrasing_ops: 4
  slug: azure-service-bus-private-endpoint-connections-api
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: The Messages API from Azure Service Bus, for messages.
  name: Azure Service Bus Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send a message to a queue or topic
    question: How do I post a message onto an Azure Service Bus queue over REST?
  - id: receiveAndDelete
    intent: Receive and delete the next queued message
    question: How do I pull the next message off a queue and remove it in one step?
  - id: peekLockMessage
    intent: Peek and lock the next message for processing
    question: How do I read the next message but keep it on the queue until I finish processing it?
  - id: completeMessage
    intent: Complete a peek-locked message
    question: How do I mark a locked message as successfully processed so it leaves the queue?
  - id: renewLock
    intent: Renew the lock on a locked message
    question: How do I extend the lock on a message that is taking a long time to process?
  phrasing_ops: 5
  slug: azure-service-bus-messages-api
artifact_total: 94
asyncapis:
- description: 'Azure Service Bus is a fully managed enterprise message broker with message queues and publish-subscribe topics. This AsyncAPI spec describes the messaging patterns for sending and receiving messages '
  name: Azure Service Bus Messaging
  slug: azure-service-bus-asyncapi
collections:
- collection_type: postman
  name: Azure Service Bus Management Namespaces API
  slug: postman-azure-service-bus-namespaces-api
- collection_type: postman
  name: Azure Service Bus Management Namespaces Queues API
  slug: postman-azure-service-bus-queues-api
- collection_type: postman
  name: Azure Service Bus Management Namespaces Subscriptions API
  slug: postman-azure-service-bus-subscriptions-api
- collection_type: postman
  name: Azure Service Bus Management Namespaces Topics API
  slug: postman-azure-service-bus-topics-api
- collection_type: open
  name: Azure Service Bus Management Namespaces API
  slug: open-azure-service-bus-namespaces-api
- collection_type: open
  name: Azure Service Bus Management Namespaces Queues API
  slug: open-azure-service-bus-queues-api
- collection_type: open
  name: Azure Service Bus Management Namespaces Subscriptions API
  slug: open-azure-service-bus-subscriptions-api
- collection_type: open
  name: Azure Service Bus Management Namespaces Topics API
  slug: open-azure-service-bus-topics-api
- collection_type: open
  name: Azure Service Bus Management API
  slug: open-azure-service-bus
common:
- group: design
  href: https://artifacts.apis.io/azure-service-bus/rules/azure-service-bus-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-service-bus-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-service-bus/rules/azure-service-bus-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-service-bus-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-service-bus/rules/azure-service-bus-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-service-bus-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-service-bus/rules/azure-service-bus-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-service-bus-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-service-bus/json-ld/azure-service-bus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-service-bus-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-service-bus/vocabulary/azure-service-bus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-service-bus-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/azure-service-bus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/azure-service-bus/asyncapi/azure-service-bus-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/azure-service-bus-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/azure-service-bus/data-model/azure-service-bus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-service-bus-data-model.yml
- group: build
  href: https://artifacts.apis.io/azure-service-bus/cli/azure-service-bus-cli.yml
  title: ''
  type: CLI
  url: cli/azure-service-bus-cli.yml
- group: design
  href: https://artifacts.apis.io/azure-service-bus/conventions/azure-service-bus-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/azure-service-bus-conventions.yml
- group: design
  href: https://artifacts.apis.io/azure-service-bus/conventions/azure-service-bus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-service-bus-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/azure-service-bus/lifecycle/azure-service-bus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-service-bus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-service-bus/errors/azure-service-bus-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-service-bus-error-codes.yml
- group: design
  href: https://artifacts.apis.io/azure-service-bus/errors/azure-service-bus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-service-bus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-service-bus/conformance/azure-service-bus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-service-bus-conformance.yml
- group: other
  href: https://artifacts.apis.io/azure-service-bus/overlays/azure-service-bus-messages-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/azure-service-bus-messages-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/azure-service-bus/llms/azure-service-bus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-service-bus-llms.txt
- group: build
  href: https://artifacts.apis.io/azure-service-bus/mcp/azure-service-bus-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/azure-service-bus-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/azure-service-bus/mcp/azure-service-bus-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/azure-service-bus-mcp.yml
- group: auth
  href: https://artifacts.apis.io/azure-service-bus/well-known/azure-service-bus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-service-bus-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-service-bus/well-known/azure-service-bus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-service-bus-well-known.yml
- group: other
  href: https://artifacts.apis.io/azure-service-bus/hosts/azure-service-bus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-service-bus-hosts.yml
- group: build
  href: https://artifacts.apis.io/azure-service-bus/integrations/azure-service-bus-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/azure-service-bus-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/azure-service-bus/vendors/azure-service-bus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-service-bus-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-service-bus/packages/azure-service-bus-packages.yml
  title: ''
  type: Packages
  url: packages/azure-service-bus-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: auth
  href: https://artifacts.apis.io/azure-service-bus/security/azure-service-bus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/azure-service-bus-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/azure-service-bus/rate-limits/azure-service-bus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-service-bus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/azure-service-bus/finops/azure-service-bus-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-service-bus-finops.yml
- group: commercial
  href: https://artifacts.apis.io/azure-service-bus/plans/azure-service-bus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-service-bus-plans-pricing.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-dotnet-get-started-with-queues
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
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
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/azureservicebus
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: other
  href: https://artifacts.apis.io/azure-service-bus/capabilities/azure-service-bus-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/azure-service-bus-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Azure/azure-sdk-for-net/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Azure/azure-sdk-for-net/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Azure/azure-sdk-for-net/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Azure/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Azure/azure-sdk-for-net/blob/main/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/Azure/azure-sdk-for-net/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-service-bus/overview
- group: agent
  href: https://artifacts.apis.io/azure-service-bus/agentic-access/azure-service-bus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-service-bus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-service-bus/security/azure-service-bus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-service-bus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/azure-service-bus/security/azure-service-bus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-service-bus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-service-bus/authentication/azure-service-bus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-service-bus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-service-bus/scopes/azure-service-bus-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-service-bus-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://azure.microsoft.com/en-us/products/service-bus
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/service-bus-messaging/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-quickstart-portal
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/service-bus/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Azure/azure-sdk-for-net/tree/main/sdk/servicebus
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: commercial
  href: https://artifacts.apis.io/azure-service-bus/terms/azure-service-bus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azure-service-bus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azure-service-bus/eligibility/azure-service-bus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azure-service-bus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azure-service-bus/ai-preferences/azure-service-bus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azure-service-bus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/azure-service-bus/data-license/azure-service-bus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azure-service-bus-data-license.yml
created: '2026-03-26'
description: Azure Service Bus is a fully managed enterprise message broker with message queues and publish-subscribe topics, providing reliable message delivery for decoupling applications and services in cloud and hybrid environments.
examples:
- key_count: 7
  name: Azure Service Bus Sb Namespace Example
  slug: azure-service-bus-sb-namespace-example
- key_count: 2
  name: Azure Service Bus Sb Namespace List Result Example
  slug: azure-service-bus-sb-namespace-list-result-example
- key_count: 4
  name: Azure Service Bus Sb Queue Example
  slug: azure-service-bus-sb-queue-example
- key_count: 2
  name: Azure Service Bus Sb Queue List Result Example
  slug: azure-service-bus-sb-queue-list-result-example
- key_count: 4
  name: Azure Service Bus Sb Subscription Example
  slug: azure-service-bus-sb-subscription-example
- key_count: 2
  name: Azure Service Bus Sb Subscription List Result Example
  slug: azure-service-bus-sb-subscription-list-result-example
- key_count: 4
  name: Azure Service Bus Sb Topic Example
  slug: azure-service-bus-sb-topic-example
- key_count: 2
  name: Azure Service Bus Sb Topic List Result Example
  slug: azure-service-bus-sb-topic-list-result-example
features:
- description: Point-to-point messaging with FIFO delivery, sessions, dead-lettering, and duplicate detection for reliable asynchronous communication.
  name: Message Queues
- description: One-to-many messaging with topic subscriptions, filters, and actions for event-driven architectures.
  name: Publish-Subscribe Topics
- description: Automatic routing of undeliverable or failed messages to a secondary queue for inspection and reprocessing.
  name: Dead-Letter Queue
- description: Schedule messages for future delivery at a specified time without requiring sender availability.
  name: Scheduled Delivery
- description: ACID transaction support for grouping multiple operations across queues and topics into atomic units.
  name: Transactions
- description: Automatically forward messages from one queue or subscription to another entity for chaining processing stages.
  name: Auto-Forwarding
finops:
- has_sources: true
  method: derived
  name: Azure Service Bus Finops
  primary_unit: gb replicated
  service_category: ''
  slug: azure-service-bus-finops
  template: false
image: /assets/icons/azure-service-bus.png
integrations:
- description: Trigger serverless functions automatically when messages arrive in queues or topic subscriptions.
  name: Azure Functions
- description: Build automated workflows that send and receive Service Bus messages with no-code connectors.
  name: Azure Logic Apps
- description: Route Service Bus events to other Azure services for real-time event processing and monitoring.
  name: Azure Event Grid
json_schemas:
- name: AccessKeys
  property_count: 7
  slug: azure-service-bus-access-keys
- name: ArmDisasterRecoveryListResult
  property_count: 2
  slug: azure-service-bus-arm-disaster-recovery-list-result
- name: ArmDisasterRecovery
  property_count: 2
  slug: azure-service-bus-arm-disaster-recovery
- name: MigrationConfigListResult
  property_count: 2
  slug: azure-service-bus-migration-config-list-result
- name: MigrationConfigProperties
  property_count: 2
  slug: azure-service-bus-migration-config-properties
- name: NamespaceFailoverProperties
  property_count: 1
  slug: azure-service-bus-namespace-failover-properties
- name: NetworkSecurityPerimeterConfigurationList
  property_count: 2
  slug: azure-service-bus-network-security-perimeter-configuration-list
- name: NetworkSecurityPerimeterConfiguration
  property_count: 2
  slug: azure-service-bus-network-security-perimeter-configuration
- name: OperationListResult
  property_count: 2
  slug: azure-service-bus-operation-list-result
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: azure-service-bus-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 6
  slug: azure-service-bus-private-endpoint-connection
- name: RegenerateAccessKeyParameters
  property_count: 2
  slug: azure-service-bus-regenerate-access-key-parameters
- name: RuleListResult
  property_count: 2
  slug: azure-service-bus-rule-list-result
- name: Rule
  property_count: 2
  slug: azure-service-bus-rule
- name: SBNamespaceListResult
  property_count: 2
  slug: azure-service-bus-sb-namespace-list-result
- name: SBNamespace
  property_count: 7
  slug: azure-service-bus-sb-namespace
- name: SBQueueListResult
  property_count: 2
  slug: azure-service-bus-sb-queue-list-result
- name: SBQueue
  property_count: 4
  slug: azure-service-bus-sb-queue
- name: SBSubscriptionListResult
  property_count: 2
  slug: azure-service-bus-sb-subscription-list-result
- name: SBSubscription
  property_count: 4
  slug: azure-service-bus-sb-subscription
- name: SBTopicListResult
  property_count: 2
  slug: azure-service-bus-sb-topic-list-result
- name: SBTopic
  property_count: 4
  slug: azure-service-bus-sb-topic
- name: SBAuthorizationRuleListResult
  property_count: 2
  slug: azure-service-bus-sbauthorization-rule-list-result
- name: SBAuthorizationRule
  property_count: 2
  slug: azure-service-bus-sbauthorization-rule
json_structures:
- name: Azure Service Bus Sb Namespace List Result Structure
  property_count: 2
  slug: azure-service-bus-sb-namespace-list-result-structure
- name: Azure Service Bus Sb Namespace Structure
  property_count: 7
  slug: azure-service-bus-sb-namespace-structure
- name: Azure Service Bus Sb Queue List Result Structure
  property_count: 2
  slug: azure-service-bus-sb-queue-list-result-structure
- name: Azure Service Bus Sb Queue Structure
  property_count: 4
  slug: azure-service-bus-sb-queue-structure
- name: Azure Service Bus Sb Subscription List Result Structure
  property_count: 2
  slug: azure-service-bus-sb-subscription-list-result-structure
- name: Azure Service Bus Sb Subscription Structure
  property_count: 4
  slug: azure-service-bus-sb-subscription-structure
- name: Azure Service Bus Sb Topic List Result Structure
  property_count: 2
  slug: azure-service-bus-sb-topic-list-result-structure
- name: Azure Service Bus Sb Topic Structure
  property_count: 4
  slug: azure-service-bus-sb-topic-structure
jsonld:
- class_count: 0
  name: Azure Service Bus Context
  property_count: 0
  slug: azure-service-bus-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 3 tools listed.
  name: Azure MCP Server - Service Bus tools
  slug: azure-mcp-server---service-bus-tools
modified: '2026-05-19'
name: Azure Service Bus
nav: Providers
network: true
overview: 'Azure Service Bus publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Namespaces API, Queues API, Subscriptions API, and 11 more. Tagged areas include Microsoft Azure, Cloud, Enterprise, Message Broker, and Messaging.


  The Azure Service Bus catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Azure Service Bus'' developer surface includes CLI, support, Stack Overflow tag, authentication, developer portal, documentation, getting-started guide, and 56 more developer resources.'
plans:
- name: Azure Service Bus Plans Pricing
  plan_count: 8
  slug: azure-service-bus-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Azure Service Bus Rate Limits
  slug: azure-service-bus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: Azure Service Bus — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 2
  slug: azure-service-bus-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Azure Service Bus — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: azure-service-bus-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Azure Service Bus API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 9
  slug: azure-service-bus-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Azure Service Bus API Rules
  rule_count: 14
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 5
  slug: azure-service-bus-spectral-rules
scopes:
- name: Azure Service Bus Scopes
  scope_count: 1
  slug: azure-service-bus-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 77.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: base
      contribution: 3.21
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 67.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.15
  coverage:
    artifact_dirs: 46
    catalog_earned: 82.0
    catalog_earned_first_party: 24.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 64.6
    developer_ergonomics: 75.0
    discoverability: 75.0
    operational_transparency: 71.4
  open_source:
    applies: true
    score: 100.0
  previous_composite: 77.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/azure-service-bus/azure-service-bus-2026-06-20T172908.png
security:
- kind: authentication
  name: Azure Service Bus Authentication
  slug: azure-service-bus-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Azure Service Bus Domain Security
  slug: azure-service-bus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Service Bus Vulnerability Disclosure
  slug: azure-service-bus-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Service Bus Trust Center
  slug: azure-service-bus-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: provision-service-bus-queue
  slug: azure-service-bus-provision-queue
- name: configure-topic-fanout
  slug: azure-service-bus-topic-fanout
slug: azure-service-bus
tags:
- Microsoft Azure
- Cloud
- Enterprise
- Message Broker
- Messaging
- Pub/Sub
- Queues
- Real-Time
use_cases:
- description: Decouple microservices and distributed applications using asynchronous messaging for independent scaling and deployment.
  name: Application Decoupling
- description: Buffer incoming requests during traffic spikes to protect backend services from overload.
  name: Load Leveling
- description: Build event-driven systems using publish-subscribe topics to broadcast events to multiple subscribers.
  name: Event-Driven Architecture
- description: Coordinate multi-step business processes using message sessions and scheduled delivery for reliable workflow execution.
  name: Workflow Orchestration
website: https://www.microsoft.com/
---
