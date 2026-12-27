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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: TransparentCars Agentic Access
  operation_count: 8
  slug: transparent-pt-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://transparent.pt/api/public
  baseurl_source: declared
  description: Full cost of importing a car from Germany / the EU to Portugal, and of legalising one already here.
  name: TransparentCars Import API
  slug: transparent-pt-import-api
- baseURL: https://transparent.pt/api/public
  baseurl_source: declared
  description: Cars currently for sale.
  name: TransparentCars Inventory API
  slug: transparent-pt-inventory-api
- baseURL: https://transparent.pt/api/public
  baseurl_source: declared
  description: Consent-gated contact / callback capture.
  name: TransparentCars Leads API
  slug: transparent-pt-leads-api
- baseURL: https://transparent.pt/api/public
  baseurl_source: declared
  description: Annual road-tax (IUC) lookup — what a car costs to keep on the road.
  name: TransparentCars Running costs API
  slug: transparent-pt-running-costs-api
- baseURL: https://transparent.pt/api/public
  baseurl_source: declared
  description: Fair-price range for a car from comparable Portuguese listings.
  name: TransparentCars Valuation API
  slug: transparent-pt-valuation-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/transparent-pt/capabilities/transparent-pt-capability-edges.yml
  title: TransparentCars Business Capability Map
  type: CapabilityMap
  url: capabilities/transparent-pt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/transparent-pt/agentic-access/transparent-pt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transparent-pt-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/transparent-pt/rules/transparent-pt-rules.yml
  title: ''
  type: Spectral
  url: rules/transparent-pt-rules.yml
- group: design
  href: https://artifacts.apis.io/transparent-pt/json-ld/transparent-pt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transparent-pt-context.jsonld
- group: design
  href: https://artifacts.apis.io/transparent-pt/vocabulary/transparent-pt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transparent-pt-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transparent-pt/data-model/transparent-pt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transparent-pt-data-model.yml
- group: auth
  href: https://artifacts.apis.io/transparent-pt/security/transparent-pt-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/transparent-pt-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/transparent-pt/errors/transparent-pt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transparent-pt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transparent-pt/conformance/transparent-pt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transparent-pt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transparent-pt/llms/transparent-pt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transparent-pt-llms.txt
- group: auth
  href: https://artifacts.apis.io/transparent-pt/well-known/transparent-pt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transparent-pt-security.txt
- group: agent
  href: https://artifacts.apis.io/transparent-pt/well-known/transparent-pt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transparent-pt-well-known.yml
- group: other
  href: https://artifacts.apis.io/transparent-pt/hosts/transparent-pt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transparent-pt-hosts.yml
- group: other
  href: https://artifacts.apis.io/transparent-pt/vendors/transparent-pt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transparent-pt-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transparent.pt/pt/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transparent.pt/pt/privacy
- group: company
  title: ''
  type: Blog
  url: https://transparent.pt/pt/blog
- group: auth
  href: https://artifacts.apis.io/transparent-pt/security/transparent-pt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transparent-pt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transparent-pt/security/transparent-pt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transparent-pt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transparent.pt/
created: '2026-11-26'
description: TransparentCars is a Portuguese marketplace offering used cars at fair prices. It provides tools for buying, importing, selling, and calculating taxes such as ISV and IUC. The platform emphasizes transparency, honest pricing, and assists customers throughout the purchase and registration process.
image: https://transparent.pt/og-default.png?v=tc6
json_schemas:
- name: CarDetail
  property_count: 20
  slug: transparent-pt-car-detail
- name: CarSummary
  property_count: 11
  slug: transparent-pt-car-summary
- name: ImportCostResult
  property_count: 14
  slug: transparent-pt-import-cost-result
- name: LeadIn
  property_count: 10
  slug: transparent-pt-lead-in
- name: LegalizationCostResult
  property_count: 15
  slug: transparent-pt-legalization-cost-result
- name: ValuationResult
  property_count: 8
  slug: transparent-pt-valuation-result
jsonld:
- class_count: 9
  name: Transparent Pt Context
  property_count: 77
  slug: transparent-pt-context
layout: provider
modified: '2026-11-26'
name: TransparentCars
nav: Providers
network: true
overview: 'TransparentCars publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Import API, Inventory API, Leads API, and 2 more. Tagged areas include Company.


  The TransparentCars catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TransparentCars'' developer surface includes engineering blog and 19 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: TransparentCars API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 4
    warn: 2
  slug: transparent-pt-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.87
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TransparentCars Domain Security
  slug: transparent-pt-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: TransparentCars Vulnerability Disclosure
  slug: transparent-pt-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: transparent-pt
tags:
- Company
website: https://transparent.pt/
---
