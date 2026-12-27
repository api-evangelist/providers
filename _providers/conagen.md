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
  href: https://artifacts.apis.io/conagen/hosts/conagen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conagen-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conagen.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conagen.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://conagen.com/news/
- group: auth
  href: https://artifacts.apis.io/conagen/security/conagen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conagen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conagen.com
- group: commercial
  href: https://artifacts.apis.io/conagen/terms/conagen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conagen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conagen/privacy/conagen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conagen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conagen/eligibility/conagen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conagen-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/conagen/data-license/conagen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conagen-data-license.yml
coverage:
  checked: '2026-10-10'
  detail: Conagen provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://conagen.com
  reason: no-developer-program
  state: none
created: '2026-10-10'
description: Conagen, Inc. is a synthetic biology and biomanufacturing company that engineers microbes to produce natural products with precision. They develop strain and organism platforms, scale microbial fermentation, and create ingredients for food, flavors, cosmetics, nutraceuticals, and pharmaceuticals. Their mission is to advance sustainable manufacturing of high‑value chemicals using engineered biology.
image: https://conagen.com/wp-content/themes/jld/images/fb.png
layout: provider
modified: '2026-10-10'
name: Conagen
nav: Providers
network: true
overview: Conagen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Synthetic Biology, Biomanufacturing, Biotechnology, Engineering, and Food Ingredients.
random_paper: 11
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conagen/conagen-2026-11-03T125032.png
security:
- kind: domain-security
  name: Conagen Domain Security
  slug: conagen-domain-security
  summary_line: TLSv1.3
slug: conagen
tags:
- Synthetic Biology
- Biomanufacturing
- Biotechnology
- Engineering
- Food Ingredients
website: https://conagen.com
---
