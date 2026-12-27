---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for querying Arweave transaction and block metadata by tags, owner addresses, recipients, block height ranges, and transaction IDs. Supports cursor-based pagination and sorting. Primary en
  name: Arweave GraphQL API
  slug: arweave-graphql-api
- description: Managed bundling upload service (ar.io Turbo) that implements ANS-104 bundling for high-throughput data uploads to Arweave. Handles millions of uploads daily with automatic retry, sub-100 KiB free tie
  name: Arweave Turbo Upload API
  slug: arweave-turbo-upload-api
- baseURL: https://arweave.net/graphql
  baseurl_source: declared
  description: Account balance and wallet information
  name: Arweave Account API
  slug: arweave-account-api
- baseURL: https://arweave.net/graphql
  baseurl_source: declared
  description: Pricing calculation endpoints
  name: Arweave Pricing API
  slug: arweave-pricing-api
- baseURL: https://arweave.net/graphql
  baseurl_source: declared
  description: Service information and health endpoints
  name: Arweave Service Info API
  slug: arweave-service-info-api
- baseURL: https://arweave.net/graphql
  baseurl_source: declared
  description: Transaction status and metadata retrieval
  name: Arweave Transaction Data API
  slug: arweave-transaction-data-api
- baseURL: https://arweave.net/graphql
  baseurl_source: declared
  description: Data item upload endpoints (single and multi-part)
  name: Arweave Upload API
  slug: arweave-upload-api
artifact_total: 31
collections:
- collection_type: postman
  name: Arweave HTTP Node Blocks API
  slug: postman-arweave-blocks-api
- collection_type: postman
  name: Arweave HTTP Node Chunks API
  slug: postman-arweave-chunks-api
- collection_type: postman
  name: Arweave HTTP Node Network API
  slug: postman-arweave-network-api
- collection_type: postman
  name: Arweave HTTP Node Transactions API
  slug: postman-arweave-transactions-api
- collection_type: postman
  name: Arweave HTTP Node Wallets API
  slug: postman-arweave-wallets-api
- collection_type: open
  name: Arweave HTTP Node Blocks API
  slug: open-arweave-blocks-api
- collection_type: open
  name: Arweave HTTP Node Chunks API
  slug: open-arweave-chunks-api
- collection_type: open
  name: Arweave HTTP Node Network API
  slug: open-arweave-network-api
- collection_type: open
  name: Arweave HTTP Node Transactions API
  slug: open-arweave-transactions-api
- collection_type: open
  name: Arweave HTTP Node Wallets API
  slug: open-arweave-wallets-api
common:
- group: other
  href: https://artifacts.apis.io/arweave/capabilities/arweave-capability-edges.yml
  title: Arweave Business Capability Map
  type: CapabilityMap
  url: capabilities/arweave-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.arweave.org/blog/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/arweave/overview
- group: auth
  href: https://artifacts.apis.io/arweave/security/arweave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arweave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arweave.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arweave.org/developers
- group: learn
  title: ''
  type: Cookbook
  url: https://cookbook.arweave.net/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ar.io/build/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArweaveTeam
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/arweave/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/arweave/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/arweave/refs/heads/main/finops/finops.yml
- group: commercial
  title: ''
  type: PricingPage
  url: https://docs.ar.io/build/upload/turbo-credits
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ar.io/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/arweave
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ArweaveTeam
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arweave.org/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arweave.org/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://arweave.medium.com/
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/arweave/refs/heads/main/vocabulary/arweave-vocabulary.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/arweave/refs/heads/main/json-ld/arweave-context.jsonld
description: Arweave is a permanent decentralized data storage network that enables developers to store data forever with a single upfront payment. It provides REST and GraphQL APIs for uploading data, querying blocks and transactions by tags and metadata, retrieving wallet balances, and accessing the permaweb data ecosystem. The network uses the AR token for storage fees and supports bundled uploads via the Turbo service with fiat and multi-chain crypto payment options.
examples:
- key_count: 4
  name: Get Network Info
  slug: get-network-info
- key_count: 5
  name: Get Transaction Price
  slug: get-transaction-price
- key_count: 5
  name: Get Wallet Balance
  slug: get-wallet-balance
- key_count: 4
  name: Submit Transaction
  slug: submit-transaction
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: 'The Arweave GraphQL API exposes a read-only query interface for searching and retrieving Arweave transaction and block metadata. It allows developers to find transactions by owner address, recipient, '
  name: Arweave GraphQL API
  slug: arweave-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arweave.png
json_schemas:
- name: Arweave Data Chunk
  property_count: 5
  slug: chunk
- name: Arweave Network Info
  property_count: 9
  slug: network-info
- name: Arweave Transaction
  property_count: 12
  slug: transaction
jsonld:
- class_count: 6
  name: Arweave Context
  property_count: 34
  slug: arweave-context
layout: provider
modified: '2026-10-06'
name: Arweave
nav: Providers
network: true
overview: 'Arweave publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Pricing API, Service Info API, and 4 more. Tagged areas include Decentralized Storage, Blockchain, Permaweb, Web3, and Data Storage.


  The Arweave catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arweave''s developer surface includes engineering blog, documentation, getting-started guide, and 18 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 27
rate_limits:
- limit_count: 3
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Arweave — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: arweave-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.3
    catalog_earned_first_party: 0.0
    catalog_gap: 48.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 67.2
    developer_ergonomics: 32.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 32.2
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arweave/arweave-2026-06-20T172449.png
security:
- kind: domain-security
  name: Arweave Domain Security
  slug: arweave-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: arweave
tags:
- Decentralized Storage
- Blockchain
- Permaweb
- Web3
- Data Storage
- GraphQL
website: https://www.arweave.org/
---
