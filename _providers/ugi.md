---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: UGI International manages LPG and natural gas distribution operations across Europe, primarily through Flaga, AvantiGas, and other regional brands serving 17 European countries with liquid petroleum g
  name: UGI International
  slug: ugi-international
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/ugi/plans/ugi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ugi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ugi/rate-limits/ugi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ugi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ugi/finops/ugi-finops.yml
  title: ''
  type: FinOps
  url: finops/ugi-finops.yml
- group: company
  title: ''
  type: Website
  url: https://ugicorp.com
- group: auth
  href: https://artifacts.apis.io/ugi/security/ugi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ugi-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ugi-corporation
- group: operate
  title: ''
  type: Contact
  url: https://www.ugi.com
- group: operate
  title: ''
  type: Contact
  url: https://www.amerigas.com
- group: operate
  title: ''
  type: Contact
  url: https://ugies.com
- group: company
  title: ''
  type: Website
  url: https://www.ugicorp.com
created: '2026-05-03'
description: 'UGI Corporation is a Fortune 500 international energy distribution and services company headquartered in King of Prussia, Pennsylvania. UGI distributes natural gas, liquid propane, and electricity primarily through four business segments: UGI Utilities (natural gas and electric distribution in Pennsylvania), AmeriGas Propane (largest US propane marketer), Midstream and Marketing, and UGI International (European energy distribution). No public developer API has been identified; the company primarily uses EDI and utility industry standards for B2B data exchange.'
finops:
- has_sources: true
  method: generated
  name: UGI Finops
  primary_unit: ''
  service_category: Utility / Energy
  slug: ugi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ugi.png
json_schemas:
- name: UGI Energy Account
  property_count: 8
  slug: ugi-energy-account
json_structures:
- name: UGI Structure
  property_count: 0
  slug: ugi-structure
jsonld:
- class_count: 5
  name: Ugi Context
  property_count: 13
  slug: ugi-context
layout: provider
modified: '2026-09-16'
name: UGI
nav: Providers
network: true
overview: 'UGI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Utilities, Natural Gas, Propane, and Electric.


  The UGI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: UGI Plans Pricing
  plan_count: 1
  slug: ugi-plans-pricing
press:
- date: ''
  title: UGI Energy Services and Prime Data Centers Forge ...
  url: https://www.ugicorp.com/news-releases/news-release-details/ugi-energy-services-and-prime-data-centers-forge-strategic
- date: ''
  title: UGI Energy Services, Prime Data Centers Announce $100 ...
  url: https://www.facebook.com/PaEnvironmentDigest/posts/ugi-energy-services-prime-data-centers-announce-100-million-partnership-to-devel/1534293588657129/
- date: ''
  title: UGI to build gas pipeline for Prime data center in ...
  url: https://www.investing.com/news/company-news/ugi-to-build-gas-pipeline-for-prime-data-center-in-pennsylvania-93CH-4665359
- date: ''
  title: UGI Energy Services Blog | artificial intelligence
  url: https://blog.ugies.com/topic/artificial-intelligence
- date: ''
  title: 'Press Release: UGI Selects IntelliShift for Vehicle AI Video ...'
  url: https://intellishift.com/resources/blog/press-release-ugi-selects-intellishift-for-vehicle-ai-video-deployment/
random_paper: 5
rate_limits:
- limit_count: 1
  name: UGI Rate Limits
  slug: ugi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: UGI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ugi-jsonschema-spectral-rules
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 13.2
      score: 4.8
      weight: 0.15
    base: 12.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 14
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 17.5
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ugi/ugi-2026-06-20T195955.png
security:
- kind: domain-security
  name: UGI Domain Security
  slug: ugi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ugi
tags:
- Energy
- Utilities
- Natural Gas
- Propane
- Electric
- Fortune 500
- Pennsylvania
- Utility
- LPG
- Midstream
website: https://ugicorp.com
---
