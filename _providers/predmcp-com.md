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
  href: https://artifacts.apis.io/predmcp-com/llms/predmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/predmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/predmcp-com/well-known/predmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/predmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/predmcp-com/hosts/predmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/predmcp-com-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://predmcp.com/signup
- group: auth
  href: https://artifacts.apis.io/predmcp-com/security/predmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/predmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://predmcp.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://predmcp.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RavioleLabs
- group: operate
  title: ''
  type: Support
  url: https://x.com/LeRaviole_
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://predmcp.com/mcp
  - status: 200
    url: https://predmcp.com/
  reason: no-developer-program
  state: none
created: '2026-11-21'
description: PredMCP provides safe, read‑only market data for AI trading agents. It aggregates signals from Polymarket prediction markets, Hyperliquid perpetuals, and HIP‑4 native predictions, offering tools that deliver market data, orderbooks, funding rates, whale activity, and divergence signals. The platform is open‑source, emphasizes security by design, and does not expose any execution endpoints or private keys, ensuring agents can only read data and not trade directly.
image: https://predmcp.com/og-image.png
layout: provider
modified: '2026-11-21'
name: PredMCP
nav: Providers
network: true
overview: 'PredMCP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Market Data, Artificial Intelligence, Trading Agents, and Open Source.


  PredMCP''s developer surface includes signup flow, pricing, support, and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.06
      facet: regulatory
      mean: 20.6
      score: 6.9
      weight: 0.15
    base: 10.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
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
  name: PredMCP Domain Security
  slug: predmcp-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: predmcp-com
tags:
- Company
- Market Data
- Artificial Intelligence
- Trading Agents
- Open Source
website: https://predmcp.com/
---
