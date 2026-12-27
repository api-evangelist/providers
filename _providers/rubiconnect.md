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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: RubiConnect Agentic Access
  operation_count: 5
  slug: rubiconnect-agentic-access
  summary_line: 5 operations · 4 acting · 1 human-in-the-loop
api_count: 4
apis:
- description: Hosted MCP server exposing 26 tools for messaging, templates, campaigns, agents, analytics, and media. Auth via OAuth 2.1 (mandatory S256 PKCE, RFC 7591 dynamic client registration) or API key.
  name: RubiConnect MCP Server
  slug: rubiconnect-mcp-server
- baseURL: https://console.rubiconnect.com/api/v1
  baseurl_source: declared
  description: The Campaigns API from RubiConnect — 1 operation(s) for campaigns.
  name: RubiConnect Campaigns API
  slug: rubiconnect-campaigns-api
- baseURL: https://console.rubiconnect.com/api/v1
  baseurl_source: declared
  description: The Capabilities API from RubiConnect — 1 operation(s) for capabilities.
  name: RubiConnect Capabilities API
  slug: rubiconnect-capabilities-api
- baseURL: https://console.rubiconnect.com/api/v1
  baseurl_source: declared
  description: The Messages API from RubiConnect — 1 operation(s) for messages.
  name: RubiConnect Messages API
  slug: rubiconnect-messages-api
- baseURL: https://console.rubiconnect.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from RubiConnect — 1 operation(s) for webhooks.
  name: RubiConnect Webhooks API
  slug: rubiconnect-webhooks-api
- baseURL: https://console.rubiconnect.com/api/v1
  baseurl_source: declared
  description: The Flows API from RubiConnect — triggerFlow starts a conversation flow for a recipient and injects custom parameters into the flow context for template interpolation and conditional routing.
  name: RubiConnect Flows API
  slug: rubiconnect-flows-api
artifact_total: 29
asyncapis:
- description: ''
  name: Rubiconnect Webhooks
  slug: rubiconnect-webhooks
common:
- group: other
  href: https://artifacts.apis.io/rubiconnect/capabilities/rubiconnect-capability-edges.yml
  title: RubiConnect Business Capability Map
  type: CapabilityMap
  url: capabilities/rubiconnect-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/rubiconnect/conventions/rubiconnect-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rubiconnect-conventions.yml
- group: agent
  href: https://artifacts.apis.io/rubiconnect/agentic-access/rubiconnect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rubiconnect-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rubiconnect/rules/rubiconnect-rules.yml
  title: ''
  type: Spectral
  url: rules/rubiconnect-rules.yml
- group: design
  href: https://artifacts.apis.io/rubiconnect/json-ld/rubiconnect-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rubiconnect-context.jsonld
- group: design
  href: https://artifacts.apis.io/rubiconnect/vocabulary/rubiconnect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rubiconnect-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/rubiconnect/hosts/rubiconnect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rubiconnect-hosts.yml
- group: other
  href: https://artifacts.apis.io/rubiconnect/overlays/rubiconnect-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rubiconnect-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.rubiconnect.com/en
- group: auth
  href: https://artifacts.apis.io/rubiconnect/security/rubiconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rubiconnect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rubiconnect/authentication/rubiconnect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rubiconnect-authentication.yml
- group: agent
  href: https://artifacts.apis.io/rubiconnect/well-known/rubiconnect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rubiconnect-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rubiconnect/scopes/rubiconnect-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rubiconnect-scopes.yml
- group: design
  href: https://artifacts.apis.io/rubiconnect/conformance/rubiconnect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rubiconnect-conformance.yml
- group: design
  href: https://artifacts.apis.io/rubiconnect/errors/rubiconnect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rubiconnect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rubiconnect/data-model/rubiconnect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rubiconnect-data-model.yml
- group: design
  href: https://artifacts.apis.io/rubiconnect/conventions/rubiconnect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rubiconnect-conventions.yml
- group: design
  href: https://artifacts.apis.io/rubiconnect/lifecycle/rubiconnect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rubiconnect-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/rubiconnect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/rubiconnect/plans/rubiconnect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rubiconnect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rubiconnect/rate-limits/rubiconnect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rubiconnect-rate-limits.yml
- group: start
  title: ''
  type: SignUp
  url: https://console.rubiconnect.com/en?view=signUp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rubiconnect.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rubiconnect.com/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://rubiconnect.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zarelan/rubiconnect-mcp
- group: docs
  title: ''
  type: Documentation
  url: https://rubiconnect.com/en/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://rubiconnect.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://console.rubiconnect.com
created: '2026-09-15'
description: RubiConnect provides an enterprise‑grade CPaaS platform enabling businesses to engage customers via official Google RCS Business Messaging, WhatsApp Business API, SMS, and AI‑driven conversational agents. The service offers rich, interactive, automated conversations across favourite channels, with tools for messaging, campaigns, templates, analytics, and a hosted MCP server exposing a public OpenAPI contract.
image: https://www.rubiconnect.com/logo.png
json_schemas:
- name: CapabilityCheckRequest
  property_count: 2
  slug: rubiconnect-capability-check-request
- name: CapabilityCheckResponse
  property_count: 6
  slug: rubiconnect-capability-check-response
- name: CreateCampaignRequest
  property_count: 10
  slug: rubiconnect-create-campaign-request
- name: CreateCampaignResponse
  property_count: 5
  slug: rubiconnect-create-campaign-response
- name: GetCampaignResponse
  property_count: 2
  slug: rubiconnect-get-campaign-response
- name: MessageReceivedEvent
  property_count: 4
  slug: rubiconnect-message-received-event
- name: MessageStatusUpdatedEvent
  property_count: 4
  slug: rubiconnect-message-status-updated-event
- name: SendMessageRequest
  property_count: 10
  slug: rubiconnect-send-message-request
- name: SendMessageResponse
  property_count: 5
  slug: rubiconnect-send-message-response
- name: TriggerFlowRequest
  property_count: 0
  slug: rubiconnect-trigger-flow-request
- name: TriggerFlowResponse
  property_count: 0
  slug: rubiconnect-trigger-flow-response
jsonld:
- class_count: 10
  name: Rubiconnect Context
  property_count: 30
  slug: rubiconnect-context
layout: provider
mcp_servers:
- description: Official first-party MCP server for the RubiConnect RCS Business Messaging and WhatsApp Business platform, with read-only and write tools spanning capability checks, messaging, inbox, templates and fo
  name: RubiConnect MCP Server
  slug: rubiconnect-mcp-server
modified: '2026-12-05'
name: RubiConnect
nav: Providers
network: true
overview: 'RubiConnect publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Campaigns API, Capabilities API, Messages API, and 3 more. Tagged areas include CPaaS, Communications APIs, Business Messaging, RCS, and WhatsApp Business.


  The RubiConnect catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RubiConnect''s developer surface includes authentication, signup flow, engineering blog, documentation, pricing, and 24 more developer resources.'
plans:
- name: RubiConnect Plans Pricing
  plan_count: 6
  slug: rubiconnect-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: RubiConnect Rate Limits
  slug: rubiconnect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: RubiConnect API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 4
    warn: 1
  slug: rubiconnect-rules
scopes:
- name: RubiConnect Scopes
  scope_count: 3
  slug: rubiconnect-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 20.4
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.14
  coverage:
    artifact_dirs: 34
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 25.0
    discoverability: 73.3
    operational_transparency: 11.9
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rubiconnect/rubiconnect-2026-10-11T125452.png
security:
- kind: authentication
  name: RubiConnect Authentication
  slug: rubiconnect-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: RubiConnect Domain Security
  slug: rubiconnect-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: launch-broadcast-campaign
  slug: rubiconnect-run-campaign
  url: https://artifacts.apis.io/rubiconnect/skills/rubiconnect-run-campaign.md
- name: send-rcs-or-whatsapp-message
  slug: rubiconnect-send-message
  url: https://artifacts.apis.io/rubiconnect/skills/rubiconnect-send-message.md
slug: rubiconnect
tags:
- CPaaS
- Communications APIs
- Business Messaging
- RCS
- WhatsApp Business
- SMS
- Marketing & Campaigns
- Conversational AI
- MCP
- AI Agents
website: https://www.rubiconnect.com/en
---
