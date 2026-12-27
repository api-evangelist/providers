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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/codelco/hosts/codelco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codelco-hosts.yml
- group: other
  href: https://artifacts.apis.io/codelco/vendors/codelco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codelco-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.codelco.com/prontus_codelco/site/docs/20260330/20260330133750/codelco_memoria2025.pdf
- group: auth
  href: https://artifacts.apis.io/codelco/security/codelco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codelco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codelco.com/
- group: company
  title: ''
  type: Blog
  url: https://www.codelco.com/prensa
- group: operate
  title: ''
  type: Support
  url: https://www.codelco.com/contacto
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.codelco.com/terminos-y-condiciones
- group: company
  title: ''
  type: Investors
  url: https://www.codelco.com/inversionistas
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codelco/
- group: other
  title: ''
  type: X
  url: https://twitter.com/codelcochile
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/ChileCodelco
- group: commercial
  href: https://artifacts.apis.io/codelco/terms/codelco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codelco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codelco/eligibility/codelco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codelco-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/codelco/data-license/codelco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codelco-data-license.yml
created: '2026-11-04'
description: Codelco (Corporación Nacional del Cobre de Chile) is Chile's state-owned copper company, dedicated to the exploration, development and exploitation of copper mining resources and by-products, their processing and commercialization, operating mining divisions across Chile. Its public site (codelco.com) publishes operations, investor, sustainability, supplier and press information; no public developer portal, API documentation or API was found on the company's own site.
image: https://www.codelco.com/prontus_codelco/site/artic/20221125/imag/foto_0000000120221125121535/codelco_default640x360.png
layout: provider
modified: '2026-11-04'
name: Codelco
nav: Providers
network: true
overview: 'Codelco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Copper, Chile, and State-Owned Enterprise.


  Codelco''s developer surface includes documentation, engineering blog, support, YouTube channel, and 11 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.94
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Codelco Domain Security
  slug: codelco-domain-security
  summary_line: TLSv1.3 · HSTS
slug: codelco
tags:
- Company
- Mining
- Copper
- Chile
- State-Owned Enterprise
- Natural Resources
website: https://www.codelco.com/
---
