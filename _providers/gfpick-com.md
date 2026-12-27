---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: GF Pick Agentic Access
  operation_count: 9
  slug: gfpick-com-agentic-access
  summary_line: 9 operations · 9 acting
api_count: 2
apis:
- baseURL: https://api.gfpick.com
  baseurl_source: declared
  description: The gcc API from GF Pick — 5 operation(s) for gcc.
  name: GF Pick Gcc API
  slug: gfpick-com-gcc-api
- baseURL: https://api.gfpick.com
  baseurl_source: declared
  description: The saudi API from GF Pick — 1 operation(s) for saudi.
  name: GF Pick Saudi API
  slug: gfpick-com-saudi-api
- baseURL: https://api.gfpick.com
  baseurl_source: declared
  description: The x402 API from GF Pick — 3 operation(s) for x402.
  name: GF Pick X402 API
  slug: gfpick-com-x402-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/gfpick-com/capabilities/gfpick-com-capability-edges.yml
  title: GF Pick Business Capability Map
  type: CapabilityMap
  url: capabilities/gfpick-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gfpick-com/agentic-access/gfpick-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gfpick-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gfpick-com/rules/gfpick-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gfpick-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gfpick-com/json-ld/gfpick-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gfpick-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gfpick-com/vocabulary/gfpick-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gfpick-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gfpick-com/data-model/gfpick-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gfpick-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gfpick-com/conventions/gfpick-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gfpick-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/gfpick-com/conventions/gfpick-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gfpick-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/gfpick-com/errors/gfpick-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gfpick-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gfpick-com/conformance/gfpick-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gfpick-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/gfpick-com/a2a/gfpick-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gfpick-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/gfpick-com/well-known/gfpick-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gfpick-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/gfpick-com/well-known/gfpick-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gfpick-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gfpick-com/hosts/gfpick-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gfpick-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gfpick-com/vendors/gfpick-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gfpick-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gfpick.com/blog
- group: auth
  href: https://artifacts.apis.io/gfpick-com/security/gfpick-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gfpick-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gfpick.com/
created: '2026-11-10'
description: GF Pick is a Saudi Arabian e‑commerce platform offering a wide selection of products, spare parts, accessories, and logistics services for individuals and businesses across the Gulf region. The site provides global sourcing, price comparison, and shipping verification before purchase, catering to both consumers and corporate clients.
json_schemas:
- name: AgentGrowthInput
  property_count: 2
  slug: gfpick-com-agent-growth-input
- name: AgentPilotInput
  property_count: 2
  slug: gfpick-com-agent-pilot-input
- name: AgentResult
  property_count: 0
  slug: gfpick-com-agent-result
- name: AgentScaleInput
  property_count: 2
  slug: gfpick-com-agent-scale-input
- name: LandedCostInput
  property_count: 6
  slug: gfpick-com-landed-cost-input
- name: MerchantPackInput
  property_count: 2
  slug: gfpick-com-merchant-pack-input
- name: PortfolioRankInput
  property_count: 1
  slug: gfpick-com-portfolio-rank-input
- name: ProductDecisionInput
  property_count: 15
  slug: gfpick-com-product-decision-input
jsonld:
- class_count: 10
  name: Gfpick Com Context
  property_count: 20
  slug: gfpick-com-context
layout: provider
modified: '2026-11-10'
name: GF Pick
nav: Providers
network: true
overview: 'GF Pick publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Gcc API, Saudi API, and X402 API. Tagged areas include Shopping and Global Sourcing.


  The GF Pick catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GF Pick''s developer surface includes engineering blog and 17 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: GF Pick API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 1
  slug: gfpick-com-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.28
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gfpick-com/gfpick-com-2026-12-08T212300.png
security:
- kind: domain-security
  name: GF Pick Domain Security
  slug: gfpick-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gfpick-com
tags:
- Shopping
- Global Sourcing
website: https://gfpick.com/
---
