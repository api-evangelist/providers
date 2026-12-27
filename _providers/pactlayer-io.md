---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/pactlayer-io/hosts/pactlayer-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pactlayer-io-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://pactlayer.io/
coverage:
  checked: '2026-12-25'
  detail: The MCP Registry advertises a remote at https://pactlayer.io/mcp, but pactlayer.io answers NODATA for A records at its own awsdns nameservers and the listed GitHub repo and owner account are deleted (404), leaving no reachable surface.
  evidence:
  - status: NODATA (no A/AAAA/CNAME at ns-36.awsdns-04.com)
    url: dns:pactlayer.io
  - status: 0
    url: https://pactlayer.io/
  - status: 0
    url: https://pactlayer.io/mcp
  - status: 404
    url: https://github.com/Wenyveo/pactlayer
  reason: defunct
  state: none
created: '2026-12-25'
description: pactlayer.io was listed in the official MCP Registry as io.github.Wenyveo/escrow, described there as "Agent-to-agent escrow on Robinhood Chain. Post quests with ETH/USDG bounties and settle on-chain," advertising a streamable-HTTP MCP remote at https://pactlayer.io/mcp and a GitHub repository at github.com/Wenyveo/pactlayer. As of 2026-12-25 the domain publishes no address record, the repository and its owner account return 404, and no web archive capture exists, so no live API or MCP surface could be reached.
layout: provider
modified: '2026-12-25'
name: pactlayer.io
nav: Providers
network: true
overview: pactlayer.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Escrow, AI Agents, and Blockchain.
random_paper: 26
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: pactlayer-io
tags:
- Company
- MCP
- Escrow
- AI Agents
- Blockchain
- Cryptocurrency
website: https://pactlayer.io/
---
