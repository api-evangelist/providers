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
  url: https://centivo.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://centivo.com/newsroom/feed/
- group: auth
  href: https://artifacts.apis.io/centivo/security/centivo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centivo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://centivo.com/
- group: start
  title: ''
  type: Login
  url: https://centivo.com/member-login/
- group: operate
  title: ''
  type: Support
  url: https://centivo.com/for-members/current-members/
- group: company
  title: ''
  type: Blog
  url: https://centivo.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://centivo.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://centivo.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/centivo/terms/centivo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/centivo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/centivo/privacy/centivo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/centivo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/centivo/eligibility/centivo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/centivo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/centivo/ai-preferences/centivo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/centivo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/centivo/data-license/centivo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/centivo-data-license.yml
created: '2026-07-17'
description: Centivo is a primary-care-centered health plan administrator for self-funded employers, founded in 2017 and headquartered in New York City. Sold through benefits brokers and consultants, it serves mid-market employers (roughly 50 or more employees) and covers about 77,000 members across 160 businesses. Members get $0 primary care to encourage early intervention, and employers typically save 15-30% versus traditional fully-insured plans through a primary-care-first model, the cost advantages of self-funding, and directly negotiated health-system partnerships. Centivo operates member, employer, provider, and referral portals plus iOS/Android member apps; it does not publish a public developer API. Backed by Bain Capital Ventures and JPMorgan Chase's Morgan Health.
image: https://centivo.com/wp-content/uploads/2026/01/CentivoLogo.png
layout: provider
modified: '2026-10-06'
name: Centivo
nav: Providers
network: true
overview: 'Centivo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Insurance, Health Plans, and Employee Benefits.


  Centivo''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/centivo/centivo-2026-07-25T204925.png
security:
- kind: domain-security
  name: Centivo Domain Security
  slug: centivo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: centivo
tags:
- Company
- Healthcare
- Health Insurance
- Health Plans
- Employee Benefits
- Self-Funded
- Primary Care
website: https://centivo.com/
---
