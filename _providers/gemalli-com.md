---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Gemalli API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Gemalli API
  slug: gemalli-com-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/gemalli-com/capabilities/gemalli-com-capability-edges.yml
  title: Gemalli Business Capability Map
  type: CapabilityMap
  url: capabilities/gemalli-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/gemalli-com/plans/gemalli-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gemalli-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gemalli-com/rules/gemalli-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gemalli-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gemalli-com/json-ld/gemalli-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gemalli-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gemalli-com/vocabulary/gemalli-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gemalli-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gemalli-com/data-model/gemalli-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gemalli-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gemalli-com/conformance/gemalli-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gemalli-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gemalli-com/llms/gemalli-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gemalli-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gemalli-com/a2a/gemalli-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gemalli-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gemalli-com/mcp/gemalli-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gemalli-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gemalli-com/well-known/gemalli-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gemalli-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gemalli-com/hosts/gemalli-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gemalli-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gemalli.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gemalli.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gemalli.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://gemalli.com/en/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gemalli.com/en/developers
- group: company
  title: ''
  type: Blog
  url: https://gemalli.com/en/@ykturkuaz/about/blog/ykturkuaz-sulphuric-acid
- group: start
  title: ''
  type: GettingStarted
  url: https://gemalli.com/en/developers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://doc.gemalli.com/
- group: docs
  title: ''
  type: APIReference
  url: https://gemalli.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/gemalli-com/security/gemalli-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gemalli-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gemalli.com/
created: '2026-11-09'
description: Gemalli is a global B2B trade platform that unites manufacturers, buyers, logistics providers, customs brokers, lawyers, and finance professionals in a single AI‑enhanced ecosystem. Launched in 2026, it offers AI‑driven DealGem chat, multilingual support, and tools for direct deal making across 40+ countries, facilitating secure transactions and compliance.
image: https://gemalli.com/og-default.jpg?v=2
json_schemas:
- name: PostApiMcpRequest
  property_count: 3
  slug: gemalli-com-post-api-mcp-request
- name: PostApiRestCheckSanctionsRequest
  property_count: 2
  slug: gemalli-com-post-api-rest-check-sanctions-request
- name: PostApiRestCheckSanctionsResponse
  property_count: 1
  slug: gemalli-com-post-api-rest-check-sanctions-response
jsonld:
- class_count: 3
  name: Gemalli Com Context
  property_count: 6
  slug: gemalli-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at gemalli.com.
  name: Gemalli MCP Server
  slug: gemalli-com-mcp-yml
modified: '2026-11-09'
name: Gemalli
nav: Providers
network: true
overview: 'Gemalli is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Trade, Artificial Intelligence, International, and Marketplace.


  The Gemalli catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gemalli''s developer surface includes pricing, engineering blog, getting-started guide, documentation, API reference, and 18 more developer resources.'
plans:
- name: Gemalli Plans Pricing
  plan_count: 3
  slug: gemalli-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Gemalli API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: gemalli-com-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 34.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.49
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 35.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gemalli-com/gemalli-com-2026-12-08T211527.png
security:
- kind: domain-security
  name: Gemalli Domain Security
  slug: gemalli-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gemalli-com
tags:
- B2B
- Trade
- Artificial Intelligence
- International
- Marketplace
- Company
website: https://gemalli.com/
---
