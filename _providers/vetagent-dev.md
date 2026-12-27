---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/vetagent-dev/llms/vetagent-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vetagent-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/vetagent-dev/hosts/vetagent-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vetagent-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/vetagent-dev/vendors/vetagent-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vetagent-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vetagent-dev/security/vetagent-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetagent-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vetagent.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vetagent.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vetagent.dev/terms
- group: docs
  title: ''
  type: APIReference
  url: https://vetagent.dev/api
- group: agent
  title: ''
  type: llms.txt
  url: https://vetagent.dev/llms.txt
coverage:
  checked: '2026-11-28'
  detail: The provider's API page at https://vetagent.dev/api returns HTML with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://vetagent.dev/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: VetAgent provides a pre‑trade token risk checking API for AI agents, allowing them to assess token liquidity, sell‑simulation and tax evidence across eight chains (Ethereum, BSC, Base, Polygon, Arbitrum, Optimism, Avalanche, Solana). The service is free, requires no API key, and returns risk levels (low/medium/high/unknown) plus liquidity data. It logs only aggregate counts and does not store queried addresses.
image: https://vetagent.dev/og.png
layout: provider
modified: '2026-11-27'
name: VetAgent
nav: Providers
network: true
overview: 'VetAgent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Token Risk, AI Agents, Pre‑trade Checks, and Liquidity Assessment.


  VetAgent''s developer surface includes API reference and 8 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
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
  name: VetAgent Domain Security
  slug: vetagent-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vetagent-dev
tags:
- Token Risk
- AI Agents
- Pre‑trade Checks
- Liquidity Assessment
website: https://vetagent.dev/
---
