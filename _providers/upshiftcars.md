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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://upshiftcars.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.upshiftcars.com/subscriptions/
- group: start
  title: ''
  type: SignUp
  url: https://go.upshiftcars.com/users/subscribe/signup_welcome
- group: start
  title: ''
  type: Login
  url: https://go.upshiftcars.com/users/log_in
- group: operate
  title: ''
  type: Support
  url: https://www.upshiftcars.com/faq/
- group: company
  title: ''
  type: Blog
  url: https://www.upshiftcars.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upshiftcars.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/upshiftcars/llms/upshiftcars-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upshiftcars-llms.txt
- group: auth
  href: https://artifacts.apis.io/upshiftcars/security/upshiftcars-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upshiftcars-domain-security.yml
- group: other
  href: https://artifacts.apis.io/upshiftcars/privacy/upshiftcars-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upshiftcars-privacy-policy.yml
created: '2026-07-17'
description: Upshift is a San Francisco fractional car subscription service — "a 2-car garage, in your pocket." Members choose 4, 8, or 12 driving days a month and get a premium Toyota hybrid delivered clean, fueled, insured, and maintained, then picked up when they are done, with plans from $399/month including insurance, delivery, and maintenance. A 500 Global and URBAN-X portfolio company, Upshift publishes no public developer program or API surface; the member experience runs through its iOS/Android apps and go.upshiftcars.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upshiftcars.png
layout: provider
modified: '2026-07-21'
name: Upshift
nav: Providers
network: true
overview: 'Upshift is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Mobility, Car Subscription, and Car Sharing.


  Upshift''s developer surface includes pricing, signup flow, support, engineering blog, and 6 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.42
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upshiftcars/upshiftcars-2026-09-02T165100.png
security:
- kind: domain-security
  name: Upshift Domain Security
  slug: upshiftcars-domain-security
  summary_line: TLSv1.3 · DMARC
slug: upshiftcars
tags:
- Company
- Automotive
- Mobility
- Car Subscription
- Car Sharing
- Transportation
website: https://upshiftcars.com
---
