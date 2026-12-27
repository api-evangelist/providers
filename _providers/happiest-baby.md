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
  type: Website
  url: https://www.happiestbaby.com
- group: company
  title: ''
  type: Blog
  url: https://www.happiestbaby.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.happiestbaby.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.happiestbaby.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.happiestbaby.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/happiest-baby/security/happiest-baby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happiest-baby-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/happiest-baby/terms/happiest-baby-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/happiest-baby-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/happiest-baby/privacy/happiest-baby-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/happiest-baby-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/happiest-baby/eligibility/happiest-baby-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/happiest-baby-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/happiest-baby/ai-preferences/happiest-baby-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/happiest-baby-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/happiest-baby/data-license/happiest-baby-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/happiest-baby-data-license.yml
created: '2026-07-17'
description: Happiest Baby is a consumer sleep-technology company founded by pediatrician Dr. Harvey Karp, best known for the SNOO Smart Sleeper - an FDA-authorized responsive bassinet that uses sensor-driven motion and white noise to soothe infants and improve sleep. The company also sells the Sleepea swaddle and sleep sacks, runs a companion mobile app with parenting guidance, and operates a healthcare/hospital program. Its connected SNOO hardware communicates in real time over PubNub; Happiest Baby publishes no official public developer API, and the only programmatic access is via community-built wrappers around the undocumented mobile-app API. Backed by GV and Obvious Ventures.
image: https://happiestbaby.com/cdn/shop/t/462/assets/HBLogo.png
layout: provider
modified: '2026-07-19'
name: Happiest Baby
nav: Providers
network: true
overview: 'Happiest Baby is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Baby, Sleep Technology, and Smart Home.


  Happiest Baby''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/happiest-baby/happiest-baby-2026-07-25T220642.png
security:
- kind: domain-security
  name: Happiest Baby Domain Security
  slug: happiest-baby-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: happiest-baby
tags:
- Company
- Consumer
- Baby
- Sleep Technology
- Smart Home
- IoT
- Health
- Hardware
website: https://www.happiestbaby.com
---
