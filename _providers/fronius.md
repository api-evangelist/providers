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
  href: https://artifacts.apis.io/fronius/hosts/fronius-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fronius-hosts.yml
- group: build
  href: https://artifacts.apis.io/fronius/packages/fronius-packages.yml
  title: ''
  type: SDKs
  url: packages/fronius-packages.yml
- group: build
  href: https://artifacts.apis.io/fronius/packages/fronius-packages.yml
  title: ''
  type: Packages
  url: packages/fronius-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fronius.com/en/terms-and-conditions
- group: company
  title: ''
  type: Newsroom
  url: https://www.fronius.com/-/media/international/c/code-of-conduct/c_terms_code_of_conduct_en.pdf
- group: company
  title: ''
  type: Blog
  url: https://blog.fronius.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fronius
- group: auth
  href: https://artifacts.apis.io/fronius/security/fronius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fronius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fronius.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fronius.com/en/help-center
- group: operate
  title: ''
  type: Support
  url: https://www.fronius.com/en/contact
- group: commercial
  href: https://artifacts.apis.io/fronius/terms/fronius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fronius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fronius/eligibility/fronius-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fronius-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fronius/data-license/fronius-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fronius-data-license.yml
created: '2026-09-22'
description: Fronius International is a global corporation founded in 1945, specializing in welding technology, photovoltaics, battery charging solutions, and energy management systems. With over 6,500 employees across 37 subsidiaries, Fronius delivers innovative, reliable products for solar energy, electric mobility, and industrial welding, emphasizing sustainability and quality. The company connects people, materials, and energy to build a safe, sustainable world.
image: https://www.fronius.com/-/media/oneweb/others/c-fallback-connecting-what-matters-1540x866.webp?97886
layout: provider
modified: '2026-09-22'
name: Fronius
nav: Providers
network: true
overview: 'Fronius is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Welding, Solar, and Technology.


  Fronius'' developer surface includes engineering blog, documentation, support, and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 13.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.59
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 23.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fronius/fronius-2026-10-11T104710.png
security:
- kind: domain-security
  name: Fronius Domain Security
  slug: fronius-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fronius
tags:
- Company
- Energy
- Welding
- Solar
- Technology
- Innovation
website: https://www.fronius.com/
---
