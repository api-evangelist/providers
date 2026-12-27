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
  href: https://artifacts.apis.io/storemaven/security/storemaven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storemaven-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://storemaven.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/storemaven
created: '2026-07-17'
description: Storemaven was an app-store-optimization (ASO) and app-marketing platform founded in Tel Aviv in 2015 that pioneered App Store / Google Play A/B testing of icons, screenshots and videos using predictive, machine-learning-driven creative testing to lift install conversion rates for mobile app publishers. It was acquired by Zynga (Take-Two) in September 2022 and folded into the company's growth org, now operating as "mavens, a Zynga company." Storemaven shipped a login-gated SaaS dashboard and published no public developer API, OpenAPI, SDKs, or developer portal; the original storemaven.com domain has since lapsed and been repurposed into an unrelated third-party review site. This profile is retained as an acquired-company lead with no independent API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/storemaven.png
layout: provider
modified: '2026-07-21'
name: Storemaven
nav: Providers
network: true
overview: Storemaven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, App Store Optimization, ASO, Mobile Marketing, and A/B Testing.
random_paper: 12
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/storemaven/storemaven-2026-09-02T160930.png
security:
- kind: domain-security
  name: Storemaven Domain Security
  slug: storemaven-domain-security
  summary_line: TLSv1.3
slug: storemaven
tags:
- Company
- App Store Optimization
- ASO
- Mobile Marketing
- A/B Testing
- User Acquisition
- Mobile App
- Acquired
website: https://storemaven.com
---
