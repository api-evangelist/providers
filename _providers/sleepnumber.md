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
  type: Blog
  url: https://www.sleepnumber.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.sleepnumber.com
- group: operate
  title: ''
  type: Support
  url: https://support.sleepnumber.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sleepnumber.com/pages/legal-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sleepnumber.com/pages/terms-of-use
- group: auth
  href: https://artifacts.apis.io/sleepnumber/security/sleepnumber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleepnumber-domain-security.yml
created: '2026-07-17'
description: 'Sleep Number Corporation (NASDAQ: SNBR) designs, manufactures, and retails smart adjustable-firmness beds and sleep-wellness products, sold through an omnichannel US retail model. Its Sleep Number 360 smart beds run the proprietary SleepIQ operating system, which captures biometric sleep data each night and returns actionable insights to improve sleep health. Sleep Number does not publish a public developer API or developer portal; the SleepIQ platform is a closed, undocumented backend consumed only by the first-party mobile and web apps. The community has reverse-engineered unofficial SleepIQ client libraries (Python, Go, PHP), but these are not first-party and are not endorsed by Sleep Number. This profile was surfaced as a legacy portfolio lead of Norwest Venture Partners and enriched by the API Evangelist pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sleepnumber.png
layout: provider
modified: '2026-10-06'
name: Sleep Number
nav: Providers
network: true
overview: 'Sleep Number is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sleep, Health, Wellness, and Smart Home.


  Sleep Number''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.11
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sleepnumber/sleepnumber-2026-10-11T192716.png
security:
- kind: domain-security
  name: Sleep Number Domain Security
  slug: sleepnumber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sleepnumber
tags:
- Company
- Sleep
- Health
- Wellness
- Smart Home
- IoT
- Consumer Electronics
- Retail
- Mattress
website: https://www.sleepnumber.com
---
