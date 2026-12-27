---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Idle Finance Agentic Access
  operation_count: 3
  slug: idle-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Idle Finance REST API endpoint for Polygon zkEVM network, providing pool and TVL data for Yield Tranches vaults deployed on Polygon zkEVM.
  name: Idle Finance Polygon zkEVM API
  slug: idle-finance-polygon-zkevm-api
- description: Idle Finance REST API endpoint for the Optimism network, providing pool and TVL data for Yield Tranches vaults deployed on Optimism.
  name: Idle Finance Optimism API
  slug: idle-finance-optimism-api
- baseURL: https://api.idle.finance
  baseurl_source: declared
  description: Best Yield and Yield Tranches vault pool data
  name: Idle Finance Pools API
  slug: idle-pools-api
- baseURL: https://api.idle.finance
  baseurl_source: declared
  description: Historical daily yield rate data for Best Yield vaults
  name: Idle Finance Rates API
  slug: idle-rates-api
- baseURL: https://api.idle.finance
  baseurl_source: declared
  description: Total value locked metrics per underlying token
  name: Idle Finance TVL API
  slug: idle-tvl-api
artifact_total: 22
collections:
- collection_type: open
  name: Idle Finance Pools API
  slug: open-idle-pools-api
- collection_type: open
  name: Idle Finance Pools Rates API
  slug: open-idle-rates-api
- collection_type: open
  name: Idle Finance Pools TVL API
  slug: open-idle-tvl-api
common:
- group: commercial
  href: https://artifacts.apis.io/idle/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/idle/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/idle/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/idle/agentic-access/idle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/idle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/idle/security/idle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/idle/authentication/idle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/idle-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.idle.finance/developers/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://idlefinance.typeform.com/to/CzRkDH
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Idle-Finance
- group: other
  title: ''
  type: Governance
  url: https://gov.idle.finance
- group: other
  title: ''
  type: Governance Tally
  url: https://tally.xyz/gov/idle
- group: auth
  title: ''
  type: Bug Bounty
  url: https://immunefi.com/bounty/idlefinance/
- group: operate
  title: ''
  type: Status
  url: https://status.idle.finance
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/mpySAJp
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/idlefinance
- group: company
  title: ''
  type: Blog
  url: https://medium.com/idle-finance
- group: company
  title: ''
  type: Website
  url: https://idle.finance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://idle.finance/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://idle.finance/privacy
created: '2026-06-14'
description: Idle Finance is a decentralized yield automation protocol that has operated since 2019, enabling users and integrators to optimize yield generation across DeFi. The platform offers REST APIs for querying Best Yield and Yield Tranches pools, APY and TVL metrics, historical rates, and governance staking information. Idle aggregates yield sources across protocols such as Compound, Aave, Morpho, and Clearpool, and supports multiple chains including Ethereum, Polygon, Polygon zkEVM, and Optimism.
examples:
- key_count: 4
  name: Get Pools
  slug: get-pools
- key_count: 4
  name: Get Rates By Address
  slug: get-rates-by-address
- key_count: 4
  name: Get Tvls
  slug: get-tvls
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/idle.png
json_schemas:
- name: Pool
  property_count: 8
  slug: pool
- name: RateRecord
  property_count: 4
  slug: rate-record
- name: UnderlyingAllocation
  property_count: 3
  slug: underlying-allocation
jsonld:
- class_count: 0
  name: Idle Finance Context
  property_count: 0
  slug: idle-finance
layout: provider
modified: '2026-06-14'
name: Idle Finance
nav: Providers
network: true
overview: 'Idle Finance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Pools API, Rates API, TVL API, and 2 more. Tagged areas include DeFi, Yield Optimization, Finance, Cryptocurrency, and Staking.


  The Idle Finance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Idle Finance''s developer surface includes authentication, documentation, status page, engineering blog, and 15 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 14
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Idle Finance — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: idle-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 29.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.81
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 64.4
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/idle/idle-2026-06-20T183210.png
security:
- kind: authentication
  name: Idle Finance Authentication
  slug: idle-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Idle Finance Domain Security
  slug: idle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: idle
tags:
- DeFi
- Yield Optimization
- Finance
- Cryptocurrency
- Staking
- Governance
- TVL
- APY
website: https://idle.finance
---
