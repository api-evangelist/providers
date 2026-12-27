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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/stopovercity-com/llms/stopovercity-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stopovercity-com-llms.txt
- group: other
  href: https://artifacts.apis.io/stopovercity-com/hosts/stopovercity-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stopovercity-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stopovercity-com/vendors/stopovercity-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stopovercity-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stopovercity-com/security/stopovercity-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stopovercity-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stopovercity.com/
- group: company
  title: ''
  type: About
  url: https://stopovercity.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stopovercity.com/terms/
coverage:
  checked: '2026-11-26'
  detail: No public API documentation or machine-readable contract was found on the company's website.
  evidence:
  - status: 200
    url: https://stopovercity.com/
  reason: not-a-software-company
  state: none
created: '2026-11-26'
description: StopoverCity is a flight comparison service that helps travelers find cheaper itineraries by adding free stopover cities. It operates by searching live airline prices, presenting two separate tickets for each leg, and earning commission from booking partners without charging users. The platform emphasizes transparency, no markups, and provides AI‑assisted trip planning. Based in the United Kingdom, it aims to make multi‑city travel affordable and enjoyable.
layout: provider
modified: '2026-11-26'
name: StopoverCity
nav: Providers
network: true
overview: StopoverCity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Flights, Booking, Stopover, and Multi‑city.
random_paper: 23
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 5.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StopoverCity Domain Security
  slug: stopovercity-com-domain-security
  summary_line: TLSv1.3
slug: stopovercity-com
tags:
- Flights
- Booking
- Stopover
- Multi‑city
website: https://stopovercity.com/
---
