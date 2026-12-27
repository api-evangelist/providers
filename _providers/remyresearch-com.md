---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    auth_clarity: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP (Machine-Readable Catalog Protocol) for AI assistants, documented at the developer portal.
  name: Remy Research MCP
  slug: remy-research-mcp
- description: 'Remy Research API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Remy Research API
  slug: remyresearch-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/remyresearch-com/capabilities/remyresearch-com-capability-edges.yml
  title: Remy Research Business Capability Map
  type: CapabilityMap
  url: capabilities/remyresearch-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/remyresearch-com/plans/remyresearch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remyresearch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/remyresearch-com/rules/remyresearch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/remyresearch-com-rules.yml
- group: design
  href: https://artifacts.apis.io/remyresearch-com/json-ld/remyresearch-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/remyresearch-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/remyresearch-com/vocabulary/remyresearch-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/remyresearch-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/remyresearch-com/data-model/remyresearch-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/remyresearch-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/remyresearch-com/security/remyresearch-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/remyresearch-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/remyresearch-com/conformance/remyresearch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/remyresearch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/remyresearch-com/llms/remyresearch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remyresearch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/remyresearch-com/mcp/remyresearch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/remyresearch-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/remyresearch-com/well-known/remyresearch-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/remyresearch-com-security.txt
- group: agent
  href: https://artifacts.apis.io/remyresearch-com/well-known/remyresearch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remyresearch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/remyresearch-com/hosts/remyresearch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remyresearch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/remyresearch-com/vendors/remyresearch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remyresearch-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://remyresearch.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://remyresearch.com/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remyresearch.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://remyresearch.com/developers/mcp
- group: auth
  href: https://artifacts.apis.io/remyresearch-com/security/remyresearch-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/remyresearch-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/remyresearch-com/security/remyresearch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remyresearch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remyresearch.com/
coverage:
  checked: '2026-11-23'
  detail: Developer portal only documents MCP without exposing a public API spec.
  evidence:
  - status: 405
    url: https://remyresearch.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Remy Research is a Dubai‑based supplier of research‑use‑only peptides and laboratory materials. It provides in‑vitro research peptides, batch evidence, and related consumables for scientists, with a focus on quality‑verified products and transparent documentation.
image: https://remyresearch.com/og-home-2026.png?v=8
json_schemas:
- name: GetApiOrderingProductsResponse
  property_count: 2
  slug: remyresearch-com-get-api-ordering-products-response
- name: GetApiOrderingQuoteResponse
  property_count: 4
  slug: remyresearch-com-get-api-ordering-quote-response
- name: PostApiOrderingCheckoutRequest
  property_count: 5
  slug: remyresearch-com-post-api-ordering-checkout-request
- name: PostApiOrderingCheckoutResponse
  property_count: 2
  slug: remyresearch-com-post-api-ordering-checkout-response
- name: PostApiOrderingQuoteRequest
  property_count: 4
  slug: remyresearch-com-post-api-ordering-quote-request
- name: PostApiOrderingQuoteResponse
  property_count: 5
  slug: remyresearch-com-post-api-ordering-quote-response
jsonld:
- class_count: 6
  name: Remyresearch Com Context
  property_count: 11
  slug: remyresearch-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at remyresearch.com.
  name: Remy Research MCP Server
  slug: remyresearch-com-mcp-yml
modified: '2026-11-23'
name: Remy Research
nav: Providers
network: true
overview: 'Remy Research is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Peptides, Research, Dubai, and Laboratory.


  The Remy Research catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Remy Research Plans Pricing
  plan_count: 7
  slug: remyresearch-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Remy Research API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: remyresearch-com-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 30.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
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
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remy Research Domain Security
  slug: remyresearch-com-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Remy Research Vulnerability Disclosure
  slug: remyresearch-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: remyresearch-com
tags:
- Company
- Peptides
- Research
- Dubai
- Laboratory
website: https://remyresearch.com/
---
