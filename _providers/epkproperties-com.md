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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for property listings and real‑estate data provided by EPK Properties.
  name: EPK Properties API
  slug: epk-properties-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/epkproperties-com/plans/epkproperties-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epkproperties-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/epkproperties-com/llms/epkproperties-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epkproperties-com-llms.txt
- group: other
  href: https://artifacts.apis.io/epkproperties-com/hosts/epkproperties-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epkproperties-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/epkproperties-com/vendors/epkproperties-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epkproperties-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epkproperties.com/es/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epkproperties.com/es/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://epkproperties.com/es/platform/pricing
- group: auth
  href: https://artifacts.apis.io/epkproperties-com/security/epkproperties-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epkproperties-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epkproperties.com/
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI spec found at https://api.epkproperties.com/openapi.json (503 Service Unavailable)
  evidence:
  - status: 503
    url: https://api.epkproperties.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: EPK Properties is a real‑estate agency founded in 2010, offering curated property listings in Panama and the Dominican Republic. The site provides market comparisons, investment guidance, and multilingual sales support, helping clients purchase or invest with confidence.
image: https://epkproperties.com/images/home/panama_intro_bg.jpg
layout: provider
modified: '2026-11-07'
name: EPK Properties
nav: Providers
network: true
overview: 'EPK Properties is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Property Listings, Panama, Dominican Republic, and Investment.


  EPK Properties'' developer surface includes pricing and 8 more developer resources.'
plans:
- name: EPK Properties Plans Pricing
  plan_count: 3
  slug: epkproperties-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.99
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - dominican-republic
    - panama
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EPK Properties Domain Security
  slug: epkproperties-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epkproperties-com
tags:
- Real Estate
- Property Listings
- Panama
- Dominican Republic
- Investment
website: https://epkproperties.com/
---
