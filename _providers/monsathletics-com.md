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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/monsathletics-com/well-known/monsathletics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monsathletics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/monsathletics-com/hosts/monsathletics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monsathletics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/monsathletics-com/vendors/monsathletics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monsathletics-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monsathletics.com/terms
- group: operate
  title: ''
  type: Support
  url: https://monsathletics.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monsathletics.com/privacy
- group: auth
  href: https://artifacts.apis.io/monsathletics-com/security/monsathletics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monsathletics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monsathletics.com/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI or other machine-readable contract was found at the API host api.monsathletics.com.
  evidence:
  - status: NXDOMAIN
    url: https://api.monsathletics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: MONS Athletics provides a triathlon coaching platform for iPhone and Apple Watch users. The service lets athletes add races, track training plans, and receive daily coaching across running, cycling, swimming, kettlebells, and yoga. It integrates with Apple Health and offers personalized guidance to help athletes achieve their performance goals.
image: https://monsathletics.com/og-home.png
layout: provider
modified: '2026-11-19'
name: MONS Athletics
nav: Providers
network: true
overview: 'MONS Athletics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Coaching, Fitness, Triathlon, and Apple.


  MONS Athletics'' developer surface includes support and 7 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: MONS Athletics Domain Security
  slug: monsathletics-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: monsathletics-com
tags:
- Sports
- Coaching
- Fitness
- Triathlon
- Apple
website: https://monsathletics.com/
---
