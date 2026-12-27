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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OlympusDAO Agentic Access
  operation_count: 22
  slug: olympusdao-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- description: 'Serverless GCP Cloud Function that returns the current OHM circulating supply as a plain-text numeric string. Reads from a one-hour Firestore cache backed by the Olympus Protocol Metrics API. Used by '
  name: Olympus OHM Circulating Supply API
  slug: olympus-ohm-circulating-supply-api
- description: Serverless GCP Cloud Function that returns the current OHM total supply as a plain-text numeric string. Reads from a one-hour Firestore cache backed by the Olympus Protocol Metrics API. Used by CoinGe
  name: Olympus OHM Total Supply API
  slug: olympus-ohm-total-supply-api
- baseURL: https://treasury-subgraph-api.olympusdao.finance
  baseurl_source: declared
  conformant_ops: 1
  description: API health and readiness endpoints.
  name: OlympusDAO Health API
  slug: olympusdao-health-api
- baseURL: https://treasury-subgraph-api.olympusdao.finance
  baseurl_source: declared
  conformant_ops: 0
  description: Deprecated WunderGraph-compatible /operations routes.
  name: OlympusDAO Legacy API
  slug: olympusdao-legacy-api
- baseURL: https://treasury-subgraph-api.olympusdao.finance
  baseurl_source: declared
  conformant_ops: 1
  description: Date bounds and indexer metadata.
  name: OlympusDAO Metadata API
  slug: olympusdao-metadata-api
- baseURL: https://treasury-subgraph-api.olympusdao.finance
  baseurl_source: declared
  description: Daily OHM supply attribution records.
  name: OlympusDAO OHM Supply API
  slug: olympusdao-ohm-supply-api
- baseURL: https://treasury-subgraph-api.olympusdao.finance
  baseurl_source: declared
  description: Daily cross-chain OHM protocol metrics.
  name: OlympusDAO Protocol Metrics API
  slug: olympusdao-protocol-metrics-api
- baseURL: https://treasury-subgraph-api.olympusdao.finance
  baseurl_source: declared
  description: Daily treasury asset holdings.
  name: OlympusDAO Treasury API
  slug: olympusdao-treasury-api
artifact_total: 28
collections:
- collection_type: open
  name: Olympus Protocol Metrics Health API
  slug: open-olympusdao-health-api
- collection_type: open
  name: Olympus Protocol Metrics Health Legacy API
  slug: open-olympusdao-legacy-api
- collection_type: open
  name: Olympus Protocol Metrics Health Metadata API
  slug: open-olympusdao-metadata-api
- collection_type: open
  name: Olympus Protocol Metrics Health OHM Supply API
  slug: open-olympusdao-ohm-supply-api
- collection_type: open
  name: Olympus Health Protocol Metrics API
  slug: open-olympusdao-protocol-metrics-api
- collection_type: open
  name: Olympus Protocol Metrics Health Treasury API
  slug: open-olympusdao-treasury-api
common:
- group: commercial
  href: https://artifacts.apis.io/olympusdao/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/olympusdao/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/olympusdao/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://olympusdao.finance
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/OlympusDAO/coingecko-api/issues
- group: agent
  href: https://artifacts.apis.io/olympusdao/agentic-access/olympusdao-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/olympusdao-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/olympusdao/security/olympusdao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olympusdao-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://olympusdao.medium.com/feed
created: '2021-05-01'
description: OlympusDAO is a decentralized reserve currency protocol built on Ethereum that pioneered protocol-owned liquidity (POL). The Olympus protocol issues OHM, a crypto-native reserve currency backed by a diversified treasury of on-chain assets across Ethereum, Arbitrum, Base, Polygon, Fantom, and Berachain. OlympusDAO provides public REST APIs for querying daily OHM supply, treasury asset holdings, protocol metrics (price, APY, index), and bond market data — powering the Olympus Treasury Dashboard and third-party integrations such as CoinGecko.
examples:
- key_count: 4
  name: Daily Metrics Request
  slug: daily-metrics-request
- key_count: 2
  name: Daily Metrics Response
  slug: daily-metrics-response
- key_count: 2
  name: Ohm Supply Response
  slug: ohm-supply-response
- key_count: 2
  name: Treasury Assets Response
  slug: treasury-assets-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://www.olympusdao.finance/images/og-image.png
json_schemas:
- name: DailyMetric
  property_count: 14
  slug: daily-metric
- name: OhmSupplyRecord
  property_count: 6
  slug: ohm-supply-record
- name: TreasuryAsset
  property_count: 10
  slug: treasury-asset
jsonld:
- class_count: 0
  name: Olympusdao Context
  property_count: 0
  slug: olympusdao
layout: provider
modified: '2026-09-16'
name: OlympusDAO
nav: Providers
network: true
overview: 'OlympusDAO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Health API, Legacy API, Metadata API, and 5 more. Tagged areas include DeFi, Protocol-Owned Liquidity, Reserve Currency, Treasury, and Staking.


  The OlympusDAO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OlympusDAO''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 21
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OlympusDAO — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: olympusdao-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 25.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 57.4
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 24.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/olympusdao/olympusdao-2026-06-20T190659.png
security:
- kind: domain-security
  name: OlympusDAO Domain Security
  slug: olympusdao-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: olympusdao
tags:
- DeFi
- Protocol-Owned Liquidity
- Reserve Currency
- Treasury
- Staking
- Bonds
- OHM
- Ethereum
- Web3
website: https://olympusdao.finance
---
