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
  href: https://artifacts.apis.io/monadelphous/hosts/monadelphous-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monadelphous-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.monadelphous.com.au/
- group: auth
  href: https://artifacts.apis.io/monadelphous/security/monadelphous-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monadelphous-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.monadelphous.com.au/
- group: company
  title: ''
  type: Newsroom
  url: https://www.monadelphous.com.au/news/
- group: operate
  title: ''
  type: Support
  url: https://www.monadelphous.com.au/contact/
- group: company
  title: ''
  type: About
  url: https://www.monadelphous.com.au/about-us/
- group: company
  title: ''
  type: Investors
  url: https://www.monadelphous.com.au/investors/
- group: company
  title: ''
  type: Careers
  url: https://careers.monadelphous.com.au/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/monadelphous
created: '2026-10-21'
description: Monadelphous is an ASX-200 listed Australian engineering group providing multidisciplinary construction, maintenance and industrial services to many of the largest companies in the resources, energy and infrastructure sectors. Founded in Kalgoorlie, Western Australia in 1972 as Contract Engineering Associates (CEA), it adopted the Monadelphous name in 1978. Its website publishes no public API, developer portal or API documentation; portal.monadelphous.com.au is a Citrix StoreWeb remote-access login for staff, not a developer portal.
image: https://www.monadelphous.com.au/media/5833048/monadelphous-logo-horizontal-red-and-black-rgb-resized-for-web.png
layout: provider
modified: '2026-10-22'
name: Monadelphous
nav: Providers
network: true
overview: 'Monadelphous is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering, Construction, Maintenance Services, and Industrial Services.


  Monadelphous'' developer surface includes support and 9 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/monadelphous/monadelphous-2026-11-03T135836.png
security:
- kind: domain-security
  name: Monadelphous Domain Security
  slug: monadelphous-domain-security
  summary_line: TLSv1.2 · DMARC
slug: monadelphous
tags:
- Company
- Engineering
- Construction
- Maintenance Services
- Industrial Services
- Mining
- Energy
- Infrastructure
- Australia
website: https://www.monadelphous.com.au/
---
