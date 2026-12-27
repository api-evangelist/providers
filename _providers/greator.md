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
  type: BlogRSS
  url: https://greator.com/feed/
- group: company
  title: ''
  type: Website
  url: https://greator.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://be.greator.com/helpcenter/home
- group: operate
  title: ''
  type: Support
  url: https://be.greator.com/helpcenter/home
- group: company
  title: ''
  type: Blog
  url: https://greator.com/en/magazine/
- group: start
  title: ''
  type: Login
  url: https://greator.com/en/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://greator.com/en/agb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greator.com/en/data-protection/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/greator
- group: auth
  href: https://artifacts.apis.io/greator/security/greator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greator-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/greator/terms/greator-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/greator-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/greator/privacy/greator-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greator-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/greator/eligibility/greator-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/greator-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/greator/data-license/greator-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/greator-data-license.yml
created: '2026-07-17'
description: Greator (formerly GEDANKENtanken, founded 2012) is Germany's largest personal- development platform, headquartered in Cologne and serving roughly 234,000 customers. It runs a B2C ecosystem of free content (masterclasses, podcasts, a YouTube channel, magazine articles and personality tests) alongside paid, certified training programs such as The School of Life, Momentum Mastery, the Finance Academy and TheKey speaking training. Greator also produces live events including the annual Greator Festival (15,000+ attendees, 400+ speakers) and operates Greator Business, a B2B corporate offering. The company was surfaced as a portfolio company of HV Capital and added to the API Evangelist network. Greator publishes no public developer API, developer portal, or /.well-known discovery surface; this profile captures its identity, web properties, and domain-security posture.
image: https://greator.com/wp-content/uploads/2020/04/G_pur-web.jpg
layout: provider
modified: '2026-10-06'
name: Greator
nav: Providers
network: true
overview: 'Greator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Personal Development, Coaching, and E-Learning.


  Greator''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greator/greator-2026-07-25T220300.png
security:
- kind: domain-security
  name: Greator Domain Security
  slug: greator-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: greator
tags:
- Company
- Consumer
- Personal Development
- Coaching
- E-Learning
- Wellness
- Event
- Germany
website: https://greator.com/en/
---
