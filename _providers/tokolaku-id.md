---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Tokolaku Agentic Access
  operation_count: 16
  slug: tokolaku-id-agentic-access
  summary_line: 16 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tokolaku.id
  baseurl_source: declared
  description: Channel resmi & mode routing pesan masuk — sesi login.
  name: Tokolaku Channels API
  slug: tokolaku-id-channels-api
- baseURL: https://api.tokolaku.id
  baseurl_source: declared
  description: Endpoint MCP (Model Context Protocol) — colok Tokolaku ke Claude/AI agent sebagai tool server. Transport Streamable HTTP (stateless), payload JSON-RPC 2.0.
  name: Tokolaku MCP API
  slug: tokolaku-id-mcp-api
- baseURL: https://api.tokolaku.id
  baseurl_source: declared
  description: Endpoint publik (Bearer secret key) untuk membalas & mengirim pesan.
  name: Tokolaku Messaging API
  slug: tokolaku-id-messaging-api
- baseURL: https://api.tokolaku.id
  baseurl_source: declared
  description: Sub-akun (bisnis klien) & API key — sesi login.
  name: Tokolaku Sub-accounts & Keys API
  slug: tokolaku-id-sub-accounts-keys-api
- baseURL: https://api.tokolaku.id
  baseurl_source: declared
  description: Paket developer (sandbox/pro) — sesi login.
  name: Tokolaku Subscription API
  slug: tokolaku-id-subscription-api
- baseURL: https://api.tokolaku.id
  baseurl_source: declared
  description: Registrasi endpoint webhook penerima event — sesi login.
  name: Tokolaku Webhooks API
  slug: tokolaku-id-webhooks-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/tokolaku-id/capabilities/tokolaku-id-capability-edges.yml
  title: Tokolaku Business Capability Map
  type: CapabilityMap
  url: capabilities/tokolaku-id-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tokolaku-id/agentic-access/tokolaku-id-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tokolaku-id-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tokolaku-id/rules/tokolaku-id-rules.yml
  title: ''
  type: Spectral
  url: rules/tokolaku-id-rules.yml
- group: design
  href: https://artifacts.apis.io/tokolaku-id/json-ld/tokolaku-id-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tokolaku-id-context.jsonld
- group: design
  href: https://artifacts.apis.io/tokolaku-id/vocabulary/tokolaku-id-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tokolaku-id-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tokolaku-id/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tokolaku-id/data-model/tokolaku-id-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tokolaku-id-data-model.yml
- group: design
  href: https://artifacts.apis.io/tokolaku-id/errors/tokolaku-id-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tokolaku-id-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tokolaku-id/conformance/tokolaku-id-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tokolaku-id-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tokolaku-id/llms/tokolaku-id-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokolaku-id-llms.txt
- group: agent
  href: https://artifacts.apis.io/tokolaku-id/well-known/tokolaku-id-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tokolaku-id-well-known.yml
- group: other
  href: https://artifacts.apis.io/tokolaku-id/hosts/tokolaku-id-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tokolaku-id-hosts.yml
- group: other
  href: https://artifacts.apis.io/tokolaku-id/vendors/tokolaku-id-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tokolaku-id-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://tokolaku.id/status
- group: start
  title: ''
  type: Login
  url: https://tokolaku.id/login
- group: docs
  title: ''
  type: Documentation
  url: https://tokolaku.id/docs
- group: company
  title: ''
  type: Blog
  url: https://tokolaku.id/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tokolaku.id</dd
- group: docs
  title: ''
  type: APIReference
  url: https://tokolaku.id/api-docs
- group: auth
  href: https://artifacts.apis.io/tokolaku-id/authentication/tokolaku-id-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tokolaku-id-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tokolaku-id/security/tokolaku-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokolaku-id-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokolaku.id/
created: '2026-11-26'
description: Tokolaku provides an omnichannel chatbot platform for Indonesian UMKM, enabling WhatsApp, Instagram, and Messenger communication, automated order handling, inventory management, and AI‑assisted customer support. The service offers templates, analytics, and integration with Meta APIs, targeting small businesses to streamline sales and support without coding.
image: https://tokolaku.id/brand/og-tokolaku.png
json_schemas:
- name: Channel
  property_count: 5
  slug: tokolaku-id-channel
- name: McpJsonRpcRequest
  property_count: 4
  slug: tokolaku-id-mcp-json-rpc-request
- name: McpJsonRpcResponse
  property_count: 4
  slug: tokolaku-id-mcp-json-rpc-response
- name: MessageRequest
  property_count: 5
  slug: tokolaku-id-message-request
- name: MessageResponse
  property_count: 7
  slug: tokolaku-id-message-response
- name: WebhookCreateRequest
  property_count: 3
  slug: tokolaku-id-webhook-create-request
jsonld:
- class_count: 20
  name: Tokolaku Id Context
  property_count: 45
  slug: tokolaku-id-context
layout: provider
modified: '2026-11-26'
name: Tokolaku
nav: Providers
network: true
overview: 'Tokolaku publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Channels API, MCP API, Messaging API, and 3 more. Tagged areas include Company, Chatbots, Omnichannel, UMKM, and Indonesia.


  The Tokolaku catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tokolaku''s developer surface includes documentation, engineering blog, API reference, authentication, and 18 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Tokolaku API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 5
  slug: tokolaku-id-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 17.9
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.41
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 75.7
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tokolaku Authentication
  slug: tokolaku-id-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Tokolaku Domain Security
  slug: tokolaku-id-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tokolaku-id
tags:
- Company
- Chatbots
- Omnichannel
- UMKM
- Indonesia
- Automation
website: https://tokolaku.id/
---
