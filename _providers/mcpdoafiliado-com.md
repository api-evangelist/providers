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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API REST providing endpoints for affiliate link generation and product search, authenticated via X-API-Key.
  name: MCP do Afiliado API
  slug: mcp-do-afiliado-api
- description: 'MCP do Afiliado API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MCP do Afiliado API
  slug: mcpdoafiliado-com-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/mcpdoafiliado-com/rules/mcpdoafiliado-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpdoafiliado-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mcpdoafiliado-com/json-ld/mcpdoafiliado-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcpdoafiliado-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcpdoafiliado-com/vocabulary/mcpdoafiliado-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcpdoafiliado-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mcpdoafiliado-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mcpdoafiliado-com/data-model/mcpdoafiliado-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcpdoafiliado-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mcpdoafiliado-com/security/mcpdoafiliado-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mcpdoafiliado-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcpdoafiliado-com/authentication/mcpdoafiliado-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcpdoafiliado-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mcpdoafiliado-com/conformance/mcpdoafiliado-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpdoafiliado-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpdoafiliado-com/llms/mcpdoafiliado-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpdoafiliado-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mcpdoafiliado-com/well-known/mcpdoafiliado-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mcpdoafiliado-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mcpdoafiliado-com/well-known/mcpdoafiliado-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpdoafiliado-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpdoafiliado-com/hosts/mcpdoafiliado-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpdoafiliado-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpdoafiliado-com/vendors/mcpdoafiliado-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpdoafiliado-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://mcpdoafiliado.com/login
- group: auth
  href: https://artifacts.apis.io/mcpdoafiliado-com/security/mcpdoafiliado-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcpdoafiliado-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcpdoafiliado-com/security/mcpdoafiliado-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpdoafiliado-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpdoafiliado.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mcpdoafiliado.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mcpdoafiliado.com/docs/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpdoafiliado.com/privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpdoafiliado.com/termos
- group: agent
  title: ''
  type: LLMsIndex
  url: https://mcpdoafiliado.com/llms.txt
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mcpdoafiliado.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-18'
  detail: API documentation page renders via JavaScript, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://mcpdoafiliado.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MCP do Afiliado provides a free MCP (Multi‑Channel Publisher) service that lets users generate affiliate links for major marketplaces such as Shopee, AliExpress, Amazon, Mercado Livre, Magalu, Awin, Rakuten and CityAds directly within AI chat interfaces like Claude, ChatGPT, Cursor, and VS Code. Users create a free account, add their marketplace credentials, and then request link conversion or product search via simple HTTP endpoints, receiving JSON responses with tracking information. The platform offers four read‑only tools, supports up to 150 links per call, and operates without credit‑card requirements or paid plans.
image: https://mcpdoafiliado.com/og.png
json_schemas:
- name: PostApiV1ConvertLinksRequest
  property_count: 1
  slug: mcpdoafiliado-com-post-api-v1-convert-links-request
- name: PostApiV1ProductRequest
  property_count: 2
  slug: mcpdoafiliado-com-post-api-v1-product-request
- name: PostApiV1SearchProductsRequest
  property_count: 4
  slug: mcpdoafiliado-com-post-api-v1-search-products-request
jsonld:
- class_count: 3
  name: Mcpdoafiliado Com Context
  property_count: 7
  slug: mcpdoafiliado-com-context
layout: provider
modified: '2026-11-18'
name: MCP do Afiliado
nav: Providers
network: true
overview: 'MCP do Afiliado is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Affiliates, Artificial Intelligence, E-Commerce, Marketing, and Free.


  The MCP do Afiliado catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MCP do Afiliado''s developer surface includes authentication, documentation, API reference, and 20 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: MCP do Afiliado API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: mcpdoafiliado-com-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 29.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 31.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpdoafiliado-com/mcpdoafiliado-com-2026-12-08T230433.png
security:
- kind: authentication
  name: MCP do Afiliado Authentication
  slug: mcpdoafiliado-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MCP do Afiliado Domain Security
  slug: mcpdoafiliado-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MCP do Afiliado Vulnerability Disclosure
  slug: mcpdoafiliado-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mcpdoafiliado-com
tags:
- Affiliates
- Artificial Intelligence
- E-Commerce
- Marketing
- Free
website: https://mcpdoafiliado.com/
---
