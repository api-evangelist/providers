---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://test.ipdb.io:9984
  baseurl_source: declared
  description: Full-text search over asset payloads.
  name: Bigchaindb Assets API
  slug: bigchaindb-assets-api
- baseURL: https://test.ipdb.io:9984
  baseurl_source: declared
  description: Read blocks by height or by contained transaction.
  name: Bigchaindb Blocks API
  slug: bigchaindb-blocks-api
- baseURL: https://test.ipdb.io:9984
  baseurl_source: declared
  description: Full-text search over transaction metadata.
  name: Bigchaindb Metadata API
  slug: bigchaindb-metadata-api
- baseURL: https://test.ipdb.io:9984
  baseurl_source: declared
  description: List transaction outputs by public key.
  name: Bigchaindb Outputs API
  slug: bigchaindb-outputs-api
- baseURL: https://test.ipdb.io:9984
  baseurl_source: declared
  description: Node discovery endpoints.
  name: Bigchaindb Root API
  slug: bigchaindb-root-api
- baseURL: https://test.ipdb.io:9984
  baseurl_source: declared
  description: Create and read transactions (CREATE and TRANSFER operations).
  name: Bigchaindb Transactions API
  slug: bigchaindb-transactions-api
- baseURL: https://test.ipdb.io:9984
  baseurl_source: declared
  description: Read the node's validator set.
  name: Bigchaindb Validators API
  slug: bigchaindb-validators-api
artifact_total: 17
collections:
- collection_type: open
  name: BigchainDB HTTP Assets API
  slug: open-bigchaindb-assets-api
- collection_type: open
  name: BigchainDB HTTP Assets Blocks API
  slug: open-bigchaindb-blocks-api
- collection_type: open
  name: BigchainDB HTTP Assets Metadata API
  slug: open-bigchaindb-metadata-api
- collection_type: open
  name: BigchainDB HTTP Assets Outputs API
  slug: open-bigchaindb-outputs-api
- collection_type: open
  name: BigchainDB HTTP Assets Root API
  slug: open-bigchaindb-root-api
- collection_type: open
  name: BigchainDB HTTP Assets Transactions API
  slug: open-bigchaindb-transactions-api
- collection_type: open
  name: BigchainDB HTTP Assets Validators API
  slug: open-bigchaindb-validators-api
common:
- group: auth
  href: https://artifacts.apis.io/bigchaindb/security/bigchaindb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigchaindb-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bigchaindb/mcp/bigchaindb-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bigchaindb-mcp.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bigchaindb/bigchaindb/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/bigchaindb/bigchaindb/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/bigchaindb/bigchaindb/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/bigchaindb/bigchaindb/blob/master/.github/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/bigchaindb/bigchaindb/blob/master/LICENSE
- group: build
  href: https://artifacts.apis.io/bigchaindb/packages/bigchaindb-packages.yml
  title: ''
  type: Packages
  url: packages/bigchaindb-packages.yml
- group: build
  href: https://artifacts.apis.io/bigchaindb/packages/bigchaindb-packages.yml
  title: ''
  type: SDKs
  url: packages/bigchaindb-packages.yml
- group: agent
  href: https://artifacts.apis.io/bigchaindb/llms/bigchaindb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bigchaindb-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bigchaindb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bigchaindb.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bigchaindb.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.bigchaindb.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bigchaindb
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bigchaindb.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bigchaindb.com/privacy/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/bigchaindb/bigchaindb
- group: company
  title: ''
  type: Website
  url: https://www.bigchaindb.com/
- group: commercial
  href: https://artifacts.apis.io/bigchaindb/terms/bigchaindb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bigchaindb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bigchaindb/privacy/bigchaindb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bigchaindb-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/bigchaindb/data-license/bigchaindb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bigchaindb-data-license.yml
created: '2026-07-17'
description: 'BigchainDB is an open-source blockchain database that combines the developer experience and query power of a database with blockchain properties: decentralized (Byzantine fault-tolerant) control, immutable append-only data storage, and built-in support for registering and transferring assets. Developed by BigchainDB GmbH (Berlin) with the IPDB Foundation overseeing the software and public networks, it exposes a simple versioned HTTP API on each node (default port 9984) for creating and reading transactions, assets, outputs, metadata, blocks and validators. Applications sign transactions with Ed25519 crypto-conditions, so authorization is enforced at the payload level rather than via transport authentication. Official Python, JavaScript and Java drivers are published, and the maintained continuation of the codebase is the Planetmint project.'
image: https://github.com/bigchaindb.png
layout: provider
modified: '2026-07-18'
name: Bigchaindb
nav: Providers
network: true
overview: 'Bigchaindb publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Assets API, Blocks API, Metadata API, and 4 more. Tagged areas include Company, Cryptocurrency, Blockchain, Database, and Decentralization.


  The Bigchaindb catalog on APIs.io includes 1 Spectral governance ruleset.


  Bigchaindb''s developer surface includes documentation, getting-started guide, engineering blog, and 19 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Bigchaindb API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: bigchaindb-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: base
      contribution: 3.29
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.3
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 12.9
    developer_ergonomics: 57.0
    discoverability: 73.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 35.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bigchaindb/bigchaindb-2026-07-25T202922.png
security:
- kind: authentication
  name: Bigchaindb Authentication
  slug: bigchaindb-authentication
  summary_line: none/payload-signature · 0 schemes
- kind: domain-security
  name: Bigchaindb Domain Security
  slug: bigchaindb-domain-security
  summary_line: DNSSEC
slug: bigchaindb
tags:
- Company
- Cryptocurrency
- Blockchain
- Database
- Decentralization
- Distributed Ledger
- Assets
- Immutability
website: https://www.bigchaindb.com/
---
