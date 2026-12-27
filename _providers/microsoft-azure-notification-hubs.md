---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Azure Notification Hubs Agentic Access
  operation_count: 40
  slug: microsoft-azure-notification-hubs-agentic-access
  summary_line: 40 operations · 25 acting
api_count: 1
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Hubs API from Azure Notification Hubs — 9 operation(s) for hubs.
  name: Azure Notification Hubs Hubs API
  phrasing_intents:
  - id: NotificationHubs_CheckNotificationHubAvailability
    intent: Check if a notification hub name is available
    question: Is a notification hub name still available in my namespace?
  - id: NotificationHubs_Get
    intent: Get a notification hub
    question: How do I view the settings of one notification hub?
  - id: NotificationHubs_CreateOrUpdate
    intent: Create or update a notification hub
    question: How do I create a new notification hub in a namespace?
  - id: NotificationHubs_Update
    intent: Patch a notification hub's properties
    question: Can I change a hub's tags without recreating it?
  - id: NotificationHubs_Delete
    intent: Delete a notification hub
    question: How do I delete a notification hub?
  - id: NotificationHubs_List
    intent: List notification hubs in a namespace
    question: Which notification hubs exist in my namespace?
  - id: NotificationHubs_DebugSend
    intent: Send a test push notification
    question: How do I send a test push notification to a hub?
  - id: NotificationHubs_CreateOrUpdateAuthorizationRule
    intent: Create or update a hub authorization rule
    question: How do I create a new authorization rule for a notification hub?
  phrasing_ops: 14
  slug: microsoft-azure-notification-hubs-hubs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Namespaces API from Azure Notification Hubs — 9 operation(s) for namespaces.
  name: Azure Notification Hubs Namespaces API
  phrasing_intents:
  - id: Namespaces_CheckAvailability
    intent: Check whether a namespace name is available
    question: Is a Notification Hubs namespace name still available to use?
  - id: Namespaces_Get
    intent: Get a Notification Hubs namespace
    question: What SKU and location does a Notification Hubs namespace have?
  - id: Namespaces_CreateOrUpdate
    intent: Create or update a Notification Hubs namespace
    question: How do I create a new Notification Hubs namespace?
  - id: Namespaces_Update
    intent: Patch a Notification Hubs namespace
    question: Can I change the SKU of an existing namespace?
  - id: Namespaces_Delete
    intent: Delete a Notification Hubs namespace
    question: How do I delete a Notification Hubs namespace?
  - id: Namespaces_ListAll
    intent: List all Notification Hubs namespaces in a subscription
    question: Which Notification Hubs namespaces exist across my whole subscription?
  - id: Namespaces_List
    intent: List Notification Hubs namespaces in a resource group
    question: What Notification Hubs namespaces are in one resource group?
  - id: Namespaces_CreateOrUpdateAuthorizationRule
    intent: Create an authorization rule on a namespace
    question: How do I create a new authorization rule on a Notification Hubs namespace?
  phrasing_ops: 14
  slug: microsoft-azure-notification-hubs-namespaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Notification Hubs — 1 operation(s) for operations.
  name: Azure Notification Hubs Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Notification Hubs provider operations
    question: Which operations does the Notification Hubs resource provider support?
  phrasing_ops: 1
  slug: microsoft-azure-notification-hubs-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Installations API from Azure Notification Hubs, for installations.
  name: Azure Notification Hubs Installations API
  slug: microsoft-azure-notification-hubs-installations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Notifications API from Azure Notification Hubs, for notifications.
  name: Azure Notification Hubs Notifications API
  slug: microsoft-azure-notification-hubs-notifications-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Registrations API from Azure Notification Hubs, for registrations.
  name: Azure Notification Hubs Registrations API
  slug: microsoft-azure-notification-hubs-registrations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Link API from Azure Notification Hubs, for private link.
  name: Azure Notification Hubs Private Link API
  phrasing_intents:
  - id: PrivateEndpointConnections_Update
    intent: Approve or reject a private endpoint connection
    question: How do I approve a private endpoint connection so a VNet can access my Notification Hubs namespace?
  - id: PrivateEndpointConnections_Delete
    intent: Delete a private endpoint connection
    question: How do I remove a private endpoint connection from my namespace?
  - id: PrivateEndpointConnections_Get
    intent: Get a private endpoint connection
    question: How do I check the approval state of a private endpoint connection on my Notification Hubs namespace?
  - id: PrivateEndpointConnections_List
    intent: List private endpoint connections on a namespace
    question: Which private endpoint connections are attached to my Notification Hubs namespace?
  - id: PrivateEndpointConnections_GetGroupId
    intent: Get a private link group ID for a sub-resource
    question: What group ID should I use when creating a private link connection for a sub-resource?
  - id: PrivateEndpointConnections_ListGroupIds
    intent: List private link group IDs for a namespace
    question: Which sub-resources can I connect to my namespace through private link?
  phrasing_ops: 6
  slug: microsoft-azure-notification-hubs-private-link-api
artifact_total: 35
collections:
- collection_type: open
  name: Azure Notification Hubs REST Installations API
  slug: open-microsoft-azure-notification-hubs-installations-api
- collection_type: open
  name: Azure Notification Hubs REST Installations Notifications API
  slug: open-microsoft-azure-notification-hubs-notifications-api
- collection_type: open
  name: Azure Notification Hubs REST Installations Registrations API
  slug: open-microsoft-azure-notification-hubs-registrations-api
- collection_type: open
  name: Azure Notification Hubs REST API
  slug: open-microsoft-azure-notification-hubs
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/overlays/microsoft-azure-notification-hubs-hubs-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-azure-notification-hubs-hubs-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/capabilities/microsoft-azure-notification-hubs-capability-edges.yml
  title: Azure Notification Hubs Business Capability Map
  type: X-CapabilityMap
  url: capabilities/microsoft-azure-notification-hubs-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/rules/microsoft-azure-notification-hubs-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-notification-hubs-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/json-ld/microsoft-azure-notification-hubs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-notification-hubs-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/vocabulary/microsoft-azure-notification-hubs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-notification-hubs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/data-model/microsoft-azure-notification-hubs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-notification-hubs-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/conventions/microsoft-azure-notification-hubs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-notification-hubs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/scopes/microsoft-azure-notification-hubs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-notification-hubs-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/notification-hubs/notification-hubs-gcm-to-fcm
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/lifecycle/microsoft-azure-notification-hubs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-notification-hubs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/errors/microsoft-azure-notification-hubs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-notification-hubs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/conformance/microsoft-azure-notification-hubs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-notification-hubs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/llms/microsoft-azure-notification-hubs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-notification-hubs-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/well-known/microsoft-azure-notification-hubs-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-notification-hubs-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/well-known/microsoft-azure-notification-hubs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-notification-hubs-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/hosts/microsoft-azure-notification-hubs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/microsoft-azure-notification-hubs-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/vendors/microsoft-azure-notification-hubs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/microsoft-azure-notification-hubs-vendors.yml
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
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/plans/microsoft-azure-notification-hubs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-notification-hubs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/rate-limits/microsoft-azure-notification-hubs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-notification-hubs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/finops/microsoft-azure-notification-hubs-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-notification-hubs-finops.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/agentic-access/microsoft-azure-notification-hubs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-notification-hubs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/security/microsoft-azure-notification-hubs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-notification-hubs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/authentication/microsoft-azure-notification-hubs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-notification-hubs-authentication.yml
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
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/notification-hubs/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/notification-hubs/
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/notification-hubs
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/terms/microsoft-azure-notification-hubs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-notification-hubs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/eligibility/microsoft-azure-notification-hubs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-notification-hubs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/ai-preferences/microsoft-azure-notification-hubs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-notification-hubs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-notification-hubs/data-license/microsoft-azure-notification-hubs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-notification-hubs-data-license.yml
created: '2026-03-13'
description: Azure Notification Hubs is a massively scalable mobile push notification engine that enables sending push notifications to iOS, Android, Windows, and other platforms. It supports device registration, tag-based routing, template notifications, scheduled sends, and telemetry for tracking delivery metrics.
finops:
- has_sources: false
  method: generated
  name: Azure Notification Hubs Finops
  primary_unit: request
  service_category: API
  slug: microsoft-azure-notification-hubs-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-notification-hubs.png
json_schemas:
- name: CheckAvailabilityParameters
  property_count: 7
  slug: microsoft-azure-notification-hubs-check-availability-parameters
- name: CheckAvailabilityResult
  property_count: 4
  slug: microsoft-azure-notification-hubs-check-availability-result
- name: DebugSendResponse
  property_count: 3
  slug: microsoft-azure-notification-hubs-debug-send-response
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-notification-hubs-operation-list-result
- name: PnsCredentialsResource
  property_count: 3
  slug: microsoft-azure-notification-hubs-pns-credentials-resource
- name: PrivateEndpointConnectionResourceListResult
  property_count: 2
  slug: microsoft-azure-notification-hubs-private-endpoint-connection-resource-list-result
- name: PrivateEndpointConnectionResource
  property_count: 1
  slug: microsoft-azure-notification-hubs-private-endpoint-connection-resource
- name: PrivateLinkResourceListResult
  property_count: 2
  slug: microsoft-azure-notification-hubs-private-link-resource-list-result
- name: PrivateLinkResource
  property_count: 1
  slug: microsoft-azure-notification-hubs-private-link-resource
- name: ResourceListKeys
  property_count: 5
  slug: microsoft-azure-notification-hubs-resource-list-keys
- name: SharedAccessAuthorizationRuleListResult
  property_count: 2
  slug: microsoft-azure-notification-hubs-shared-access-authorization-rule-list-result
- name: SharedAccessAuthorizationRuleResource
  property_count: 3
  slug: microsoft-azure-notification-hubs-shared-access-authorization-rule-resource
jsonld:
- class_count: 69
  name: Microsoft Azure Notification Hubs Context
  property_count: 117
  slug: microsoft-azure-notification-hubs-context
layout: provider
modified: '2026-05-19'
name: Azure Notification Hubs
nav: Providers
network: true
overview: 'Azure Notification Hubs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Hubs API, Namespaces API, Operations API, and 4 more. Tagged areas include Cross-Platform, Messaging, Mobile, Notification, and Push Notifications.


  The Azure Notification Hubs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Notification Hubs'' developer surface includes changelog, engineering blog, getting-started guide, authentication, developer portal, pricing, documentation, and 36 more developer resources.'
plans:
- name: Azure Notification Hubs Plans Pricing
  plan_count: 3
  slug: microsoft-azure-notification-hubs-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Azure Notification Hubs Rate Limits
  slug: microsoft-azure-notification-hubs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Azure Notification Hubs API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 4
  slug: microsoft-azure-notification-hubs-rules
scopes:
- name: Azure Notification Hubs Scopes
  scope_count: 1
  slug: microsoft-azure-notification-hubs-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 58.2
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
    base: 53.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.19
  coverage:
    artifact_dirs: 43
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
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
screenshot: https://apis.io/screenshots/microsoft-azure-notification-hubs/microsoft-azure-notification-hubs-2026-06-20T185428.png
security:
- kind: authentication
  name: Azure Notification Hubs Authentication
  slug: microsoft-azure-notification-hubs-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Azure Notification Hubs Domain Security
  slug: microsoft-azure-notification-hubs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: microsoft-azure-notification-hubs-create-hub-and-get-keys
  slug: microsoft-azure-notification-hubs-create-hub-and-get-keys
  url: https://artifacts.apis.io/microsoft-azure-notification-hubs/skills/microsoft-azure-notification-hubs-create-hub-and-get-keys.md
- name: microsoft-azure-notification-hubs-create-namespace-and-get-k
  slug: microsoft-azure-notification-hubs-create-namespace-and-get-k
  url: https://artifacts.apis.io/microsoft-azure-notification-hubs/skills/microsoft-azure-notification-hubs-create-namespace-and-get-k.md
- name: microsoft-azure-notification-hubs-manage-registrations
  slug: microsoft-azure-notification-hubs-manage-registrations
  url: https://artifacts.apis.io/microsoft-azure-notification-hubs/skills/microsoft-azure-notification-hubs-manage-registrations.md
slug: microsoft-azure-notification-hubs
tags:
- Cross-Platform
- Messaging
- Mobile
- Notification
- Push Notifications
website: https://azure.microsoft.com/en-us/products/notification-hubs
---
