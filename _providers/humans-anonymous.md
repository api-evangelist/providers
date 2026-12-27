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
  href: https://artifacts.apis.io/humans-anonymous/security/humans-anonymous-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humans-anonymous-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humansanon.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humansanon.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humansanon.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/app/id1616020892
- group: other
  href: https://artifacts.apis.io/humans-anonymous/privacy/humans-anonymous-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/humans-anonymous-privacy-policy.yml
created: '2026-07-17'
description: Humans Anonymous is a consumer mobile application offering anonymous audio spaces for mental health and peer support, built on the premise that "being a human is hard" and no one should face it alone. Distributed as an iOS app, it lets people join anonymous, real-time audio rooms to talk and listen around mental wellbeing. Surfaced as a portfolio company of General Catalyst and added to the API Evangelist network; the company publishes a consumer product website (humansanon.com) with privacy and terms pages but exposes no public developer API, SDK, or documentation surface at this time.
image: https://humansanon.com/assets/og/humans.jpg
layout: provider
modified: '2026-07-20'
name: Humans Anonymous
nav: Providers
network: true
overview: 'Humans Anonymous is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Wellbeing, Audio, and Social.


  Humans Anonymous'' developer surface includes signup flow and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humans-anonymous/humans-anonymous-2026-07-25T221705.png
security:
- kind: domain-security
  name: Humans Anonymous Domain Security
  slug: humans-anonymous-domain-security
  summary_line: TLSv1.3 · HSTS
slug: humans-anonymous
tags:
- Company
- Mental Health
- Wellbeing
- Audio
- Social
- Mobile App
- Consumer
website: https://humansanon.com/
---
