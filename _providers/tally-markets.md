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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tally-markets/llms/tally-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tally-markets-llms.txt
- group: agent
  href: https://artifacts.apis.io/tally-markets/well-known/tally-markets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tally-markets-well-known.yml
- group: other
  href: https://artifacts.apis.io/tally-markets/hosts/tally-markets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tally-markets-hosts.yml
- group: other
  href: https://artifacts.apis.io/tally-markets/vendors/tally-markets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tally-markets-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tally.markets/terms
- group: operate
  title: ''
  type: Support
  url: https://tally.markets/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tally.markets/privacy
- group: start
  title: ''
  type: Login
  url: https://tally.markets/sign-in
- group: auth
  href: https://artifacts.apis.io/tally-markets/security/tally-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tally-markets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tally.markets/
coverage:
  checked: '2026-11-26'
  detail: No public API documentation or contract was found; the API reference page returns 404.
  evidence:
  - status: 404
    url: https://tally.markets/api
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Tally is an AI risk officer platform that helps traders assess and manage AI‑assisted trading strategies. It lets users draft investment theses, set risk criteria, and track decisions across market changes. The service stores theses, criteria, readings, and outcomes, offering transparent risk documentation and compliance support. Tally integrates with ChatGPT and Claude for idea generation, but does not execute trades itself.
layout: provider
modified: '2026-11-26'
name: Tally
nav: Providers
network: true
overview: 'Tally is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Trading and Artificial Intelligence.


  Tally''s developer surface includes support and 9 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.6
      score: 13.4
      weight: 0.15
    base: 10.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tally Domain Security
  slug: tally-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tally-markets
tags:
- Trading
- Artificial Intelligence
website: https://tally.markets/
---
