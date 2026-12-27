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
- group: company
  title: ''
  type: Blog
  url: https://www.spoileralert.com/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://www.spoileralert.com/resources/rss.xml
- group: company
  title: ''
  type: Website
  url: https://spoileralert.com/
- group: start
  title: ''
  type: Login
  url: https://app.spoileralert.com/
- group: company
  title: ''
  type: Blog
  url: https://spoileralert.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spoileralert.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spoileralert.com/terms-and-conditions
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.spoileralert.com/
- group: auth
  href: https://artifacts.apis.io/spoiler-alert/security/spoiler-alert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spoiler-alert-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/spoiler-alert/terms/spoiler-alert-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spoiler-alert-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spoiler-alert/privacy/spoiler-alert-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spoiler-alert-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spoiler-alert/compliance/spoiler-alert-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spoiler-alert-compliance.yml
- group: other
  href: https://artifacts.apis.io/spoiler-alert/eligibility/spoiler-alert-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spoiler-alert-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/spoiler-alert/data-license/spoiler-alert-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spoiler-alert-data-license.yml
created: '2026-07-17'
description: Spoiler Alert is a Boston-based software company (a Techstars portfolio company) that helps consumer packaged goods (CPG) manufacturers, wholesalers, and retailers manage and sell excess, short-dated, and obsolete inventory. Its purpose-built platform digitizes discounting and liquidation processes, matching surplus inventory with the right buyers at the right price through a secondary marketplace, with automated listing generation, dynamic pricing optimization, freight cost management, and performance analytics to recover margin and reduce food and product waste. The platform is delivered as a closed SaaS application (app.spoileralert.com); no public developer API, SDK, or developer portal is currently published.
image: https://cdn.prod.website-files.com/60118651db7c435e1ec881c4/69273168577f2ab88a1b90d4_Open%20Graph%20Image-Spoiler%20Alert.png
layout: provider
modified: '2026-10-06'
name: Spoiler Alert
nav: Providers
network: true
overview: 'Spoiler Alert is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Food Waste, Inventory, and Supply Chain.


  Spoiler Alert''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spoiler-alert/spoiler-alert-2026-09-02T160533.png
security:
- kind: domain-security
  name: Spoiler Alert Domain Security
  slug: spoiler-alert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spoiler-alert
tags:
- Company
- Consumer Packaged Goods
- Food Waste
- Inventory
- Supply Chain
- Retail
- Marketplace
- Sustainability
website: https://spoileralert.com/
---
