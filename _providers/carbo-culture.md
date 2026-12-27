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
api_count: 1
apis:
- description: API for Carbo Culture services
  name: Carbo Culture API
  slug: carbo-culture-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/carbo-culture/hosts/carbo-culture-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carbo-culture-hosts.yml
- group: other
  href: https://artifacts.apis.io/carbo-culture/vendors/carbo-culture-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carbo-culture-vendors.yml
- group: auth
  href: https://artifacts.apis.io/carbo-culture/security/carbo-culture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbo-culture-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carboculture.com
- group: start
  title: ''
  type: GettingStarted
  url: https://carboculture.com/about
- group: company
  title: ''
  type: Blog
  url: https://medium.com/carboculture
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carboculture.com/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carboculture.com/legal
- group: commercial
  href: https://artifacts.apis.io/carbo-culture/terms/carbo-culture-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carbo-culture-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carbo-culture/privacy/carbo-culture-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carbo-culture-privacy-policy.yml
coverage:
  checked: '2026-10-24'
  detail: Main website returns JavaScript-rendered pages with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://carboculture.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-24'
description: Carbo Culture is a climate‑tech project developer building patented Carbolysis™ reactors that convert waste biomass into stable biochar, locking carbon away for centuries while generating renewable energy. The company aims to remove 1 billion tonnes of CO₂, offering biochar, carbon credits, and clean energy solutions. Founded in 2018, backed by True‑Ventures, it operates from Helsinki, Finland, and collaborates with industry partners to scale its carbon removal platform.
image: https://i0.wp.com/wp.carboculture.com/wp-content/uploads/2023/03/SEO-Image.jpg?fit=1200%2C675&ssl=1
layout: provider
modified: '2026-10-24'
name: Carbo Culture
nav: Providers
network: true
overview: 'Carbo Culture is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Tech, Carbon Removal, Biochar, and Renewable Energy.


  Carbo Culture''s developer surface includes getting-started guide, engineering blog, and 8 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance: null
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
screenshot: https://apis.io/screenshots/carbo-culture/carbo-culture-2026-11-03T123244.png
security:
- kind: domain-security
  name: Carbo Culture Domain Security
  slug: carbo-culture-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carbo-culture
tags:
- Company
- Climate Tech
- Carbon Removal
- Biochar
- Renewable Energy
website: https://carboculture.com
---
