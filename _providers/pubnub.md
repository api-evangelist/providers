---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 3
  name: PubNub Agentic Access
  operation_count: 147
  slug: pubnub-agentic-access
  summary_line: 147 operations · 76 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://ps.pndsn.com
  baseurl_source: declared
  description: REST surface for publish, subscribe by HTTP long polling, presence, message history, signals, files, message actions, App Context and DataSync. Publish and subscribe keys identify the keyset, with opt
  name: PubNub REST API
  slug: rest-api
- description: Edge serverless functions executed on PubNub's network in response to messages, presence events, or HTTP triggers.
  name: PubNub Functions
  slug: functions-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: The App API from PubNub, for app.
  name: PubNub App API
  slug: pubnub-app-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: The Audit Log API from PubNub, for audit log.
  name: PubNub Audit Log API
  slug: pubnub-audit-log-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Create, read, replace and delete the entity class versions of a subscribe key.
  name: PubNub DataSync:Entity Class API
  slug: pubnub-datasync-entity-class-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Create, read, replace and delete the relationship class versions of a subscribe key.
  name: PubNub DataSync:Relationship Class API
  slug: pubnub-datasync-relationship-class-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Browse and import blueprints from the template catalog.
  name: PubNub Functions:Catalog API
  slug: pubnub-functions-catalog-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Account configuration.
  name: PubNub Functions:Configs API
  slug: pubnub-functions-configs-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Manage deployments of package revisions.
  name: PubNub Functions:Deployments API
  slug: pubnub-functions-deployments-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Key-value storage operations (strings, JSON, counters) scoped to a keyset.
  name: PubNub Functions:KV Store API
  slug: pubnub-functions-kv-store-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Query account resource limits
  name: PubNub Functions:Limits API
  slug: pubnub-functions-limits-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Manage packages containing function code and configuration.
  name: PubNub Functions:Packages API
  slug: pubnub-functions-packages-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Manage package and function revisions containing versioned function code.
  name: PubNub Functions:Revisions API
  slug: pubnub-functions-revisions-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Manage scheduled deployment events.
  name: PubNub Functions:Scheduled Events API
  slug: pubnub-functions-scheduled-events-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Encrypted secret key-value storage scoped to a keyset.
  name: PubNub Functions:Secrets Storage API
  slug: pubnub-functions-secrets-storage-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: '## Illuminate The PubNub Illuminate REST API provides programmatic access to create, manage, and monitor your real-time analytics and decision-making infrastructure. Use this API to define the data yo'
  name: PubNub Illuminate API
  slug: pubnub-illuminate-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: Access aggregated metrics and actionable analytics built from your PubNub data and usage. Retrieve channel, user, and message metrics across configurable time ranges and entity scopes. **Note:** API a
  name: PubNub Insights API
  slug: pubnub-insights-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: The Keyset API from PubNub, for keyset.
  name: PubNub Keyset API
  slug: pubnub-keyset-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: The Keyset:Push Credential API from PubNub, for keyset:push credential.
  name: PubNub Keyset:Push Credential API
  slug: pubnub-keyset-push-credential-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: The Keyset:Secret Key API from PubNub, for keyset:secret key.
  name: PubNub Keyset:Secret Key API
  slug: pubnub-keyset-secret-key-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: '## Messages This group of endpoints provides metadata about available event types in the PubNub platform. The Messages endpoints serve as a discovery API, helping you explore what events can be monito'
  name: PubNub Messages API
  slug: pubnub-messages-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: '## Overview PubNub''s OEM (Original Equipment Manufacturer) Customer API enables partners to manage their end customers and their access to PubNub resources. This API is designed for partners who want '
  name: PubNub OEM Customer API
  slug: pubnub-oem-customer-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: '## Route Inputs This group of endpoints allows you to manage route inputs in the Events & Actions system. Route Inputs represent event listeners - the entry point for data flowing into your event-driv'
  name: PubNub Route Inputs API
  slug: pubnub-route-inputs-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: '## Routers This group of endpoints allows you to manage routers within the Events & Actions system. Routers represent actions that direct message data from Route Inputs to appropriate destinations or '
  name: PubNub Routers API
  slug: pubnub-routers-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: '## Routes This group of endpoints allows you to manage routes in your PubNub account. Routes establish the complete data flow by connecting Route Inputs (event listeners) to Routers (actions). They de'
  name: PubNub Routes API
  slug: pubnub-routes-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: '# Usage API for retrieving usage metrics. ## Entity types Metrics can be queried based on different entity types: - account - application - keyset Coming soon: - customer, if you use Partner module yo'
  name: PubNub Usage API
  slug: pubnub-usage-api
artifact_total: 73
asyncapis:
- description: AsyncAPI description of PubNub's realtime subscribe surface — the event stream that delivers messages, signals, presence updates, file events, message-action events, and App Context (object) events to
  name: PubNub Realtime Streaming API
  slug: pubnub-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/pubnub/overlays/pubnub-admin-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pubnub-admin-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pubnub/agentic-access/pubnub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pubnub-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pubnub/conventions/pubnub-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pubnub-conventions.yml
- group: design
  href: https://artifacts.apis.io/pubnub/conventions/pubnub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pubnub-conventions.yml
- group: start
  href: https://artifacts.apis.io/pubnub/sandbox/pubnub-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pubnub-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pubnub.com/bug-bounty-policy/
- group: auth
  href: https://artifacts.apis.io/pubnub/security/pubnub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pubnub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pubnub/scopes/pubnub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pubnub-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.pubnub.com/docs/admin-api
- group: design
  href: https://artifacts.apis.io/pubnub/lifecycle/pubnub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pubnub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pubnub/errors/pubnub-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pubnub-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pubnub/errors/pubnub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pubnub-problem-types.yml
- group: build
  href: https://artifacts.apis.io/pubnub/mcp/pubnub-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pubnub-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/pubnub/rules/pubnub-rules.yml
  title: ''
  type: Spectral
  url: rules/pubnub-rules.yml
- group: design
  href: https://artifacts.apis.io/pubnub/rules/pubnub-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pubnub-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pubnub/json-ld/pubnub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pubnub-context.jsonld
- group: design
  href: https://artifacts.apis.io/pubnub/vocabulary/pubnub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pubnub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pubnub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pubnub/data-model/pubnub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pubnub-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pubnub/changelog/pubnub-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pubnub-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.pubnub.com/trust/
- group: auth
  href: https://artifacts.apis.io/pubnub/authentication/pubnub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pubnub-authentication.yml
- group: design
  href: https://artifacts.apis.io/pubnub/conformance/pubnub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pubnub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pubnub/llms/pubnub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pubnub-llms.txt
- group: agent
  href: https://artifacts.apis.io/pubnub/mcp/pubnub-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pubnub-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pubnub/well-known/pubnub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pubnub-well-known.yml
- group: other
  href: https://artifacts.apis.io/pubnub/hosts/pubnub-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pubnub-hosts.yml
- group: build
  href: https://artifacts.apis.io/pubnub/integrations/pubnub-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pubnub-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pubnub/vendors/pubnub-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pubnub-vendors.yml
- group: build
  href: https://artifacts.apis.io/pubnub/packages/pubnub-packages.yml
  title: ''
  type: SDKs
  url: packages/pubnub-packages.yml
- group: build
  href: https://artifacts.apis.io/pubnub/packages/pubnub-packages.yml
  title: ''
  type: Packages
  url: packages/pubnub-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pubnub.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.pubnub.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pubnub.com/privacy-policy/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.pubnub.com/docs/release-notes/basics
- group: docs
  title: ''
  type: APIReference
  url: https://www.pubnub.com/docs/sdks/rest-api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pubnub.com/docs/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/pubnub/security/pubnub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pubnub-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.pubnub.com/
- group: auth
  href: https://artifacts.apis.io/pubnub/security/pubnub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pubnub-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pubnub/skills
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pubnub
- group: start
  title: ''
  type: Portal
  url: https://www.pubnub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pubnub.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pubnub.com/pricing/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/pubnub
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pubnub.com/
- group: commercial
  href: https://artifacts.apis.io/pubnub/plans/pubnub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pubnub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pubnub/rate-limits/pubnub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pubnub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pubnub/finops/pubnub-finops.yml
  title: ''
  type: FinOps
  url: finops/pubnub-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.pubnub.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.pubnub.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pubnub/ai-plugin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pubnub.com/developers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pubnub
- group: start
  title: ''
  type: SignUp
  url: https://admin.pubnub.com/register
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/pubnub-api/pubnub-s-workspace/collection/l2hxvr2/pubnub-api
- group: company
  title: ''
  type: Partners
  url: https://www.pubnub.com/partners/
- group: other
  title: ''
  type: DataResidency
  url: https://www.pubnub.com/docs/privacy/overview
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pubnub.com/docs/privacy/overview
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.pubnub.com/trust/faq/
created: '2026-05-08'
description: PubNub provides hosted infrastructure for real-time messaging, used to build chat, presence, live events, IoT and device control. Clients publish and subscribe to channels over HTTP long polling on ps.pndsn.com, with presence, message persistence, file sharing, mobile push and user and channel metadata built on the same network. Functions run JavaScript on events, and the Admin API manages apps, keysets, usage and analytics. PubNub publishes SDKs for web, mobile, server and embedded languages and an MCP server. Plans are Free, Intro, Growth and Pro; Pro is custom pricing.
finops:
- has_sources: true
  method: generated
  name: PubNub Finops
  primary_unit: ''
  service_category: Realtime Infrastructure
  slug: pubnub-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pubnub.png
json_schemas:
- name: BusinessObject
  property_count: 16
  slug: pubnub-business-object
- name: DecisionDto
  property_count: 15
  slug: pubnub-decision-dto
- name: DecisionEditDto
  property_count: 14
  slug: pubnub-decision-edit-dto
- name: Decision
  property_count: 25
  slug: pubnub-decision
- name: GetV2DatasyncSubkeysSubkeyEntityClassesEntityclassVersionsEn
  property_count: 2
  slug: pubnub-get-v2-datasync-subkeys-subkey-entity-classes-entityclass-versions-en
- name: GetV2DatasyncSubkeysSubkeyRelationshipClassesRelationshipcla
  property_count: 2
  slug: pubnub-get-v2-datasync-subkeys-subkey-relationship-classes-relationshipcla
- name: GetV2KeysetsResponse
  property_count: 3
  slug: pubnub-get-v2-keysets-response
- name: MetricDto
  property_count: 8
  slug: pubnub-metric-dto
- name: Metric
  property_count: 10
  slug: pubnub-metric
- name: PostV2KeysetsRequest
  property_count: 2
  slug: pubnub-post-v2-keysets-request
jsonld:
- class_count: 120
  name: Pubnub Context
  property_count: 219
  slug: pubnub-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pubnub.com over streamable HTTP requiring OAuth; 17 tools listed.
  name: PubNub MCP Server
  slug: pubnub
modified: '2026-12-24'
name: PubNub
nav: Providers
network: true
overview: 'PubNub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including REST API, App API, Audit Log API, and 23 more. Tagged areas include Real-Time, Pub/Sub, IoT, Messaging, and Chat.


  The PubNub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  PubNub''s developer surface includes sandbox, changelog, authentication, support, release notes, API reference, getting-started guide, and 54 more developer resources.'
plans:
- name: PubNub Plans Pricing
  plan_count: 4
  slug: pubnub-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 7
  name: PubNub Network Limits
  slug: pubnub-network-limits
- limit_count: 1
  name: PubNub Rate Limits
  slug: pubnub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: PubNub — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: pubnub-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PubNub API Rules
  rule_count: 54
  severity_counts:
    error: 35
    hint: 0
    info: 6
    warn: 13
  slug: pubnub-rules
scopes:
- name: PubNub Scopes
  scope_count: 4
  slug: pubnub-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 78.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.12
      facet: regulatory
      mean: 15.1
      score: 55.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 70.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.44
  coverage:
    artifact_dirs: 35
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 31.3
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 74.7
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 78.6
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/pubnub/pubnub-2026-06-20T192250.png
security:
- kind: authentication
  name: PubNub Authentication
  slug: pubnub-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: PubNub Domain Security
  slug: pubnub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PubNub Vulnerability Disclosure
  slug: pubnub-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: PubNub Trust Center
  slug: pubnub-trust-center
  summary_line: ISO 27001, SOC 2 Type II, SOC 3, HIPAA, GDPR, CCPA, EU-U.S. Data Privacy Framework
skill_count: 22
skills:
- name: pubnub-app-context
  slug: pubnub-app-context
- name: pubnub-app-developer
  slug: pubnub-app-developer
- name: pubnub-chat
  slug: pubnub-chat
- name: pubnub-choose-docs-path
  slug: pubnub-choose-docs-path
- name: pubnub-events-and-actions
  slug: pubnub-events-and-actions
- name: pubnub-functions
  slug: pubnub-functions
- name: pubnub-history
  slug: pubnub-history
- name: pubnub-illuminate
  slug: pubnub-illuminate
- name: pubnub-keyset-management
  slug: pubnub-keyset-management
- name: pubnub-live-auctions
  slug: pubnub-live-auctions
- name: pubnub-live-betting-casino
  slug: pubnub-live-betting-casino
- name: pubnub-live-sport-updates
  slug: pubnub-live-sport-updates
- name: pubnub-live-stock-quote-updates
  slug: pubnub-live-stock-quote-updates
- name: pubnub-live-voting
  slug: pubnub-live-voting
- name: pubnub-multiplayer-gaming
  slug: pubnub-multiplayer-gaming
- name: pubnub-observability
  slug: pubnub-observability
- name: pubnub-order-delivery-driver
  slug: pubnub-order-delivery-driver
- name: pubnub-presence
  slug: pubnub-presence
- name: pubnub-reliability
  slug: pubnub-reliability
- name: pubnub-scale
  slug: pubnub-scale
- name: pubnub-security
  slug: pubnub-security
- name: pubnub-telemedicine
  slug: pubnub-telemedicine
slug: pubnub
tags:
- Real-Time
- Pub/Sub
- IoT
- Messaging
- Chat
- Presence
- Functions
website: https://www.pubnub.com/
---
