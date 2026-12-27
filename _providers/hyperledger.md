---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Hyperledger Agentic Access
  operation_count: 1
  slug: hyperledger-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Hyperledger Fabric is a permissioned distributed ledger platform. Programmatic access is provided via the Fabric Gateway, peer gRPC APIs, and SDKs for chaincode invocation, ledger queries, and channel
  name: Hyperledger Fabric API
  slug: hyperledger-fabric-api
- description: Hyperledger FireFly is a multiparty system orchestration framework providing REST APIs for tokens, messages, identities, contracts, and events across multiple blockchain protocols.
  name: Hyperledger FireFly API
  slug: hyperledger-firefly-api
- description: Hyperledger Indy provides tools, libraries, and reusable components for decentralized identities rooted on blockchains. APIs are exposed via the Indy SDK and Indy Node REST endpoints.
  name: Hyperledger Indy API
  slug: hyperledger-indy-api
- description: Hyperledger Cacti (formerly Cactus) is a pluggable enterprise-grade framework for cross-chain transactions, providing connector plugins and REST APIs for interoperability across DLTs.
  name: Hyperledger Cacti API
  slug: hyperledger-cacti-api
- baseURL: https://besu.example.com
  baseurl_source: declared
  description: Standard Ethereum JSON-RPC methods.
  name: Hyperledger Eth API
  slug: hyperledger-eth-api
artifact_total: 16
collections:
- collection_type: open
  name: Hyperledger Besu JSON-RPC Eth API
  slug: open-hyperledger-eth-api
- collection_type: open
  name: Hyperledger Besu JSON-RPC API
  slug: open-hyperledger
common:
- group: commercial
  href: https://artifacts.apis.io/hyperledger/plans/hyperledger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperledger-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hyperledger/rate-limits/hyperledger-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyperledger-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hyperledger/finops/hyperledger-finops.yml
  title: ''
  type: FinOps
  url: finops/hyperledger-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.lfdecentralizedtrust.org/
- group: agent
  href: https://artifacts.apis.io/hyperledger/agentic-access/hyperledger-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hyperledger-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hyperledger/security/hyperledger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperledger-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyperledger-project
- group: docs
  title: Hyperledger Documentation
  type: Documentation
  url: https://www.hyperledger.org/use
- group: auth
  title: LF Decentralized Trust
  type: LFDecentralizedTrust
  url: https://lfdecentralizedtrust.org/
- group: build
  title: Hyperledger GitHub
  type: GitHubOrg
  url: https://github.com/hyperledger
- group: build
  title: LF Decentralized Trust GitHub
  type: LFDTGitHub
  url: https://github.com/LF-Decentralized-Trust
- group: other
  title: ''
  type: Wiki
  url: https://wiki.lfdecentralizedtrust.org/
- group: company
  title: ''
  type: Blog
  url: https://www.lfdecentralizedtrust.org/blog/rss.xml
created: '2026-03-16'
description: Hyperledger is an open source collaborative effort created to advance cross-industry blockchain technologies, originally hosted under the Linux Foundation and now stewarded by LF Decentralized Trust. It hosts enterprise-grade blockchain frameworks including Fabric, Besu, Indy, Iroha, and Cacti, along with tools like Firefly and Caliper for blockchain development, identity, and operations.
finops:
- has_sources: true
  method: generated
  name: Hyperledger Finops
  primary_unit: ''
  service_category: Blockchain & Distributed Ledger
  slug: hyperledger-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyperledger.png
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: hyperledger-jsonrpcrequest
- name: JsonRpcResponse
  property_count: 4
  slug: hyperledger-jsonrpcresponse
json_structures:
- name: Hyperledger Structure
  property_count: 0
  slug: hyperledger-structure
layout: provider
modified: '2026-05-19'
name: Hyperledger
nav: Providers
network: true
overview: 'Hyperledger publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Eth API, and 4 more. Tagged areas include Blockchain, Distributed Ledger, Enterprise, Linux Foundation, and Smart Contracts.


  The Hyperledger catalog on APIs.io includes 1 Spectral governance ruleset.


  Hyperledger''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Hyperledger Plans Pricing
  plan_count: 3
  slug: hyperledger-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Hyperledger Rate Limits
  slug: hyperledger-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Hyperledger — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: hyperledger-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.89
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.3
    catalog_earned_first_party: 0.0
    catalog_gap: 73.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 50.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 21.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hyperledger/hyperledger-2026-06-20T183044.png
security:
- kind: domain-security
  name: Hyperledger Domain Security
  slug: hyperledger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyperledger
tags:
- Blockchain
- Distributed Ledger
- Enterprise
- Linux Foundation
- Smart Contracts
website: https://www.lfdecentralizedtrust.org/
---
