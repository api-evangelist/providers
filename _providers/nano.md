---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: Nano Agentic Access
  operation_count: 97
  slug: nano-agentic-access
  summary_line: 97 operations · 42 acting
api_count: 1
apis:
- baseURL: http://localhost:7076
  baseurl_source: declared
  description: Account balance, history, representative, and frontier queries
  name: Nano Accounts API
  slug: nano-accounts-api
- baseURL: http://localhost:7076
  baseurl_source: declared
  description: Block creation, processing, signing, and querying operations
  name: Nano Blocks API
  slug: nano-blocks-api
- baseURL: http://localhost:7076
  baseurl_source: declared
  description: Cryptographic key generation and derivation
  name: Nano Keys API
  slug: nano-keys-api
- baseURL: http://localhost:7076
  baseurl_source: declared
  description: Ledger-level queries for supply, frontiers, and account data
  name: Nano Ledger API
  slug: nano-ledger-api
- baseURL: http://localhost:7076
  baseurl_source: declared
  description: Node diagnostics, bootstrapping, peers, and confirmation management
  name: Nano Node API
  slug: nano-node-api
- baseURL: http://localhost:7076
  baseurl_source: declared
  description: Conversion between Nano and raw unit denominations
  name: Nano Unit Conversion API
  slug: nano-unit-conversion-api
- baseURL: http://localhost:7076
  baseurl_source: declared
  description: Local wallet management for development and testing
  name: Nano Wallets API
  slug: nano-wallets-api
- baseURL: http://localhost:7076
  baseurl_source: declared
  description: Proof-of-work generation, validation, and caching
  name: Nano Work API
  slug: nano-work-api
artifact_total: 29
collections:
- collection_type: open
  name: Nano RPC Accounts API
  slug: open-nano-accounts-api
- collection_type: open
  name: Nano RPC Accounts Blocks API
  slug: open-nano-blocks-api
- collection_type: open
  name: Nano RPC Accounts Keys API
  slug: open-nano-keys-api
- collection_type: open
  name: Nano RPC Accounts Ledger API
  slug: open-nano-ledger-api
- collection_type: open
  name: Nano RPC Accounts Node API
  slug: open-nano-node-api
- collection_type: open
  name: Nano RPC Accounts Unit Conversion API
  slug: open-nano-unit-conversion-api
- collection_type: open
  name: Nano RPC Accounts Wallets API
  slug: open-nano-wallets-api
- collection_type: open
  name: Nano RPC Accounts Work API
  slug: open-nano-work-api
common:
- group: commercial
  href: https://artifacts.apis.io/nano/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/nano/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nano/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Blog
  url: https://nano.org/en/news
- group: company
  title: ''
  type: BlogRSS
  url: https://nano.org/en/news/rss
- group: agent
  href: https://artifacts.apis.io/nano/agentic-access/nano-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nano-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nano/security/nano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nano-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nano.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nano.org
- group: docs
  title: ''
  type: IntegrationGuides
  url: https://docs.nano.org/integration-guides/
- group: other
  title: ''
  type: WhitePaper
  url: https://docs.nano.org/living-whitepaper/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.nano.org/releases/current-release-notes/
- group: build
  title: ''
  type: DeveloperTools
  url: https://hub.nano.org/developer-tools
- group: build
  title: ''
  type: GitHub
  url: https://github.com/nanocurrency
- group: operate
  title: ''
  type: Contact
  url: mailto:integrations@nano.org
- group: company
  title: ''
  type: Blog
  url: https://nano.org/en/blog/rss/
created: '2026-06-14'
description: Nano is a feeless, instant digital currency using a block-lattice architecture. It provides a JSON-RPC HTTP API for querying accounts, retrieving block information, managing wallets, processing transactions, and interacting with the Nano network. Each account maintains its own blockchain, enabling fast and lightweight consensus without mining.
examples:
- key_count: 2
  name: Account Balance
  slug: account-balance
- key_count: 2
  name: Block Info
  slug: block-info
- key_count: 2
  name: Send Transaction
  slug: send-transaction
- key_count: 2
  name: Unit Conversion
  slug: unit-conversion
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://nano.org/favicon.ico
json_schemas:
- name: Nano State Block
  property_count: 10
  slug: nano-block
- name: Nano RPC Request
  property_count: 18
  slug: nano-rpc-request
jsonld:
- class_count: 0
  name: Nano Context
  property_count: 25
  slug: nano-context
layout: provider
modified: '2026-10-06'
name: Nano
nav: Providers
network: true
overview: 'Nano publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Blocks API, Keys API, and 5 more. Tagged areas include Cryptocurrency, Payments, Blockchain, Feeless, and Instant Payments.


  The Nano catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nano''s developer surface includes engineering blog, documentation, release notes, GitHub presence, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 28
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Nano — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: nano-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 19.5
      score: 7.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.07
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 48.3
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 22.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nano/nano-2026-06-20T185939.png
security:
- kind: domain-security
  name: Nano Domain Security
  slug: nano-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nano
tags:
- Cryptocurrency
- Payments
- Blockchain
- Feeless
- Instant Payments
- Digital Currency
website: https://nano.org
---
