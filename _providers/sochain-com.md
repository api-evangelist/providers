---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 2
  name: sochain-com Agentic Access
  operation_count: 100
  slug: sochain-com-agentic-access
  summary_line: 100 operations · 26 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Balances, transactions, blocks, mempool, prices and charts for Bitcoin, Litecoin, Dogecoin, Zcash and testnets.
  name: SoChain API
  slug: sochain-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Account API from sochain-com, for account.
  name: sochain-com Account API
  phrasing_intents:
  - id: contact_support
    intent: Contact SoChain support
    question: How do I report a problem with my key's account?
  - id: get_account_info
    intent: Check my plan and usage
    question: What plan is my account on and how much have I used?
  phrasing_ops: 2
  slug: sochain-com-account-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Addresses API from sochain-com, for addresses.
  name: sochain-com Addresses API
  phrasing_intents:
  - id: get_balance
    intent: Get an address's confirmed balance
    question: How much of a cryptocurrency does an address hold right now?
  - id: get_address_summary
    intent: Summarize an address's sent, received and balance
    question: How many transactions has an address sent and received, and what is its current balance?
  - id: get_transactions
    intent: List an address's transactions page by page
    question: What transactions has an address received and sent, ten per page?
  - id: get_transactions_page_1
    intent: List an address's transactions with filters
    question: Can I filter an address's transaction history by time or direction?
  - id: get_transaction_counts
    intent: Count an address's sent and received transactions
    question: How many transactions has an address sent and received?
  - id: get_unspent_outputs
    intent: List an address's unspent outputs page by page
    question: Which outputs of an address are still unspent, ten per page?
  - id: get_unspent_outputs_page_1
    intent: List an address's unspent outputs (page 1)
    question: What are the first ten unspent outputs of an address?
  - id: is_valid_address
    intent: Check whether an address is valid on a network
    question: Is a given Bitcoin address valid on testnet?
  phrasing_ops: 12
  slug: sochain-com-addresses-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Blocks API from sochain-com, for blocks.
  name: sochain-com Blocks API
  phrasing_intents:
  - id: get_block
    intent: Get a block by height or hash
    question: Can I fetch a Bitcoin block's subsidy and fees by its height?
  - id: get_latest_blocks
    intent: List the last ten blocks
    question: Who mined the ten most recent blocks on Bitcoin?
  - id: get_best_block_hash
    intent: Get the newest block hash
    question: How do I detect a new block on Bitcoin without fetching it?
  phrasing_ops: 3
  slug: sochain-com-blocks-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Buckets API from sochain-com, for buckets.
  name: sochain-com Buckets API
  phrasing_intents:
  - id: list_buckets
    intent: List my address buckets
    question: Which address buckets do I have set up?
  - id: create_bucket
    intent: Create an address bucket
    question: How do I create a bucket to watch addresses on a network?
  - id: get_bucket
    intent: Get one address bucket
    question: What network, size and version does a specific bucket have?
  - id: delete_bucket
    intent: Delete an address bucket
    question: How do I delete a bucket I no longer watch?
  - id: fill_bucket_from_xpub
    intent: Add addresses from an extended public key
    question: How do I import all addresses from a wallet's extended public key into a bucket?
  - id: add_bucket_addresses
    intent: Add addresses to a bucket
    question: How do I add new addresses to a bucket I'm watching?
  - id: remove_bucket_addresses
    intent: Remove addresses from a bucket
    question: How do I stop watching certain addresses in a bucket?
  - id: list_bucket_addresses_page_1
    intent: List addresses in a bucket (page 1)
    question: Which addresses are in my bucket, and what are their balances?
  phrasing_ops: 15
  slug: sochain-com-buckets-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Charts API from sochain-com, for charts.
  name: sochain-com Charts API
  phrasing_intents:
  - id: get_chart
    intent: Get a price, fee or activity chart
    question: Can I chart Bitcoin's price per block or per day?
  phrasing_ops: 1
  slug: sochain-com-charts-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Network & price API from sochain-com, for network & price.
  name: sochain-com Network & price API
  phrasing_intents:
  - id: get_network_info
    intent: Get network state and mempool
    question: What is the latest block and hashrate for Bitcoin?
  - id: get_price
    intent: Get the latest price of a network
    question: What is the current price of Bitcoin in dollars?
  - id: get_price_at
    intent: Get a network's price at a past time
    question: What was the price of Ethereum at a specific past time?
  - id: get_rich_list
    intent: List the largest holders of a network
    question: Who are the top 1,000 holders of Bitcoin by confirmed balance?
  phrasing_ops: 4
  slug: sochain-com-network-price-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The SoChain API API from sochain-com, for sochain api.
  name: sochain-com SoChain API
  phrasing_intents:
  - id: api_root
    intent: Open the SoChain API docs
    question: Where are the SoChain API docs?
  phrasing_ops: 1
  slug: sochain-com-sochain-api-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Transactions API from sochain-com, for transactions.
  name: sochain-com Transactions API
  phrasing_intents:
  - id: get_transaction
    intent: Get a transaction's details
    question: How many confirmations does a transaction have and what is its fee?
  - id: get_transaction_status
    intent: Check a transaction's status
    question: Is a transaction still pending or has it been dropped?
  phrasing_ops: 2
  slug: sochain-com-transactions-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Webhooks API from sochain-com, for webhooks.
  name: sochain-com Webhooks API
  phrasing_intents:
  - id: list_webhooks
    intent: List my webhooks
    question: Which webhooks have I set up?
  - id: create_webhook
    intent: Create a webhook
    question: How do I get notified when a transaction confirms on a network?
  - id: get_webhook
    intent: Get a webhook
    question: What URL and addresses does a given webhook use?
  - id: update_webhook
    intent: Update a webhook
    question: How do I pause a webhook without deleting it?
  - id: delete_webhook
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  - id: add_webhook_addresses
    intent: Watch more addresses with a webhook
    question: How do I add more addresses to a webhook I already have?
  - id: remove_webhook_addresses
    intent: Stop watching addresses with a webhook
    question: How do I stop a webhook from watching certain addresses?
  - id: add_webhook_transactions
    intent: Track more transactions with a webhook
    question: How do I start tracking additional transaction IDs with a webhook?
  phrasing_ops: 10
  slug: sochain-com-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Sochain Com Webhooks
  slug: sochain-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sochain-com/capabilities/sochain-com-capability-edges.yml
  title: sochain-com Business Capability Map
  type: CapabilityMap
  url: capabilities/sochain-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/sochain-com/rate-limits/sochain-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sochain-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sochain-com/plans/sochain-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sochain-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sochain-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sochain-com/asyncapi/sochain-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sochain-com-webhooks.yml
- group: build
  href: https://artifacts.apis.io/sochain-com/cli/sochain-com-cli.yml
  title: ''
  type: CLI
  url: cli/sochain-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/sochain-com/changelog/sochain-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sochain-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sochain-com/security/sochain-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sochain-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sochain-com/authentication/sochain-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sochain-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/sochain-com/lifecycle/sochain-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sochain-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sochain-com/lifecycle/sochain-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sochain-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sochain-com/conformance/sochain-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sochain-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sochain-com/llms/sochain-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sochain-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sochain-com/mcp/sochain-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sochain-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sochain-com/well-known/sochain-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sochain-com-security.txt
- group: auth
  href: https://artifacts.apis.io/sochain-com/well-known/sochain-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sochain-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/sochain-com/well-known/sochain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sochain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sochain-com/hosts/sochain-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sochain-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sochain-com/vendors/sochain-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sochain-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sochain.com/terms
- group: operate
  title: ''
  type: Support
  url: https://sochain.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sochain.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sochain.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sochain.com/pricing
- group: start
  title: ''
  type: Login
  url: https://sochain.com/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://sochain.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://sochain.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://dev.sochain.com/
- group: docs
  title: ''
  type: APIReference
  url: https://sochain.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/sochain-com/security/sochain-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sochain-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sochain-com/security/sochain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sochain-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sochain.com/
- group: commercial
  href: https://artifacts.apis.io/sochain-com/terms/sochain-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sochain-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sochain-com/privacy/sochain-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sochain-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sochain-com/eligibility/sochain-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sochain-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sochain-com/data-license/sochain-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sochain-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://sochain.com/.well-known/agent-skills/index.json
created: '2026-10-31'
description: SoChain provides a blockchain explorer and API for Bitcoin, Litecoin, Dogecoin, and Zcash. Users can look up addresses, transactions, and blocks in real time, and developers can integrate blockchain data into applications via the SoChain API. The service offers comprehensive data access across multiple cryptocurrencies, supporting both web interfaces and programmatic access for building financial tools, analytics, and AI agents.
finops:
- has_sources: true
  method: derived
  name: sochain-com Finops
  primary_unit: subscription
  service_category: ''
  slug: sochain-com-finops
  template: false
image: https://sochain.com/og/home.png
json_schemas:
- name: AccountInfo
  property_count: 5
  slug: sochain-com-account-info
- name: Block
  property_count: 33
  slug: sochain-com-block
- name: BucketSummary
  property_count: 16
  slug: sochain-com-bucket-summary
- name: NetworkInfo
  property_count: 4
  slug: sochain-com-network-info
- name: Transaction
  property_count: 23
  slug: sochain-com-transaction
- name: TransactionStatus
  property_count: 10
  slug: sochain-com-transaction-status
jsonld:
- class_count: 64
  name: Sochain Com Context
  property_count: 203
  slug: sochain-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at sochain.com.
  name: sochain-com MCP Server
  slug: sochain-com-mcp-yml
modified: '2026-10-31'
name: sochain-com
nav: Providers
network: true
overview: 'sochain-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Addresses API, Blocks API, and 7 more. Tagged areas include Blockchain, Explorer, Bitcoin, Litecoin, and Dogecoin.


  The sochain-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  sochain-com''s developer surface includes CLI, changelog, authentication, support, pricing, getting-started guide, documentation, and 30 more developer resources.'
plans:
- name: sochain-com Plans Pricing
  plan_count: 5
  slug: sochain-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: sochain-com Rate Limits
  slug: sochain-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: sochain-com API Rules
  rule_count: 16
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 4
  slug: sochain-com-rules
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.3
  coverage:
    artifact_dirs: 43
    catalog_earned: 75.5
    catalog_earned_first_party: 20.0
    catalog_gap: 39.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 65.6
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sochain-com/sochain-com-2026-11-03T143439.png
security:
- kind: authentication
  name: sochain-com Authentication
  slug: sochain-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: sochain-com Domain Security
  slug: sochain-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: sochain-com Vulnerability Disclosure
  slug: sochain-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: address-transactions
  slug: sochain-com-address-transactions
  url: https://artifacts.apis.io/sochain-com/skills/sochain-com-address-transactions.md
- name: balance-lookup
  slug: sochain-com-balance-lookup
  url: https://artifacts.apis.io/sochain-com/skills/sochain-com-balance-lookup.md
- name: transaction-details
  slug: sochain-com-transaction-details
  url: https://artifacts.apis.io/sochain-com/skills/sochain-com-transaction-details.md
slug: sochain-com
tags:
- Blockchain
- Explorer
- Bitcoin
- Litecoin
- Dogecoin
- Zcash
website: https://sochain.com/
---
