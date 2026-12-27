---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/novakid/security/novakid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novakid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.novakidschool.com/
- group: company
  title: ''
  type: Blog
  url: https://www.novakidschool.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.novakidschool.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.novakidschool.com/prices/
- group: start
  title: ''
  type: SignUp
  url: https://www.novakidschool.com/free-trial/
- group: start
  title: ''
  type: Login
  url: https://www.novakidschool.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.novakidschool.com/legal/membership-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.novakidschool.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.novakidschool.com/
- group: design
  href: https://artifacts.apis.io/novakid/lifecycle/novakid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/novakid-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/novakid/plans/novakid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novakid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/novakid/rate-limits/novakid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/novakid-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/novakid/llms/novakid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novakid-llms.txt
- group: commercial
  href: https://artifacts.apis.io/novakid/terms/novakid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/novakid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/novakid/privacy/novakid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/novakid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/novakid/eligibility/novakid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/novakid-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/novakid/data-license/novakid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/novakid-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Novakid is a direct-to-consumer children''s English school with no developer program on any host - no portal, reference, SDK or spec exists, its only API-shaped host api.novakidschool.com answers every probed path with a 5-byte text/plain "Hello" catch-all behind a blanket robots.txt "Disallow: /", and that host''s own /docs surface 302s to a Google OAuth login for staff.'
  evidence:
  - status: 404
    url: https://www.novakidschool.com/llms.txt
  - status: 404
    url: https://www.novakidschool.com/.well-known/api-catalog
  - status: 200
    url: https://api.novakidschool.com/openapi.json
  - status: 200
    url: https://api.novakidschool.com/robots.txt
  - status: 302
    url: https://api.novakidschool.com/docs
  - status: 404
    url: https://github.com/novakidschool
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Novakid is an online English language school for children aged roughly 4-12, founded in 2017 by Max Azarov and Dmitry Malin, incorporated in the United States and operating as a fully remote company with a head office in London. It delivers 25-minute one-to-one and small-group video lessons with native and near-native speaking teachers through a proprietary gamified virtual classroom, on a curriculum aligned to the CEFR framework, and sells directly to parents as a subscription across Europe, Latin America, the Middle East and Asia. Novakid is a direct-to-consumer education product: as of this profile it publishes no developer portal, no API reference, no SDKs and no machine-readable API contract of any kind, and its production API host serves a blanket robots.txt disallow.'
image: https://cdn.novakidschool.com/landing/static/images/open-graph/GLOBAL.png?v=3
layout: provider
modified: '2026-08-26'
name: Novakid
nav: Providers
network: true
overview: 'Novakid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Language Learning.


  Novakid''s developer surface includes engineering blog, support, pricing, signup flow, and 14 more developer resources.'
plans:
- name: Novakid Plans Pricing
  plan_count: 0
  slug: novakid-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Novakid Rate Limits
  slug: novakid-rate-limits
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 18.4
      score: 8.1
      weight: 0.15
    base: 17.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.95
  coverage:
    artifact_dirs: 14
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
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/novakid/novakid-2026-09-02T150804.png
security:
- kind: domain-security
  name: Novakid Domain Security
  slug: novakid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novakid
tags:
- Company
- Education
- EdTech
- E-Learning
- Language Learning
- English
- Children
- Consumer Subscription
- Video Conferencing
website: https://www.novakidschool.com/
---
