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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://resources.sav.money/news
- group: company
  title: ''
  type: BlogRSS
  url: https://resources.sav.money/feed
- group: auth
  href: https://artifacts.apis.io/sav-technologies-limited/security/sav-technologies-limited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sav-technologies-limited-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sav.money
- group: company
  title: ''
  type: Blog
  url: https://resources.sav.money/blogs
- group: operate
  title: ''
  type: Support
  url: https://resources.sav.money/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resources.sav.money/wp-content/uploads/2024/02/Sav-TC.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resources.sav.money/user-guide/Sav-Privacy-Policy.pdf
- group: commercial
  href: https://artifacts.apis.io/sav-technologies-limited/terms/sav-technologies-limited-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sav-technologies-limited-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sav-technologies-limited/privacy/sav-technologies-limited-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sav-technologies-limited-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sav-technologies-limited/eligibility/sav-technologies-limited-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sav-technologies-limited-eligibility.yml
created: '2026-07-17'
description: Sav Technologies Limited operates Sav (sav.money), a UAE-based intelligent financial platform that lets users track, save, invest, and grow their wealth across accounts. Sav offers a suite of consumer products including Gold (physical gold investment from AED 10), MyMoney (financial management and savings), Card (a prepaid card with cashback), Wealth (investing), Sav Pro (premium membership), and an upcoming Credit product. Sav describes itself as extending the APIs and technology components of licensed financial services providers to its users. It is a 500 Global portfolio company. As of this enrichment pass, Sav publishes a consumer app and marketing site but no public developer API, API documentation, developer portal, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sav-technologies-limited.png
layout: provider
modified: '2026-10-06'
name: Sav
nav: Providers
network: true
overview: 'Sav is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Savings, and Investing.


  Sav''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sav-technologies-limited/sav-technologies-limited-2026-09-02T154437.png
security:
- kind: domain-security
  name: Sav Domain Security
  slug: sav-technologies-limited-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sav-technologies-limited
tags:
- Company
- Fintech
- Financial Services
- Savings
- Investing
- Wealth Management
- Gold
- Prepaid Cards
- Personal Finance
- United Arab Emirates
website: https://sav.money
---
