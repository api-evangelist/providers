---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://flipsidecrypto.xyz'', ''status'': 301, ''note'': ''declared website redirects to https://www.edisyl.com/ — a different registrable domain (flipsidecrypto.xyz -> edisyl.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Flipside Crypto Agentic Access
  operation_count: 1
  slug: flipside-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api-v2.flipsidecrypto.xyz/json-rpc
  baseurl_source: declared
  description: The JSON-RPC API from Flipside Crypto — 1 operation(s) for json-rpc.
  name: Flipside Crypto JSON-RPC API
  slug: flipside-json-rpc-api
artifact_total: 10
collections:
- collection_type: open
  name: Flipside Crypto Data JSON-RPC API
  slug: open-flipside-json-rpc-api
- collection_type: open
  name: Flipside Crypto Data API
  slug: open-flipside
common:
- group: agent
  href: https://artifacts.apis.io/flipside/agentic-access/flipside-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flipside-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flipside/security/flipside-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flipside-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flipside/authentication/flipside-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flipside-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FlipsideCrypto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flipside-crypto
- group: company
  title: ''
  type: Website
  url: https://flipsidecrypto.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flipsidecrypto.xyz
- group: commercial
  href: https://artifacts.apis.io/flipside/plans/flipside-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flipside-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flipside/rate-limits/flipside-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flipside-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flipside/finops/flipside-finops.yml
  title: ''
  type: FinOps
  url: finops/flipside-finops.yml
created: '2026-06-21'
description: Flipside Crypto is a blockchain analytics platform that lets analysts and developers run SQL queries against curated, Snowflake-backed on-chain datasets covering Ethereum, Solana, and 20+ other chains. The Data API exposes query execution and result retrieval over a JSON-RPC-style HTTP interface at api-v2.flipsidecrypto.xyz, authenticated with an x-api-key. In May 2026 Flipside sold its blockchain data business to SonarX and refocused on its edisyl enterprise AI platform; this catalog documents the Flipside Data API as published.
finops:
- has_sources: true
  method: generated
  name: Flipside Crypto Finops
  primary_unit: ''
  service_category: Analytics
  slug: flipside-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flipside.png
layout: provider
modified: '2026-06-21'
name: Flipside Crypto
nav: Providers
network: true
overview: 'Flipside Crypto publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: JSON-RPC API. Tagged areas include Blockchain, Analytics, SQL, Web3, and Data.


  The Flipside Crypto catalog on APIs.io includes 1 Spectral governance ruleset.


  Flipside Crypto''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Flipside Crypto Plans Pricing
  plan_count: 4
  slug: flipside-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: Flipside Crypto Rate Limits
  slug: flipside-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Flipside Crypto API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: flipside-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.33
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.3
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flipside/flipside-2026-07-25T214804.png
security:
- kind: authentication
  name: Flipside Crypto Authentication
  slug: flipside-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Flipside Crypto Domain Security
  slug: flipside-domain-security
  summary_line: TLSv1.3 · HSTS
slug: flipside
tags:
- Blockchain
- Analytics
- SQL
- Web3
- Data
website: https://flipsidecrypto.xyz
---
