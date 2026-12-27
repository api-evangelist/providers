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
  href: https://artifacts.apis.io/coremins/hosts/coremins-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coremins-hosts.yml
- group: other
  href: https://artifacts.apis.io/coremins/vendors/coremins-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coremins-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coreandmain.com/terms-of-sale/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coreandmain.com/privacy-notice/
- group: commercial
  title: ''
  type: Pricing
  url: https://coreandmain.com/price-announcements-archive/
- group: company
  title: ''
  type: Newsroom
  url: https://coreandmain.com/news
- group: other
  title: ''
  type: Leadership
  url: https://coreandmain.com/who-we-are/leadership/
- group: auth
  href: https://artifacts.apis.io/coremins/security/coremins-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coremins-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coreandmain.com
- group: commercial
  href: https://artifacts.apis.io/coremins/terms/coremins-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coremins-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coremins/privacy/coremins-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coremins-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coremins/eligibility/coremins-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coremins-eligibility.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://jobs.coreandmain.com/mcp
  - status: 200
    url: https://coreandmain.com
  - status: 403
    url: https://equityzen.com/company/coremins
  reason: no-developer-program
  state: none
created: '2026-10-10'
description: Coremins is a provider of water and wastewater infrastructure solutions, offering a broad portfolio that includes pipe, valves, fittings, fire protection, HDPE fusible piping, metering, storm drainage, geosynthetics, and treatment plant equipment. The company serves utilities and industrial customers across the United States, delivering products and services that support reliable water supply, efficient waste management, and resilient infrastructure. Coremins emphasizes sustainability, innovation, and comprehensive support throughout project lifecycles.
image: https://coreandmain.com/wp-content/plugins/bb-custom/modules//connected-circle-cta/img/path.svg
layout: provider
modified: '2026-10-10'
name: Coremins
nav: Providers
network: true
overview: 'Coremins is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Water, Infrastructure, Utilities, Engineering, and Sustainability.


  Coremins'' developer surface includes pricing and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coremins/coremins-2026-11-03T125323.png
security:
- kind: domain-security
  name: Coremins Domain Security
  slug: coremins-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coremins
tags:
- Water
- Infrastructure
- Utilities
- Engineering
- Sustainability
- Company
website: https://coreandmain.com
---
