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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-20'
api_count: 5
apis:
- baseURL: https://ps.pndsn.com
  baseurl_source: declared
  description: Single REST surface for publish, subscribe (long-poll), presence, history, signal, and App Context. Pub/Sub key authentication. SDKs available for 50+ languages and platforms.
  name: PubNub REST API
  slug: rest-api
- description: Edge serverless functions executed on PubNub's network in response to messages, presence events, or HTTP triggers.
  name: PubNub Functions
  slug: functions-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: PubNub Admin API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: PubNub Admin API
  slug: admin-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: PubNub analytics API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: PubNub analytics API
  slug: analytics-api
- baseURL: https://admin-api.pubnub.com
  baseurl_source: declared
  description: PubNub core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: PubNub core API
  slug: core-api
artifact_total: 42
asyncapis:
- description: AsyncAPI description of PubNub's realtime subscribe surface — the event stream that delivers messages, signals, presence updates, file events, message-action events, and App Context (object) events to
  name: PubNub Realtime Streaming API
  slug: pubnub-asyncapi
common:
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
  type: Hosts
  url: hosts/pubnub-hosts.yml
- group: build
  href: https://artifacts.apis.io/pubnub/integrations/pubnub-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pubnub-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pubnub/vendors/pubnub-vendors.yml
  title: ''
  type: Vendors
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
  type: ChangeLog
  url: https://www.pubnub.com/docs/sdks/java/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.pubnub.com/docs/sdks/java/api-reference/misc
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
coverage:
  checked: '2026-12-09'
  detail: PubNub provides markdown documentation at https://www.pubnub.com/docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.pubnub.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-08'
description: PubNub provides a real‑time data streaming and messaging platform that enables developers to build interactive, low‑latency experiences such as chat, presence, IoT telemetry, live dashboards, and push notifications. Its globally distributed network delivers messages over WebSockets, long‑polling, and server‑side functions, supporting over a billion devices. The service offers SDKs for dozens of languages, a REST API at ps.pndsn.com, and edge‑compute Functions that can transform or route data in response to events. PubNub’s security model uses publish/subscribe key pairs and optional access‑control lists, allowing fine‑grained permissions for each application and channel.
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
- name: GetV2DatasyncSubkeysSubkeyEntityClassesEntityclassVersionsEn
  property_count: 2
  slug: pubnub-get-v2-datasync-subkeys-subkey-entity-classes-entityclass-versions-en
- name: GetV2DatasyncSubkeysSubkeyRelationshipClassesRelationshipcla
  property_count: 2
  slug: pubnub-get-v2-datasync-subkeys-subkey-relationship-classes-relationshipcla
- name: GetV2KeysetsResponse
  property_count: 3
  slug: pubnub-get-v2-keysets-response
- name: PostV2KeysetsRequest
  property_count: 2
  slug: pubnub-post-v2-keysets-request
jsonld:
- class_count: 4
  name: Pubnub Context
  property_count: 7
  slug: pubnub-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pubnub.com over HTTP.
  name: PubNub MCP Server
  slug: pubnub
modified: '2026-05-29'
name: PubNub
nav: Providers
network: true
overview: 'PubNub is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including REST API, Admin API, analytics API, and 2 more. Tagged areas include Real-Time, WebSocket, Pub/Sub, IoT, and Messaging.


  The PubNub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  PubNub''s developer surface includes changelog, authentication, support, API reference, getting-started guide, developer portal, documentation, and 33 more developer resources.'
plans:
- name: PubNub Plans Pricing
  plan_count: 6
  slug: pubnub-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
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
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: PubNub API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 2
  slug: pubnub-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 45.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 32.0
    developer_ergonomics: 64.5
    discoverability: 80.0
    operational_transparency: 40.5
  previous_composite: 47.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pubnub/pubnub-2026-06-20T192250.png
security:
- kind: authentication
  name: PubNub Authentication
  slug: pubnub-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PubNub Domain Security
  slug: pubnub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PubNub Trust Center
  slug: pubnub-trust-center
  summary_line: SOC 2, HIPAA, GDPR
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
- WebSocket
- Pub/Sub
- IoT
- Messaging
- Chat
- Presence
- Functions
website: https://www.pubnub.com/
---
