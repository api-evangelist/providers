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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for Stake.link liquid staking protocol providing endpoints for staking, price analytics, and DeFi program data.
  name: StakeLink API
  slug: stakelink-api
- description: 'stake.link API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: stake.link API
  slug: stakedotlink-money-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/stakedotlink-money/capabilities/stakedotlink-money-capability-edges.yml
  title: stake.link Business Capability Map
  type: CapabilityMap
  url: capabilities/stakedotlink-money-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/stakedotlink-money/rules/stakedotlink-money-rules.yml
  title: ''
  type: Spectral
  url: rules/stakedotlink-money-rules.yml
- group: design
  href: https://artifacts.apis.io/stakedotlink-money/vocabulary/stakedotlink-money-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stakedotlink-money-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stakedotlink-money/conformance/stakedotlink-money-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stakedotlink-money-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stakedotlink-money/llms/stakedotlink-money-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stakedotlink-money-llms.txt
- group: auth
  href: https://artifacts.apis.io/stakedotlink-money/well-known/stakedotlink-money-stake-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stakedotlink-money-stake-security.txt
- group: agent
  href: https://artifacts.apis.io/stakedotlink-money/well-known/stakedotlink-money-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stakedotlink-money-well-known.yml
- group: other
  href: https://artifacts.apis.io/stakedotlink-money/hosts/stakedotlink-money-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stakedotlink-money-hosts.yml
- group: other
  href: https://artifacts.apis.io/stakedotlink-money/vendors/stakedotlink-money-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stakedotlink-money-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stakedotlink-money/security/stakedotlink-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stakedotlink-money-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stakedotlink.money/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stake.link
- group: start
  title: ''
  type: DeveloperPortal
  url: https://stake.link
- group: operate
  title: ''
  type: Support
  url: https://stake.link/support
- group: company
  title: ''
  type: Blog
  url: https://stake.link/blog
coverage:
  checked: '2026-11-25'
  detail: Docs are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://stake.link
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Stake.link is a liquid staking protocol for the Chainlink ecosystem, founded by a consortium of 15 Chainlink node operators. It provides a public dashboard with LINK and POL price analytics, DeFi program cards, priority pool data, and reSDL statistics, offering free, wallet‑free planning tools and a public MCP surface for agents and builders.
image: https://www.stakedotlink.money/opengraph-image?v=20261122120751
layout: provider
modified: '2026-11-25'
name: stake.link
nav: Providers
network: true
overview: 'stake.link is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Blockchain, DeFi, Staking, and Chainlink.


  The stake.link catalog on APIs.io includes 1 Spectral governance ruleset.


  stake.link''s developer surface includes documentation, support, engineering blog, and 12 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: stake.link API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: stakedotlink-money-rules
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.97
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: stake.link Domain Security
  slug: stakedotlink-money-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stakedotlink-money
tags:
- Finance
- Blockchain
- DeFi
- Staking
- Chainlink
website: https://stakedotlink.money/
---
