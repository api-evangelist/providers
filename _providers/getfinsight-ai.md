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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FinSight provides an intelligence layer for modern finance, aggregating market data, news, and AI‑generated commentary.
  name: FinSight API
  slug: finsight-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/getfinsight-ai/security/getfinsight-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getfinsight-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/getfinsight-ai/well-known/getfinsight-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getfinsight-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getfinsight-ai/hosts/getfinsight-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getfinsight-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getfinsight-ai/vendors/getfinsight-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getfinsight-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://getfinsight.ai/
- group: start
  title: ''
  type: SignUp
  url: https://getfinsight.ai/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getfinsight.ai/privacy
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host.
  evidence:
  - status: 404
    url: https://api.getfinsight.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: FinSight provides an intelligence layer for modern finance, aggregating market data, news, and AI‑generated commentary to help investors understand why markets move. The platform offers real‑time price‑volume charts, technical indicators, and macro‑level insights across global assets, aiming to turn scattered information into clear, actionable signals without giving investment advice.
layout: provider
modified: '2026-11-09'
name: FinSight
nav: Providers
network: true
overview: 'FinSight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Market Data, AI Commentary, Signal Scanning, and Live Prices.


  FinSight''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 20.6
      score: 11.9
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getfinsight-ai/getfinsight-ai-2026-12-08T212050.png
security:
- kind: domain-security
  name: FinSight Domain Security
  slug: getfinsight-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getfinsight-ai
tags:
- Market Data
- AI Commentary
- Signal Scanning
- Live Prices
website: https://getfinsight.ai/
---
