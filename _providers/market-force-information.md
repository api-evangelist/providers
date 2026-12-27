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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Market Force Information, discovered via secondary-market listing. No public machine‑readable contract was found.
  name: Market Force Information API
  slug: market-force-information-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/market-force-information/well-known/market-force-information-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/market-force-information-well-known.yml
- group: other
  href: https://artifacts.apis.io/market-force-information/hosts/market-force-information-hosts.yml
  title: ''
  type: Hosts
  url: hosts/market-force-information-hosts.yml
- group: other
  href: https://artifacts.apis.io/market-force-information/vendors/market-force-information-vendors.yml
  title: ''
  type: Vendors
  url: vendors/market-force-information-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.secondmarket.com/hc/en-us
- group: auth
  href: https://artifacts.apis.io/market-force-information/security/market-force-information-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/market-force-information-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fe.secondmarket.com/preplatform/
coverage:
  checked: '2026-12-15'
  detail: Front‑door page renders a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://fe.secondmarket.com/preplatform/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: 'Market Force Information is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-15'
name: Market Force Information
nav: Providers
network: true
overview: 'Market Force Information is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Market Force Information''s developer surface includes support and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 5.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.42
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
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
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Market Force Information Domain Security
  slug: market-force-information-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: market-force-information
tags:
- Company
website: https://fe.secondmarket.com/preplatform/
---
