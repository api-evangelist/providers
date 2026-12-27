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
  href: https://artifacts.apis.io/mind-candy-moshi/security/mind-candy-moshi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mind-candy-moshi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moshikids.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.moshikids.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.moshikids.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moshikids.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moshikids.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.moshikids.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.moshikids.com/knowledge-base/
- group: company
  title: ''
  type: Blog
  url: https://www.moshikids.com/articles-groups/
- group: commercial
  href: https://artifacts.apis.io/mind-candy-moshi/terms/mind-candy-moshi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mind-candy-moshi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mind-candy-moshi/privacy/mind-candy-moshi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mind-candy-moshi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mind-candy-moshi/eligibility/mind-candy-moshi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mind-candy-moshi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mind-candy-moshi/data-license/mind-candy-moshi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mind-candy-moshi-data-license.yml
created: '2026-07-17'
description: Mind Candy Ltd is a London-based children's media and technology company, originally known for the Moshi Monsters online game and now operating Moshi, an award-winning children's app for sleep, relaxation and learning. Moshi offers hundreds of hours of bedtime stories, sleep sounds, music, white noise and educational activities delivered through iOS and Android consumer apps. The company was surfaced as a portfolio company of Accel and added to the API Evangelist network. Moshi is a direct-to-consumer subscription product and does not currently publish a public developer API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mind-candy-moshi.png
layout: provider
modified: '2026-07-20'
name: Mind Candy, Moshi
nav: Providers
network: true
overview: 'Mind Candy, Moshi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Children, Education, and Sleep.


  Mind Candy, Moshi''s developer surface includes signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.03
  coverage:
    artifact_dirs: 8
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mind-candy-moshi/mind-candy-moshi-2026-08-07T172927.png
security:
- kind: domain-security
  name: Mind Candy, Moshi Domain Security
  slug: mind-candy-moshi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mind-candy-moshi
tags:
- Company
- Consumer
- Children
- Education
- Sleep
- Mobile App
- Subscription
- Media
website: https://www.moshikids.com/
---
