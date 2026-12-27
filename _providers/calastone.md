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
  href: https://artifacts.apis.io/calastone/security/calastone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calastone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.calastone.com
- group: company
  title: ''
  type: About
  url: https://www.calastone.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.calastone.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://www.calastone.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.calastone.com/terms-of-website-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ssctech.com/about/privacy
- group: agent
  href: https://artifacts.apis.io/calastone/llms/calastone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calastone-llms.txt
- group: commercial
  href: https://artifacts.apis.io/calastone/terms/calastone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calastone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calastone/eligibility/calastone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calastone-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/calastone/data-license/calastone-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calastone-data-license.yml
created: '2026-07-17'
description: 'Calastone operates the world''s largest global funds network, connecting asset managers, distributors, custodians and platforms to automate and digitalize the investment funds marketplace. Founded in 2007 and headquartered in London, it provides order routing, settlements, share-class conversions, dividends, transfers, reporting, money market services and tokenized fund distribution. More than 4,500 clients across 58 countries and territories use the network, processing over £300 billion of investment value each month. API and messaging connectivity is delivered through client onboarding rather than a public self-service developer portal. Calastone is a wholly owned subsidiary of SS&C Technologies Holdings, Inc. (Nasdaq: SSNC).'
image: https://www.calastone.com/wp-content/themes/calastone/assets/images/calastone-logo-black-new.png
layout: provider
modified: '2026-07-18'
name: Calastone
nav: Providers
network: true
overview: 'Calastone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Fund, Asset Management, and Fund Administration.


  Calastone''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
  coverage:
    artifact_dirs: 10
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
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calastone/calastone-2026-07-25T204228.png
security:
- kind: domain-security
  name: Calastone Domain Security
  slug: calastone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: calastone
tags:
- Company
- Fintech
- Fund
- Asset Management
- Fund Administration
- Financial Services
- Money Markets
- Settlement
- Tokenization
website: https://www.calastone.com
---
