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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.hormona.io/feed/
- group: company
  title: ''
  type: Website
  url: https://www.hormona.io/
- group: company
  title: ''
  type: Blog
  url: https://www.hormona.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.hormona.io/pages/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hormona.io/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hormona.io/policies/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hormona.io/products/hormona-cycle-app
- group: start
  title: ''
  type: Login
  url: https://www.hormona.io/account
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/hormona-period-hormones/id1589458330
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.hormona.hormonaapp
- group: agent
  href: https://artifacts.apis.io/hormona/well-known/hormona-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hormona-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hormona/security/hormona-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hormona-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hormona/terms/hormona-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hormona-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hormona/privacy/hormona-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hormona-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hormona/eligibility/hormona-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hormona-eligibility.yml
created: '2026-07-17'
description: Hormona is a women's hormonal-health company founded in 2020 by Karolina Lofqvist and Jasmine Tagesson, with offices in London, UK and Stockholm, Sweden. It builds a hormone-tracking mobile app together with an at-home hormone monitor and urine-test kits that users scan with a phone camera to get real-time, quantitative hormone results without a lab visit. The app uses AI to learn each user's patterns and predict when PMS or period symptoms are likely, offering 30+ tools to manage hormonal symptoms and supporting women from their first period through perimenopause and menopause. Hormona is distributed on the App Store and Google Play and is used by women in 185+ countries. It is a direct-to-consumer product with no public developer API program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hormona.png
layout: provider
modified: '2026-10-06'
name: Hormona
nav: Providers
network: true
overview: 'Hormona is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Femtech, Women''s Health, and Hormones.


  Hormona''s developer surface includes engineering blog, support, pricing, and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hormona/hormona-2026-08-07T170337.png
security:
- kind: domain-security
  name: Hormona Domain Security
  slug: hormona-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hormona
tags:
- Company
- Health
- Femtech
- Women's Health
- Hormones
- Wellness
- Consumer Health
- Mobile App
- Sweden
website: https://www.hormona.io/
---
