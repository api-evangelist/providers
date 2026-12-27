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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.ampleforth.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ampleforth.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.ampleforth.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fragmentsorg
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/mptQ49m
- group: operate
  title: ''
  type: Community
  url: https://forum.ampleforth.org/
- group: agent
  href: https://artifacts.apis.io/ampleforth/llms/ampleforth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ampleforth-llms.txt
- group: auth
  href: https://artifacts.apis.io/ampleforth/security/ampleforth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ampleforth-domain-security.yml
created: '2026-07-17'
description: Ampleforth is a decentralized finance (DeFi) protocol behind AMPL, a price-stable but supply-elastic cryptocurrency that targets the CPI-adjusted 2019 US dollar by algorithmically adjusting token supply (rebasing) across all holders rather than moving price. The ecosystem spans the AMPL rebasing token, Wrapped AMPL (WAMPL), the FORTH governance token and DAO, and the SPOT inflation-resistant store-of-value protocol built on tranched AMPL collateral. Ampleforth is open-source (smart contracts under the fragmentsorg GitHub organization, working name uFragments), audited, and deployed on Ethereum with cross-chain support. Surfaced as a portfolio company of pantera-capital and enriched in the API Evangelist network from its public docs, GitHub org, blog, and community channels; it publishes protocol documentation and an llms.txt but no REST/HTTP API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ampleforth.png
layout: provider
modified: '2026-07-17'
name: Ampleforth
nav: Providers
network: true
overview: 'Ampleforth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Blockchain, and Ethereum.


  Ampleforth''s developer surface includes documentation, engineering blog, support, and 5 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.65
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ampleforth/ampleforth-2026-07-25T200137.png
security:
- kind: domain-security
  name: Ampleforth Domain Security
  slug: ampleforth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ampleforth
tags:
- Company
- Cryptocurrency
- DeFi
- Blockchain
- Ethereum
- Stablecoins
- Governance
- Smart Contracts
website: https://www.ampleforth.org/
---
