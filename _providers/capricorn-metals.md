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
  href: https://artifacts.apis.io/capricorn-metals/hosts/capricorn-metals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capricorn-metals-hosts.yml
- group: auth
  href: https://artifacts.apis.io/capricorn-metals/security/capricorn-metals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capricorn-metals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://capmetals.com.au/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capmetals.com.au/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://capmetals.com.au/contact/
- group: other
  title: ''
  type: Leadership
  url: https://capmetals.com.au/corporate/leadership/
- group: company
  title: ''
  type: Investors
  url: https://capmetals.com.au/investors/
- group: company
  title: ''
  type: Careers
  url: https://capmetals.com.au/careers/
- group: other
  href: https://artifacts.apis.io/capricorn-metals/privacy/capricorn-metals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capricorn-metals-privacy-policy.yml
created: '2026-10-21'
description: 'Capricorn Metals Ltd (ASX: CMM) is an Australian gold producer headquartered in Perth, Western Australia. It operates two project areas in Western Australia: the Karlawinda Gold Project, 65 km south-east of Newman in the Pilbara and in production since June 2021, and the Mt Gibson Gold Project, with a combined stated resource base of 6.6 million ounces and reserves of 4.0 million ounces. The company publishes no public API, developer portal or developer documentation; its website (capmetals.com.au) covers corporate, investor, sustainability and project information.'
image: https://capmetals.com.au/wp-content/uploads/2026/01/capricorn-metals-logo-light-300x196.webp
layout: provider
modified: '2026-10-21'
name: Capricorn Metals
nav: Providers
network: true
overview: Capricorn Metals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Gold, Australia, and ASX Listed.
random_paper: 12
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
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
  previous_composite: 5.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capricorn-metals/capricorn-metals-2026-11-03T123219.png
security:
- kind: domain-security
  name: Capricorn Metals Domain Security
  slug: capricorn-metals-domain-security
  summary_line: TLSv1.3 · DMARC
slug: capricorn-metals
tags:
- Company
- Mining
- Gold
- Australia
- ASX Listed
- Western Australia
website: https://capmetals.com.au/
---
