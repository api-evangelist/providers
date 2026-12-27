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
  href: https://artifacts.apis.io/east-meet-east/security/east-meet-east-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/east-meet-east-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emehive.co
- group: company
  title: ''
  type: Blog
  url: https://blog.emehive.co
- group: operate
  title: ''
  type: Support
  url: https://emehive.co/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emehive.co/help/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emehive.co/help/privacy
- group: commercial
  href: https://artifacts.apis.io/east-meet-east/terms/east-meet-east-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/east-meet-east-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/east-meet-east/privacy/east-meet-east-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/east-meet-east-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/east-meet-east/eligibility/east-meet-east-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/east-meet-east-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/east-meet-east/ai-preferences/east-meet-east-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/east-meet-east-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/east-meet-east/data-license/east-meet-east-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/east-meet-east-data-license.yml
created: '2026-07-17'
description: East Meet East (now branded EME Hive) is a dating platform built specifically for Asian and Asian American singles across North America, founded by serial entrepreneur Mariko Tokioka. The service matches members using culture-aware criteria and is offered as consumer web and mobile apps. It was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. As a consumer dating product it publishes no public developer API, SDKs, or /.well-known discovery surface; this profile captures its identity and public web properties (about, mission, blog, help center, terms, and privacy pages).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/east-meet-east.png
layout: provider
modified: '2026-07-18'
name: East Meet East
nav: Providers
network: true
overview: 'East Meet East is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dating, Social, Consumer, and Mobile.


  East Meet East''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.8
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
screenshot: https://apis.io/screenshots/east-meet-east/east-meet-east-2026-07-25T212712.png
security:
- kind: domain-security
  name: East Meet East Domain Security
  slug: east-meet-east-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: east-meet-east
tags:
- Company
- Dating
- Social
- Consumer
- Mobile
- Matchmaking
- Asian American
website: https://emehive.co
---
