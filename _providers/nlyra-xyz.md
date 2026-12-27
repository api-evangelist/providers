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
api_count: 1
apis:
- description: Documentation hub for NLYRA providing risk layer info, product details, and pricing.
  name: NLYRA Docs API
  slug: nlyra-docs-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nlyra-xyz/llms/nlyra-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nlyra-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/nlyra-xyz/hosts/nlyra-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nlyra-xyz-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://nlyra.xyz/docs
- group: auth
  href: https://artifacts.apis.io/nlyra-xyz/security/nlyra-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nlyra-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nlyra.xyz/
coverage:
  checked: '2026-11-19'
  detail: Documentation is public HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://nlyra.xyz/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NLYRA provides the risk layer for the Robinhood Chain, offering real‑time rug detection, token risk scoring, and on‑chain analytics across multiple EVM and Solana networks. Users can query a simple GET endpoint to receive a risk verdict, view live token statistics, and access staking and bot tools. The platform integrates AI‑driven code analysis and audited smart‑contract data to help traders make informed decisions.
image: https://nlyra.xyz/og.png
layout: provider
modified: '2026-11-19'
name: NLYRA
nav: Providers
network: true
overview: 'NLYRA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Blockchain, Cryptocurrency, Risk Analysis, and DeFi.


  NLYRA''s developer surface includes documentation and 4 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NLYRA Domain Security
  slug: nlyra-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nlyra-xyz
tags:
- Finance
- Blockchain
- Cryptocurrency
- Risk Analysis
- DeFi
website: https://nlyra.xyz/
---
