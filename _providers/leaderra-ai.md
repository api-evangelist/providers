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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Credits API from Leaderra, for credits.
  name: Leaderra Credits API
  slug: leaderra-ai-credits-api
- description: The Reveal API from Leaderra, for reveal.
  name: Leaderra Reveal API
  slug: leaderra-ai-reveal-api
- description: The Search API from Leaderra, for search.
  name: Leaderra Search API
  slug: leaderra-ai-search-api
- description: The Signals API from Leaderra, for signals.
  name: Leaderra Signals API
  slug: leaderra-ai-signals-api
artifact_total: 16
common:
- group: commercial
  href: https://artifacts.apis.io/leaderra-ai/plans/leaderra-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leaderra-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/leaderra-ai/llms/leaderra-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leaderra-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/leaderra-ai/mcp/leaderra-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leaderra-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/leaderra-ai/hosts/leaderra-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leaderra-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/leaderra-ai/vendors/leaderra-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leaderra-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://leaderra.ai/login
- group: auth
  href: https://artifacts.apis.io/leaderra-ai/security/leaderra-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaderra-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leaderra.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://leaderra.ai/product
- group: start
  title: ''
  type: GettingStarted
  url: https://leaderra.ai/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://leaderra.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leaderra.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leaderra.ai/privacy
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.leaderra.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Leaderra provides an AI-powered appointment setting platform that automates lead follow‑up across email, phone, WhatsApp, iMessage and SMS. By combining technology with human setters, it ensures leads are warmed, qualified and booked into calendars, allowing sales teams to focus on closing. The service offers pay‑per‑meeting pricing, integrates with existing CRMs, and targets B2B sales teams, marketers, agencies, real‑estate professionals, and consultants.
image: https://leaderra.ai/opengraph-image?8ab3c09d66b30ec3
json_schemas:
- name: GetV1CreditsResponse
  property_count: 2
  slug: leaderra-ai-get-v1-credits-response
- name: PostApiV1RevealRequest
  property_count: 2
  slug: leaderra-ai-post-api-v1-reveal-request
- name: PostApiV1RevealResponse
  property_count: 4
  slug: leaderra-ai-post-api-v1-reveal-response
- name: PostApiV1SearchResponse
  property_count: 2
  slug: leaderra-ai-post-api-v1-search-response
- name: PostV1RevealResponse
  property_count: 3
  slug: leaderra-ai-post-v1-reveal-response
- name: PostV1SearchResponse
  property_count: 2
  slug: leaderra-ai-post-v1-search-response
jsonld:
- class_count: 10
  name: Leaderra Ai Context
  property_count: 15
  slug: leaderra-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at leaderra.ai requiring an API key.
  name: Leaderra MCP Server
  slug: leaderra-ai-mcp-yml
modified: '2026-11-15'
name: Leaderra
nav: Providers
network: true
overview: 'Leaderra is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Credits API, Reveal API, Search API, and 1 more. Tagged areas include Artificial Intelligence, Sales, Appointment-Setting, Lead Generation, and B2B.


  The Leaderra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Leaderra''s developer surface includes documentation, getting-started guide, pricing, and 10 more developer resources.'
plans:
- name: Leaderra Plans Pricing
  plan_count: 2
  slug: leaderra-ai-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Leaderra API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: leaderra-ai-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.32
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 8.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 21.3
    developer_ergonomics: 20.9
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 29.3
  provenance:
    conformance: first-party
    contracts:
      callable: 16.7
      derived: 5
      marker_coverage: 83.3
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leaderra-ai/leaderra-ai-2026-12-08T224117.png
security:
- kind: authentication
  name: Leaderra Authentication
  slug: leaderra-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Leaderra Domain Security
  slug: leaderra-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leaderra-ai
tags:
- Artificial Intelligence
- Sales
- Appointment-Setting
- Lead Generation
- B2B
website: https://leaderra.ai/
---
