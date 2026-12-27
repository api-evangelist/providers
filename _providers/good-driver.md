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
- group: auth
  href: https://artifacts.apis.io/good-driver/security/good-driver-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/good-driver-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gooddriver.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gooddriver.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gooddriver.ai/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.gooddriver.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://play.google.com/store/apps/details?id=io.gomutual.prod
- group: commercial
  href: https://artifacts.apis.io/good-driver/terms/good-driver-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/good-driver-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/good-driver/privacy/good-driver-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/good-driver-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/good-driver/eligibility/good-driver-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/good-driver-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/good-driver/ai-preferences/good-driver-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/good-driver-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/good-driver/data-license/good-driver-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/good-driver-data-license.yml
created: '2026-07-17'
description: 'Good Driver Club (formerly Good Driver Mutuality) is an insurtech company backed by Ribbit Capital and Hedosophia. It runs a membership-based, cost-sharing alternative to traditional collision and comprehensive auto coverage: members pay weekly pledges into a shared community pool that covers vehicle damage from accidents, weather, theft, and other qualifying events across 5,000+ partner repair shops nationwide, and accident-free members keep their unused pledge balances as savings. It is explicitly not insurance. The product is delivered through a consumer mobile app (Good Driver Club on Google Play); the company publishes no public developer API, OpenAPI, or documentation surface at this time.'
image: https://framerusercontent.com/images/RWPgUUccTwQ8gLNdhOoiWMYFnk.png
layout: provider
modified: '2026-07-19'
name: Good Driver
nav: Providers
network: true
overview: 'Good Driver is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Auto Insurance, Financial Services, and Mobile App.


  Good Driver''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.62
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/good-driver/good-driver-2026-07-25T220038.png
security:
- kind: domain-security
  name: Good Driver Domain Security
  slug: good-driver-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: good-driver
tags:
- Company
- Insurtech
- Auto Insurance
- Financial Services
- Mobile App
- Consumer
- Vehicle Coverage
website: https://www.gooddriver.ai/
---
