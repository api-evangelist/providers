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
- group: auth
  href: https://artifacts.apis.io/enter/security/enter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enter.de/
- group: company
  title: ''
  type: Blog
  url: https://www.enter.de/blog
- group: operate
  title: ''
  type: Support
  url: https://www.enter.de/kundenservice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enter.de/waermepumpe-agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enter.de/datenschutz
- group: commercial
  href: https://artifacts.apis.io/enter/terms/enter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enter/privacy/enter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enter/eligibility/enter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enter-eligibility.yml
created: '2026-07-17'
description: Enter is a Berlin-based residential energy-efficiency company that positions itself as Germany's largest energy advisor, combining on-site building analysis with installation of heat pumps, photovoltaic (solar) systems, battery storage, EV wallboxes, and home energy-management systems. It guides homeowners through energy consulting, subsidy (Foerderung) applications, and financing, and reports 37,000+ completed projects and 150M+ EUR in secured subsidies. Enter is a B2C service provider with no public developer API, documentation portal, or SDKs; it was surfaced as a VC-portfolio lead and added to the API Evangelist network as a stub for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enter.png
layout: provider
modified: '2026-07-19'
name: Enter
nav: Providers
network: true
overview: 'Enter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Cleantech, Energy Efficiency, and Heat Pumps.


  Enter''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enter/enter-2026-07-25T213426.png
security:
- kind: domain-security
  name: Enter Domain Security
  slug: enter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: enter
tags:
- Company
- Energy
- Cleantech
- Energy Efficiency
- Heat Pumps
- Solar
- Building Renovation
- Germany
- Consumer
website: https://www.enter.de/
---
