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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/preipocom/llms/preipocom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/preipocom-llms.txt
- group: agent
  href: https://artifacts.apis.io/preipocom/well-known/preipocom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/preipocom-well-known.yml
- group: other
  href: https://artifacts.apis.io/preipocom/hosts/preipocom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/preipocom-hosts.yml
- group: other
  href: https://artifacts.apis.io/preipocom/vendors/preipocom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/preipocom-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.pre-ipo.com/blog
- group: auth
  href: https://artifacts.apis.io/preipocom/security/preipocom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preipocom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pre-ipo.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: error
    url: https://api.pre-ipo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: PRE-IPO is a liquidity enabler that buys and sells pre-IPO shares of venture‑backed technology companies. It sources deals from late‑stage startups, offering existing shareholders, founders, employees and early investors a way to monetize equity before a public offering. The platform monitors tech market fundraising, curates club‑deal opportunities, and provides investors with access to high‑growth private companies across Europe and the United States.
image: https://static.wixstatic.com/media/6c2d64_a0a745dd8c98410aa7d3809d7fcdba86%7Emv2.png/v1/fit/w_2500,h_1330,al_c/6c2d64_a0a745dd8c98410aa7d3809d7fcdba86%7Emv2.png
layout: provider
modified: '2026-12-17'
name: PreIPO
nav: Providers
network: true
overview: 'PreIPO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Private Equity, Liquidity, and Venture Capital.


  PreIPO''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 7.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PreIPO Domain Security
  slug: preipocom-domain-security
  summary_line: TLSv1.3 · HSTS
slug: preipocom
tags:
- Company
- Finance
- Private Equity
- Liquidity
- Venture Capital
- Marketplace
website: https://www.pre-ipo.com
---
