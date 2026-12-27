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
  href: https://artifacts.apis.io/fiture/security/fiture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiture-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fiture.com
- group: operate
  title: ''
  type: Support
  url: https://fiture.com/questions
- group: start
  title: ''
  type: SignUp
  url: https://fiture.com/user/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fiture.com/agreement/terms-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fiture.com/agreement/privacy-notice
created: '2026-07-17'
description: Fiture is a consumer smart-home fitness company that makes interactive AI-powered fitness mirrors for at-home workouts. Its hardware line includes the Fiture Core flagship mirror and the compact Fiture Mini, each pairing a wall-mounted display with a camera and on-device AI that delivers real-time motion tracking, gesture recognition, rep counting, and posture feedback across a library of live and on-demand fitness classes sold through a membership. The company was founded in China and is backed by venture investor Hongshan (formerly Sequoia Capital China). Fiture operates a direct-to-consumer commerce and membership website but does not currently publish a public developer program, API, or SDK; this API Evangelist profile tracks the company and its public web surface (support, legal, and account pages).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fiture.png
layout: provider
modified: '2026-07-19'
name: Fiture
nav: Providers
network: true
overview: 'Fiture is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fitness, Connected Fitness, and Smart Home.


  Fiture''s developer surface includes support, signup flow, and 4 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.52
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fiture/fiture-2026-07-25T214638.png
security:
- kind: domain-security
  name: Fiture Domain Security
  slug: fiture-domain-security
  summary_line: TLSv1.2
slug: fiture
tags:
- Company
- Consumer
- Fitness
- Connected Fitness
- Smart Home
- Health and Wellness
- Consumer Hardware
- Interactive Fitness
website: https://fiture.com
---
