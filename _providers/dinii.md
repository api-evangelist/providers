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
  href: https://artifacts.apis.io/dinii/security/dinii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dinii-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://dinii.jp/feed/
- group: company
  title: ''
  type: Website
  url: https://dinii.jp/
- group: company
  title: ''
  type: About
  url: https://dinii.jp/company/
- group: company
  title: ''
  type: Blog
  url: https://dinii.jp/blog/
- group: operate
  title: ''
  type: Support
  url: https://dinii.jp/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://info.dinii.jp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.dinii.jp/privacy.html
- group: commercial
  href: https://artifacts.apis.io/dinii/terms/dinii-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dinii-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dinii/privacy/dinii-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dinii-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dinii/eligibility/dinii-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dinii-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dinii/data-license/dinii-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dinii-data-license.yml
created: '2026-07-17'
description: Dinii (株式会社ダイニー) is a Tokyo-based restaurant-technology SaaS company, founded in June 2018, offering an "All in One Restaurant Cloud" for food-service businesses. Its integrated modules span POS register, customer mobile ordering, mobile self-checkout payment, customer management/CRM (with LINE integration), staff attendance and scheduling, reservation ledger, and management analytics dashboards (daily P&L, labor-cost optimization, QSC monitoring). Dinii reports 3,000+ installed locations and 20 million+ end users, with offices in Tokyo, Osaka, Sapporo, and Nagoya. It was surfaced as a portfolio company of Bessemer Venture Partners and added to the API Evangelist network. Dinii publishes no public developer portal, API documentation, or SDKs at this time; this profile captures its identity and public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dinii.png
layout: provider
modified: '2026-10-06'
name: Dinii
nav: Providers
network: true
overview: 'Dinii is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Restaurant, Point-of-Sale, and Mobile Ordering.


  Dinii''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.91
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 11.9
  provenance: null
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
screenshot: https://apis.io/screenshots/dinii/dinii-2026-07-25T212047.png
security:
- kind: domain-security
  name: Dinii Domain Security
  slug: dinii-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dinii
tags:
- Company
- Consumer
- Restaurant
- Point-of-Sale
- Mobile Ordering
- Food Service
- Software-as-a-Service
- CRM
- Japan
website: https://dinii.jp/
---
