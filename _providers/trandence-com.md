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
  href: https://artifacts.apis.io/trandence-com/llms/trandence-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trandence-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trandence-com/well-known/trandence-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trandence-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trandence-com/hosts/trandence-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trandence-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trandence-com/vendors/trandence-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trandence-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trandence.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://trandence.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trandence.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/trandence-com/security/trandence-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trandence-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trandence.com/
coverage:
  checked: '2026-11-27'
  detail: API reference page returns 404 and no OpenAPI spec is available on the API host.
  evidence:
  - status: 404
    url: https://api.trandence.com/openapi.json
  - status: 404
    url: https://api.trandence.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Trandence provides a free, comprehensive trading journal for day traders, offering automatic behavioral detection, AI‑powered insights, and multi‑broker sync. It tracks trades, emotions, and performance across US and Canadian equities and options, delivering analytics like commission drag, over‑trading flags, and readiness scores without charging users.
layout: provider
modified: '2026-11-26'
name: Trandence
nav: Providers
network: true
overview: 'Trandence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Trading, Journals, Free, Artificial Intelligence, and Behavioral-Detection.


  Trandence''s developer surface includes support and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.06
      facet: regulatory
      mean: 20.6
      score: 6.9
      weight: 0.15
    base: 6.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trandence Domain Security
  slug: trandence-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: trandence-com
tags:
- Trading
- Journals
- Free
- Artificial Intelligence
- Behavioral-Detection
website: https://trandence.com/
---
