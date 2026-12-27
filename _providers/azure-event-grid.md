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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 86
  human_in_the_loop: 0
  name: Azure Event Grid Agentic Access
  operation_count: 182
  slug: azure-event-grid-agentic-access
  summary_line: 182 operations · 86 acting
api_count: 4
apis:
- description: Data-plane REST API for publishing events and CloudEvents to Event Grid topics and domains, and for managing namespace topics, subscriptions, and event delivery. Authentication uses Microsoft Entra ID
  name: Azure Event Grid Publisher API
  slug: publisher-api
- baseURL: https://{topic}.{region}.eventgrid.azure.net/
  baseurl_source: declared
  description: Operations operations
  name: Azure Event Grid Operations API
  slug: microsoft-azure-event-grid-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CaCertificates API from Azure Event Grid — 2 operation(s) for cacertificates.
  name: Azure Event Grid Ca Certificates API
  slug: azure-event-grid-cacertificates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Channels API from Azure Event Grid — 3 operation(s) for channels.
  name: Azure Event Grid Channels API
  slug: azure-event-grid-channels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ClientGroups API from Azure Event Grid — 2 operation(s) for clientgroups.
  name: Azure Event Grid Client Groups API
  slug: azure-event-grid-clientgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Clients API from Azure Event Grid — 2 operation(s) for clients.
  name: Azure Event Grid Clients API
  slug: azure-event-grid-clients-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Domains API from Azure Event Grid — 5 operation(s) for domains.
  name: Azure Event Grid Domains API
  slug: azure-event-grid-domains-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DomainTopics API from Azure Event Grid — 2 operation(s) for domaintopics.
  name: Azure Event Grid Domain Topics API
  slug: azure-event-grid-domaintopics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Namespaces API from Azure Event Grid — 6 operation(s) for namespaces.
  name: Azure Event Grid Namespaces API
  slug: azure-event-grid-namespaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NamespaceTopics API from Azure Event Grid — 4 operation(s) for namespacetopics.
  name: Azure Event Grid Namespace Topics API
  slug: azure-event-grid-namespacetopics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PartnerNamespaces API from Azure Event Grid — 5 operation(s) for partnernamespaces.
  name: Azure Event Grid Partner Namespaces API
  slug: azure-event-grid-partnernamespaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PartnerRegistrations API from Azure Event Grid — 3 operation(s) for partnerregistrations.
  name: Azure Event Grid Partner Registrations API
  slug: azure-event-grid-partnerregistrations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PartnerTopics API from Azure Event Grid — 5 operation(s) for partnertopics.
  name: Azure Event Grid Partner Topics API
  slug: azure-event-grid-partnertopics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PermissionBindings API from Azure Event Grid — 2 operation(s) for permissionbindings.
  name: Azure Event Grid Permission Bindings API
  slug: azure-event-grid-permissionbindings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure Event Grid — 2 operation(s) for privatelinkresources.
  name: Azure Event Grid Private Link Resources API
  slug: azure-event-grid-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SystemTopics API from Azure Event Grid — 3 operation(s) for systemtopics.
  name: Azure Event Grid System Topics API
  slug: azure-event-grid-systemtopics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TopicSpaces API from Azure Event Grid — 2 operation(s) for topicspaces.
  name: Azure Event Grid Topic Spaces API
  slug: azure-event-grid-topicspaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TopicTypes API from Azure Event Grid — 3 operation(s) for topictypes.
  name: Azure Event Grid Topic Types API
  slug: azure-event-grid-topictypes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VerifiedPartners API from Azure Event Grid — 2 operation(s) for verifiedpartners.
  name: Azure Event Grid Verified Partners API
  slug: azure-event-grid-verifiedpartners-api
- baseURL: https://{topic-endpoint}.{region}.eventgrid.azure.net
  baseurl_source: declared
  description: Namespace topic publish, receive, acknowledge
  name: Azure Event Grid Namespace Topics API
  slug: azure-event-grid-namespace-topics-api
- baseURL: https://{topic-endpoint}.{region}.eventgrid.azure.net
  baseurl_source: declared
  description: Publish events to a topic
  name: Azure Event Grid Publish API
  slug: azure-event-grid-publish-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Event Subscriptions API from Azure Event Grid, for event subscriptions.
  name: Azure Event Grid Event Subscriptions API
  slug: azure-event-grid-event-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Partner Configurations API from Azure Event Grid, for partner configurations.
  name: Azure Event Grid Partner Configurations API
  slug: azure-event-grid-partner-configurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Event Grid, for private endpoint connections.
  name: Azure Event Grid Private Endpoint Connections API
  slug: azure-event-grid-private-endpoint-connections-api
- baseURL: https://{topic-endpoint}.{region}.eventgrid.azure.net
  baseurl_source: declared
  description: The Topics API from Azure Event Grid, for topics.
  name: Azure Event Grid Topics API
  slug: azure-event-grid-topics-api
artifact_total: 117
collections:
- collection_type: open
  name: Azure Event Grid Publisher Namespace Topics API
  slug: open-azure-event-grid-namespace-topics-api
- collection_type: open
  name: Azure Event Grid Publisher Namespace Topics Publish API
  slug: open-azure-event-grid-publish-api
- collection_type: open
  name: Azure Event Grid Publisher API
  slug: open-azure-event-grid
common:
- group: other
  href: https://artifacts.apis.io/azure-event-grid/capabilities/azure-event-grid-capability-edges.yml
  title: Azure Event Grid Business Capability Map
  type: X-CapabilityMap
  url: capabilities/azure-event-grid-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/azure-event-grid/finops/azure-event-grid-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-event-grid-finops.yml
- group: operate
  href: https://artifacts.apis.io/azure-event-grid/rate-limits/azure-event-grid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-event-grid-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/azure-event-grid/rules/azure-event-grid-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-event-grid-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-event-grid/json-ld/azure-event-grid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-event-grid-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-event-grid/vocabulary/azure-event-grid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-event-grid-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/azure-event-grid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/azure-event-grid/data-model/azure-event-grid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-event-grid-data-model.yml
- group: build
  href: https://artifacts.apis.io/azure-event-grid/cli/azure-event-grid-cli.yml
  title: ''
  type: CLI
  url: cli/azure-event-grid-cli.yml
- group: operate
  href: https://artifacts.apis.io/azure-event-grid/changelog/azure-event-grid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/azure-event-grid-changelog.yml
- group: design
  href: https://artifacts.apis.io/azure-event-grid/conventions/azure-event-grid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-event-grid-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/en-us/status
- group: design
  href: https://artifacts.apis.io/azure-event-grid/lifecycle/azure-event-grid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-event-grid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-event-grid/errors/azure-event-grid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-event-grid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-event-grid/conformance/azure-event-grid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-event-grid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-event-grid/llms/azure-event-grid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-event-grid-llms.txt
- group: auth
  href: https://artifacts.apis.io/azure-event-grid/well-known/azure-event-grid-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-event-grid-www-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-event-grid/well-known/azure-event-grid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-event-grid-well-known.yml
- group: other
  href: https://artifacts.apis.io/azure-event-grid/hosts/azure-event-grid-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/azure-event-grid-hosts.yml
- group: other
  href: https://artifacts.apis.io/azure-event-grid/vendors/azure-event-grid-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/azure-event-grid-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-event-grid/packages/azure-event-grid-packages.yml
  title: ''
  type: SDKs
  url: packages/azure-event-grid-packages.yml
- group: build
  href: https://artifacts.apis.io/azure-event-grid/packages/azure-event-grid-packages.yml
  title: ''
  type: Packages
  url: packages/azure-event-grid-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: commercial
  href: https://artifacts.apis.io/azure-event-grid/plans/azure-event-grid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-event-grid-plans-pricing.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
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
  href: https://artifacts.apis.io/azure-event-grid/agentic-access/azure-event-grid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-event-grid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-event-grid/security/azure-event-grid-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-event-grid-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/azure-event-grid/security/azure-event-grid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-event-grid-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-event-grid/authentication/azure-event-grid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-event-grid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-event-grid/scopes/azure-event-grid-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-event-grid-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/event-grid/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/event-grid/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/event-grid/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: commercial
  href: https://artifacts.apis.io/azure-event-grid/terms/azure-event-grid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azure-event-grid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azure-event-grid/eligibility/azure-event-grid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azure-event-grid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azure-event-grid/ai-preferences/azure-event-grid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azure-event-grid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/azure-event-grid/data-license/azure-event-grid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azure-event-grid-data-license.yml
created: '2026-05-11'
description: Azure Event Grid is a fully managed event routing service from Microsoft Azure that enables event-driven, reactive programming by ingesting events from Azure services, SaaS providers, and custom sources and delivering them to subscribers such as Azure Functions, Logic Apps, webhooks, and event hubs. It supports both Event Grid topics and the MQTT/CloudEvents-based Event Grid namespaces for IoT and pub-sub workloads. The Event Grid REST APIs and Azure SDKs use Microsoft Entra ID OAuth 2.0 bearer tokens or shared-access keys for authentication.
finops:
- has_sources: true
  method: derived
  name: Azure Event Grid Finops
  primary_unit: ''
  service_category: ''
  slug: azure-event-grid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azure-event-grid.png
json_schemas:
- name: AcknowledgeResult
  property_count: 2
  slug: azure-event-grid-acknowledge-result
- name: CaCertificate
  property_count: 5
  slug: azure-event-grid-ca-certificate
- name: CaCertificatesListResult
  property_count: 2
  slug: azure-event-grid-ca-certificates-list-result
- name: Channel
  property_count: 5
  slug: azure-event-grid-channel
- name: ChannelUpdateParameters
  property_count: 1
  slug: azure-event-grid-channel-update-parameters
- name: ChannelsListResult
  property_count: 2
  slug: azure-event-grid-channels-list-result
- name: ClientGroup
  property_count: 5
  slug: azure-event-grid-client-group
- name: ClientGroupsListResult
  property_count: 2
  slug: azure-event-grid-client-groups-list-result
- name: Client
  property_count: 5
  slug: azure-event-grid-client
- name: ClientsListResult
  property_count: 2
  slug: azure-event-grid-clients-list-result
- name: CloudEvent
  property_count: 10
  slug: azure-event-grid-cloud-event
- name: CustomDomainOwnershipValidationResult
  property_count: 2
  slug: azure-event-grid-custom-domain-ownership-validation-result
- name: DeliveryAttributeListResult
  property_count: 1
  slug: azure-event-grid-delivery-attribute-list-result
- name: DomainRegenerateKeyRequest
  property_count: 1
  slug: azure-event-grid-domain-regenerate-key-request
- name: Domain
  property_count: 8
  slug: azure-event-grid-domain
- name: DomainSharedAccessKeys
  property_count: 2
  slug: azure-event-grid-domain-shared-access-keys
- name: DomainTopic
  property_count: 5
  slug: azure-event-grid-domain-topic
- name: DomainTopicsListResult
  property_count: 2
  slug: azure-event-grid-domain-topics-list-result
- name: DomainUpdateParameters
  property_count: 3
  slug: azure-event-grid-domain-update-parameters
- name: DomainsListResult
  property_count: 2
  slug: azure-event-grid-domains-list-result
- name: EventGridEvent
  property_count: 8
  slug: azure-event-grid-event-grid-event
- name: EventSubscriptionFullUrl
  property_count: 1
  slug: azure-event-grid-event-subscription-full-url
- name: EventSubscription
  property_count: 5
  slug: azure-event-grid-event-subscription
- name: EventSubscriptionUpdateParameters
  property_count: 9
  slug: azure-event-grid-event-subscription-update-parameters
- name: EventSubscriptionsListResult
  property_count: 2
  slug: azure-event-grid-event-subscriptions-list-result
- name: EventTypesListResult
  property_count: 1
  slug: azure-event-grid-event-types-list-result
- name: NamespaceRegenerateKeyRequest
  property_count: 1
  slug: azure-event-grid-namespace-regenerate-key-request
- name: Namespace
  property_count: 9
  slug: azure-event-grid-namespace
- name: NamespaceSharedAccessKeys
  property_count: 2
  slug: azure-event-grid-namespace-shared-access-keys
- name: NamespaceTopic
  property_count: 5
  slug: azure-event-grid-namespace-topic
- name: NamespaceTopicUpdateParameters
  property_count: 1
  slug: azure-event-grid-namespace-topic-update-parameters
- name: NamespaceTopicsListResult
  property_count: 2
  slug: azure-event-grid-namespace-topics-list-result
- name: NamespaceUpdateParameters
  property_count: 4
  slug: azure-event-grid-namespace-update-parameters
- name: NamespacesListResult
  property_count: 2
  slug: azure-event-grid-namespaces-list-result
- name: OperationList
  property_count: 2
  slug: azure-event-grid-operation-list
- name: OperationsListResult
  property_count: 1
  slug: azure-event-grid-operations-list-result
- name: PartnerConfiguration
  property_count: 7
  slug: azure-event-grid-partner-configuration
- name: PartnerConfigurationUpdateParameters
  property_count: 2
  slug: azure-event-grid-partner-configuration-update-parameters
- name: PartnerConfigurationsListResult
  property_count: 2
  slug: azure-event-grid-partner-configurations-list-result
- name: PartnerNamespaceRegenerateKeyRequest
  property_count: 1
  slug: azure-event-grid-partner-namespace-regenerate-key-request
- name: PartnerNamespace
  property_count: 7
  slug: azure-event-grid-partner-namespace
- name: PartnerNamespaceSharedAccessKeys
  property_count: 2
  slug: azure-event-grid-partner-namespace-shared-access-keys
- name: PartnerNamespaceUpdateParameters
  property_count: 2
  slug: azure-event-grid-partner-namespace-update-parameters
- name: PartnerNamespacesListResult
  property_count: 2
  slug: azure-event-grid-partner-namespaces-list-result
- name: PartnerRegistration
  property_count: 7
  slug: azure-event-grid-partner-registration
- name: PartnerRegistrationUpdateParameters
  property_count: 1
  slug: azure-event-grid-partner-registration-update-parameters
- name: PartnerRegistrationsListResult
  property_count: 2
  slug: azure-event-grid-partner-registrations-list-result
- name: Partner
  property_count: 3
  slug: azure-event-grid-partner
- name: PartnerTopic
  property_count: 8
  slug: azure-event-grid-partner-topic
- name: PartnerTopicUpdateParameters
  property_count: 2
  slug: azure-event-grid-partner-topic-update-parameters
- name: PartnerTopicsListResult
  property_count: 2
  slug: azure-event-grid-partner-topics-list-result
- name: PermissionBinding
  property_count: 5
  slug: azure-event-grid-permission-binding
- name: PermissionBindingsListResult
  property_count: 2
  slug: azure-event-grid-permission-bindings-list-result
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: azure-event-grid-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 4
  slug: azure-event-grid-private-endpoint-connection
- name: PrivateLinkResource
  property_count: 4
  slug: azure-event-grid-private-link-resource
- name: PrivateLinkResourcesListResult
  property_count: 2
  slug: azure-event-grid-private-link-resources-list-result
- name: ReceiveResult
  property_count: 1
  slug: azure-event-grid-receive-result
- name: RejectResult
  property_count: 2
  slug: azure-event-grid-reject-result
- name: ReleaseResult
  property_count: 2
  slug: azure-event-grid-release-result
- name: RenewCloudEventLocksResult
  property_count: 2
  slug: azure-event-grid-renew-cloud-event-locks-result
- name: ResourceList
  property_count: 2
  slug: azure-event-grid-resource-list
- name: Resource
  property_count: 6
  slug: azure-event-grid-resource
- name: Subscription
  property_count: 5
  slug: azure-event-grid-subscription
- name: SubscriptionsListResult
  property_count: 2
  slug: azure-event-grid-subscriptions-list-result
- name: SystemTopic
  property_count: 8
  slug: azure-event-grid-system-topic
- name: SystemTopicUpdateParameters
  property_count: 2
  slug: azure-event-grid-system-topic-update-parameters
- name: SystemTopicsListResult
  property_count: 2
  slug: azure-event-grid-system-topics-list-result
- name: TopicRegenerateKeyRequest
  property_count: 1
  slug: azure-event-grid-topic-regenerate-key-request
- name: Topic
  property_count: 8
  slug: azure-event-grid-topic
- name: TopicSharedAccessKeys
  property_count: 2
  slug: azure-event-grid-topic-shared-access-keys
- name: TopicSpace
  property_count: 5
  slug: azure-event-grid-topic-space
- name: TopicSpacesListResult
  property_count: 2
  slug: azure-event-grid-topic-spaces-list-result
- name: TopicTypeInfo
  property_count: 4
  slug: azure-event-grid-topic-type-info
- name: TopicTypesListResult
  property_count: 1
  slug: azure-event-grid-topic-types-list-result
- name: VerifiedPartner
  property_count: 5
  slug: azure-event-grid-verified-partner
- name: VerifiedPartnersListResult
  property_count: 2
  slug: azure-event-grid-verified-partners-list-result
jsonld:
- class_count: 120
  name: Azure Event Grid Context
  property_count: 116
  slug: azure-event-grid-context
layout: provider
modified: '2026-05-11'
name: Azure Event Grid
nav: Providers
network: true
overview: 'Azure Event Grid publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Operations API, Ca Certificates API, Channels API, and 22 more. Tagged areas include Eventing, Event-Driven, Pub/Sub, Messaging, and Webhook.


  The Azure Event Grid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Event Grid''s developer surface includes CLI, changelog, engineering blog, getting-started guide, developer portal, support, authentication, and 38 more developer resources.'
plans:
- name: Azure Event Grid Plans Pricing
  plan_count: 2
  slug: azure-event-grid-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 10
  name: Azure Event Grid Rate Limits
  slug: azure-event-grid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Azure Event Grid API Rules
  rule_count: 64
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 18
  slug: azure-event-grid-rules
scopes:
- name: Azure Event Grid Scopes
  scope_count: 2
  slug: azure-event-grid-scopes
  summary_line: 2 scopes · implicit/clientCredentials
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.14
  coverage:
    artifact_dirs: 45
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 59.2
    developer_ergonomics: 71.4
    discoverability: 89.3
    operational_transparency: 71.4
  previous_composite: 67.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 95.8
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/azure-event-grid/azure-event-grid-2026-06-20T172903.png
security:
- kind: authentication
  name: Azure Event Grid Authentication
  slug: azure-event-grid-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Azure Event Grid Domain Security
  slug: azure-event-grid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Event Grid Vulnerability Disclosure
  slug: azure-event-grid-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: azure-event-grid-provision-topic-subscription
  slug: azure-event-grid-provision-topic-subscription
  url: https://artifacts.apis.io/azure-event-grid/skills/azure-event-grid-provision-topic-subscription.md
- name: azure-event-grid-pull-delivery
  slug: azure-event-grid-pull-delivery
  url: https://artifacts.apis.io/azure-event-grid/skills/azure-event-grid-pull-delivery.md
slug: azure-event-grid
tags:
- Eventing
- Event-Driven
- Pub/Sub
- Messaging
- Webhook
- CloudEvents
- Cloud
- Microsoft Azure
website: https://azure.microsoft.com/en-us/products/event-grid/
---
