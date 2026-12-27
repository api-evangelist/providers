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
  url: https://www.tracktitan.io/
- group: company
  title: ''
  type: Blog
  url: https://tracktitan.io/blog
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/track-titan/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://tracktitan.io/memberships
- group: start
  title: ''
  type: SignUp
  url: https://app.tracktitan.io/register
- group: start
  title: ''
  type: Login
  url: https://app.tracktitan.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tracktitan.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.privasee.io/privacy-portal/64356fd7fe320800131b3ccd
- group: agent
  href: https://artifacts.apis.io/track-titan/llms/track-titan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/track-titan-llms.txt
- group: agent
  href: https://artifacts.apis.io/track-titan/well-known/track-titan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/track-titan-well-known.yml
- group: auth
  href: https://artifacts.apis.io/track-titan/security/track-titan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/track-titan-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/track-titan/terms/track-titan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/track-titan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/track-titan/eligibility/track-titan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/track-titan-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/track-titan/data-license/track-titan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/track-titan-data-license.yml
created: '2026-07-17'
description: Track Titan is a sim racing analytics and coaching platform that records in-game telemetry from simulators including iRacing, Assetto Corsa and ACC, the F1 series, Automobilista 2, Forza Motorsport, and Le Mans Ultimate, turning laps into time-loss analysis, AI coaching feedback, auto-installed esports car setups, and structured Academy learning content for a community of over 295,000 sim racers on PC and console. Founded by former professional sim racer and Porsche coach Max Teichert and backed by investors including Partech, Track Titan is a consumer product and publishes no public developer API, SDK, or documentation surface as of July 2026 (api.tracktitan.io serves only an internal backend service).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/track-titan.png
layout: provider
modified: '2026-07-21'
name: Track Titan
nav: Providers
network: true
overview: 'Track Titan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Sim Racing, Telemetry, and Gaming.


  Track Titan''s developer surface includes engineering blog, support, pricing, signup flow, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.3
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
screenshot: https://apis.io/screenshots/track-titan/track-titan-2026-09-02T164029.png
security:
- kind: domain-security
  name: Track Titan Domain Security
  slug: track-titan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: track-titan
tags:
- Company
- Consumer
- Sim Racing
- Telemetry
- Gaming
- Motorsports
- Coaching
- Analytics
website: https://www.tracktitan.io/
---
