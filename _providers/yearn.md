---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Yearn Finance Agentic Access
  operation_count: 9
  slug: yearn-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: An integrated indexing service and GraphQL API providing comprehensive data on Yearn V2 and V3 vault ecosystems, including contract snapshots, event histories, vault-strategy relationships, fees, rewa
  name: Kong GraphQL API
  slug: kong-graphql-api
- baseURL: https://ydaemon.yearn.fi
  baseurl_source: declared
  description: Supported blockchain network information
  name: Yearn Finance Chains API
  slug: yearn-chains-api
- baseURL: https://ydaemon.yearn.fi
  baseurl_source: declared
  conformant_ops: 0
  description: Protocol information and metadata
  name: Yearn Finance Info API
  slug: yearn-info-api
- baseURL: https://ydaemon.yearn.fi
  baseurl_source: declared
  description: Total Value Locked metrics
  name: Yearn Finance TVL API
  slug: yearn-tvl-api
- baseURL: https://ydaemon.yearn.fi
  baseurl_source: declared
  conformant_ops: 0
  description: Endpoints for querying Yearn vault data
  name: Yearn Finance Vaults API
  slug: yearn-vaults-api
artifact_total: 18
collections:
- collection_type: open
  name: Yearn Finance yDaemon REST Chains API
  slug: open-yearn-chains-api
- collection_type: open
  name: Yearn Finance yDaemon REST Chains Info API
  slug: open-yearn-info-api
- collection_type: open
  name: Yearn Finance yDaemon REST Chains TVL API
  slug: open-yearn-tvl-api
- collection_type: open
  name: Yearn Finance yDaemon REST Chains Vaults API
  slug: open-yearn-vaults-api
common:
- group: commercial
  href: https://artifacts.apis.io/yearn/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/yearn/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yearn/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://yearn.fi
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/yearn/kong/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/yearn/kong/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/yearn/agentic-access/yearn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yearn-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yearn/security/yearn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yearn-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/yearn/terms/yearn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yearn-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/yearn/data-license/yearn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yearn-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/yearn/webops-skills
description: Yearn Finance is a DeFi yield aggregator that automates yield farming strategies across EVM-compatible networks. It provides REST and GraphQL APIs for accessing vault data, APY rates, strategy information, user positions, TVL metrics, and protocol analytics across Ethereum, Optimism, Polygon, Fantom, Base, and Arbitrum.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: Yearn Finance's Kong GraphQL API is an integrated indexing and querying service that provides comprehensive on-chain data for Yearn V2 and V3 vault ecosystems. It exposes vault snapshots, strategy dat
  name: Yearn Finance GraphQL API
  slug: yearn-graphql
image: https://yearn.fi/logo.svg
json_schemas:
- name: Vault
  property_count: 22
  slug: vault
jsonld:
- class_count: 37
  name: context Context
  property_count: 11
  slug: context
layout: provider
modified: '2026-09-16'
name: Yearn Finance
nav: Providers
network: true
overview: 'Yearn Finance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Chains API, Info API, TVL API, and 2 more. Tagged areas include DeFi, Yield Aggregator, Vault, EVM, and Web3.


  The Yearn Finance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 23
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Yearn Finance — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: yearn-jsonschema-spectral-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: base
      contribution: -2.96
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 29.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 60.9
    developer_ergonomics: 15.6
    discoverability: 73.2
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 25.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/yearn/yearn-2026-06-20T201735.png
security:
- kind: domain-security
  name: Yearn Finance Domain Security
  slug: yearn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yearn
tags:
- DeFi
- Yield Aggregator
- Vault
- EVM
- Web3
- Blockchain
- Finance
website: https://yearn.fi
---
