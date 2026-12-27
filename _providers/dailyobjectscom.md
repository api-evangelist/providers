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
- group: agent
  href: https://artifacts.apis.io/dailyobjectscom/llms/dailyobjectscom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dailyobjectscom-llms.txt
- group: other
  href: https://artifacts.apis.io/dailyobjectscom/hosts/dailyobjectscom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dailyobjectscom-hosts.yml
- group: other
  href: https://artifacts.apis.io/dailyobjectscom/vendors/dailyobjectscom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dailyobjectscom-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dailyobjects.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.dailyobjects.com/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dailyobjects.com/privacy-and-security-policy
- group: company
  title: ''
  type: Blog
  url: https://www.dailyobjects.com/blog/
- group: auth
  href: https://artifacts.apis.io/dailyobjectscom/security/dailyobjectscom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dailyobjectscom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dailyobjects.com
- group: commercial
  href: https://artifacts.apis.io/dailyobjectscom/terms/dailyobjectscom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dailyobjectscom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dailyobjectscom/privacy/dailyobjectscom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dailyobjectscom-privacy-policy.yml
created: '2026-10-22'
description: DailyObjects is a design‑first lifestyle brand based in India that creates phone cases, laptop sleeves, bags and other accessories. Founded in 2012, it partners with over 1,000 Indian artisans to produce innovative, locally‑made products. The company emphasizes sustainable design, cultural expression, and global distribution through its e‑commerce site.
image: https://images.dailyobjects.com/marche/assets/images/other-2/OG-1image.jpg?tr=cm-pad_crop,v-4,w-300,h-200
layout: provider
modified: '2026-10-22'
name: Dailyobjectscom
nav: Providers
network: true
overview: 'Dailyobjectscom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Design, India, and Accessories.


  Dailyobjectscom''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/dailyobjectscom/dailyobjectscom-2026-11-03T130052.png
security:
- kind: domain-security
  name: Dailyobjectscom Domain Security
  slug: dailyobjectscom-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dailyobjectscom
tags:
- Company
- E-Commerce
- Design
- India
- Accessories
website: https://www.dailyobjects.com
---
