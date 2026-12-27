---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Trengy Agentic Access
  operation_count: 12
  slug: trengy-io-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://trengy.io/api/v1
  baseurl_source: declared
  description: Read the prepaid TRX balance, the current price per unit of Energy and the permanent top-up address of a Trengy account. Every method needs an API key.
  name: Trengy Account API
  slug: trengy-io-account-api
- baseURL: https://trengy.io/api/v1
  baseurl_source: declared
  description: Read the live Energy price without a key, quote a purchase, buy TRON Energy from the balance for one address or a batch, and track orders by order number or by TRX transfer hash.
  name: Trengy Energy API
  slug: trengy-io-energy-api
artifact_total: 25
common:
- group: operate
  href: https://artifacts.apis.io/trengy-io/rate-limits/trengy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trengy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trengy-io/plans/trengy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trengy-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trengy-io/changelog/trengy-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trengy-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/trengy-io/lifecycle/trengy-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trengy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trengy-io/errors/trengy-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/trengy-io-error-codes.yml
- group: other
  href: https://artifacts.apis.io/trengy-io/overlays/trengy-io-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trengy-io-account-overlay.yaml
- group: build
  href: https://artifacts.apis.io/trengy-io/mcp/trengy-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trengy-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trengy-io/mcp/trengy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trengy-io-mcp.yml
- group: build
  href: https://artifacts.apis.io/trengy-io/packages/trengy-io-packages.yml
  title: ''
  type: SDKs
  url: packages/trengy-io-packages.yml
- group: build
  href: https://artifacts.apis.io/trengy-io/packages/trengy-io-packages.yml
  title: ''
  type: Packages
  url: packages/trengy-io-packages.yml
- group: agent
  href: https://artifacts.apis.io/trengy-io/agentic-access/trengy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trengy-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trengy-io/rules/trengy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/trengy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/trengy-io/json-ld/trengy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trengy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/trengy-io/vocabulary/trengy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trengy-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trengy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trengy-io/data-model/trengy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trengy-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/trengy-io/conventions/trengy-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trengy-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/trengy-io/conventions/trengy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trengy-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/trengy-io/errors/trengy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trengy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trengy-io/conformance/trengy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trengy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trengy-io/llms/trengy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trengy-io-llms.txt
- group: other
  href: https://artifacts.apis.io/trengy-io/hosts/trengy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trengy-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/trengy-io/vendors/trengy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trengy-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trengy.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trengy.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://trengy.io/blog
- group: auth
  href: https://artifacts.apis.io/trengy-io/authentication/trengy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trengy-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trengy-io/security/trengy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trengy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trengy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://trengy.io/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://trengy.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://trengy.io/developers#quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://trengy.io/prices
- group: operate
  title: ''
  type: Support
  url: https://t.me/trengy_support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trengy-io
- group: start
  title: ''
  type: SignUp
  url: https://trengy.io/account
- group: other
  title: ''
  type: RefundPolicy
  url: https://trengy.io/refunds
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trengy.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://trengy.io/privacy
created: '2026-12-23'
description: Trengy rents TRON Energy for USDT (TRC-20) transfers, so the sender pays for rented Energy instead of burning TRX. The API gives the live price without a key, places single and batch orders from a prepaid TRX balance, quotes a purchase without buying, and tracks orders by number or by transfer hash. Trengy publishes an OpenAPI description, official Python, JavaScript and PHP client libraries, and an MCP server that runs locally over stdio with purchases off by default.
image: https://trengy.io/assets/preview-red.webp
json_schemas:
- name: AccountBalanceExtended
  property_count: 1
  slug: trengy-io-account-balance-extended
- name: AccountBalance
  property_count: 1
  slug: trengy-io-account-balance
- name: AccountInfoExtended
  property_count: 3
  slug: trengy-io-account-info-extended
- name: AccountInfo
  property_count: 3
  slug: trengy-io-account-info
- name: BatchRequest
  property_count: 4
  slug: trengy-io-batch-request
- name: DepositOrderExtended
  property_count: 9
  slug: trengy-io-deposit-order-extended
- name: DepositOrder
  property_count: 9
  slug: trengy-io-deposit-order
- name: EnergyInfoExtended
  property_count: 6
  slug: trengy-io-energy-info-extended
- name: EnergyInfo
  property_count: 6
  slug: trengy-io-energy-info
- name: PaymentStatus
  property_count: 10
  slug: trengy-io-payment-status
- name: RechargeAddressExtended
  property_count: 3
  slug: trengy-io-recharge-address-extended
- name: RechargeAddress
  property_count: 3
  slug: trengy-io-recharge-address
jsonld:
- class_count: 30
  name: Trengy Io Context
  property_count: 68
  slug: trengy-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 9 tools listed.
  name: Trengy MCP Server
  slug: io-trengy-mcp
modified: '2026-12-25'
name: Trengy
nav: Providers
network: true
overview: 'Trengy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Energy API. Tagged areas include Tron Energy, USDT transfers, Telegram Bot, Energy Rental, and TRON.


  The Trengy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trengy''s developer surface includes changelog, engineering blog, authentication, documentation, getting-started guide, pricing, support, and 32 more developer resources.'
plans:
- name: Trengy Plans Pricing
  plan_count: 3
  slug: trengy-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: Trengy Rate Limits
  slug: trengy-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Trengy API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 4
  slug: trengy-io-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 13.2
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.62
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 57.6
    discoverability: 71.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Trengy Authentication
  slug: trengy-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Trengy Domain Security
  slug: trengy-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: trengy-io-buy-energy
  slug: trengy-io-buy-energy
  url: https://artifacts.apis.io/trengy-io/skills/trengy-io-buy-energy.md
- name: trengy-io-buy-multiple-energy
  slug: trengy-io-buy-multiple-energy
  url: https://artifacts.apis.io/trengy-io/skills/trengy-io-buy-multiple-energy.md
- name: trengy-io-track-transfer-purchase
  slug: trengy-io-track-transfer-purchase
  url: https://artifacts.apis.io/trengy-io/skills/trengy-io-track-transfer-purchase.md
slug: trengy-io
tags:
- Tron Energy
- USDT transfers
- Telegram Bot
- Energy Rental
- TRON
- MCP
- Blockchain
website: https://trengy.io/
---
