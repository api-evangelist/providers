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
  url: https://smarthop.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://smarthop.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://smarthop.com/request-a-demo
- group: start
  title: ''
  type: Login
  url: https://app.smarthop.co/login
- group: operate
  title: ''
  type: Support
  url: https://smarthop.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smarthop.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smarthop.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/smarthop/security/smarthop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smarthop-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/smarthop/terms/smarthop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smarthop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smarthop/privacy/smarthop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smarthop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smarthop/eligibility/smarthop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smarthop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smarthop/ai-preferences/smarthop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smarthop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smarthop/data-license/smarthop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smarthop-data-license.yml
created: '2026-07-17'
description: SmartHop is a fleet and trip management platform for small trucking companies, owner-operators, and independent dispatchers. It aggregates real-time loads from multiple freight sources into a single load board and provides load booking, trip creation and management, dispatch management, payroll, profit optimization, market analysis, and performance reporting. SmartHop consumes third-party freight APIs from partners including DAT Freight & Analytics, C.H. Robinson, Loadsmart, Redwood Logistics, Newtrul, and Parade, but does not publish a public developer API of its own; its api.smarthop.co host backs the SmartHop web and mobile apps rather than a documented external API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smarthop.png
layout: provider
modified: '2026-07-21'
name: SmartHop
nav: Providers
network: true
overview: 'SmartHop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trucking, Freight, Logistics, and Fleet Management.


  SmartHop''s developer surface includes pricing, signup flow, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smarthop/smarthop-2026-09-02T155923.png
security:
- kind: domain-security
  name: SmartHop Domain Security
  slug: smarthop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smarthop
tags:
- Company
- Trucking
- Freight
- Logistics
- Fleet Management
- Load Board
- Dispatch
- Transportation
website: https://smarthop.com/
---
