---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Relendi Agentic Access
  operation_count: 12
  slug: relendi-com-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://relendi.com
  baseurl_source: declared
  description: Deterministic CRE math. Same inputs, same output.
  name: Relendi Calculators API
  slug: relendi-com-calculators-api
- baseURL: https://relendi.com
  baseurl_source: declared
  description: Find the available operations.
  name: Relendi Discovery API
  slug: relendi-com-discovery-api
- baseURL: https://relendi.com
  baseurl_source: declared
  description: CRE finance knowledge lookup.
  name: Relendi Knowledge API
  slug: relendi-com-knowledge-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/relendi-com/agentic-access/relendi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/relendi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/relendi-com/plans/relendi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relendi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/relendi-com/rules/relendi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/relendi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/relendi-com/json-ld/relendi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/relendi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/relendi-com/vocabulary/relendi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relendi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/relendi-com/data-model/relendi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relendi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/relendi-com/errors/relendi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/relendi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/relendi-com/conformance/relendi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relendi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relendi-com/llms/relendi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relendi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/relendi-com/well-known/relendi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relendi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/relendi-com/hosts/relendi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relendi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/relendi-com/vendors/relendi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relendi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relendi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relendi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://relendi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://relendi.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://relendi.com/developers
- group: auth
  href: https://artifacts.apis.io/relendi-com/security/relendi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relendi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relendi.com/
created: '2026-11-22'
description: Relendi is an AI‑powered commercial real‑estate lending platform that helps owners and brokers quickly analyze deals, run stress‑tests, and match with suitable lenders across the United States. The service provides instant underwriting, scenario modeling, and capital‑matching tools to streamline financing decisions for properties in markets such as New York and Florida.
image: https://relendi.com/og/default.png
jsonld:
- class_count: 1
  name: Relendi Com Context
  property_count: 1
  slug: relendi-com-context
layout: provider
modified: '2026-11-22'
name: Relendi
nav: Providers
network: true
overview: 'Relendi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Calculators API, Discovery API, and Knowledge API. Tagged areas include Fintech, Real Estate, Artificial Intelligence, Lending, and Commercial.


  The Relendi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Relendi''s developer surface includes pricing, API reference, and 17 more developer resources.'
plans:
- name: Relendi Plans Pricing
  plan_count: 4
  slug: relendi-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Relendi API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: relendi-com-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.24
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Relendi Domain Security
  slug: relendi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: relendi-com
tags:
- Fintech
- Real Estate
- Artificial Intelligence
- Lending
- Commercial
- US
website: https://relendi.com/
---
