---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: PinkWallet Agentic Access
  operation_count: 16
  slug: pinkwallet-com-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.pinkwallet.com/v1
  baseurl_source: declared
  description: The Balances API from PinkWallet — 1 operation(s) for balances.
  name: PinkWallet Balances API
  slug: pinkwallet-com-balances-api
- baseURL: https://api.pinkwallet.com/v1
  baseurl_source: declared
  description: The Bank Accounts API from PinkWallet — 2 operation(s) for bank accounts.
  name: PinkWallet Bank Accounts API
  slug: pinkwallet-com-bank-accounts-api
- baseURL: https://api.pinkwallet.com/v1
  baseurl_source: declared
  description: The Buy Crypto API from PinkWallet — 4 operation(s) for buy crypto.
  name: PinkWallet Buy Crypto API
  slug: pinkwallet-com-buy-crypto-api
- baseURL: https://api.pinkwallet.com/v1
  baseurl_source: declared
  description: The Convert API from PinkWallet — 3 operation(s) for convert.
  name: PinkWallet Convert API
  slug: pinkwallet-com-convert-api
- baseURL: https://api.pinkwallet.com/v1
  baseurl_source: declared
  description: The Payment Links API from PinkWallet — 3 operation(s) for payment links.
  name: PinkWallet Payment Links API
  slug: pinkwallet-com-payment-links-api
- baseURL: https://api.pinkwallet.com/v1
  baseurl_source: declared
  description: The Transactions API from PinkWallet — 2 operation(s) for transactions.
  name: PinkWallet Transactions API
  slug: pinkwallet-com-transactions-api
artifact_total: 23
asyncapis:
- description: ''
  name: Pinkwallet Com Webhooks
  slug: pinkwallet-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pinkwallet-com/capabilities/pinkwallet-com-capability-edges.yml
  title: PinkWallet Business Capability Map
  type: CapabilityMap
  url: capabilities/pinkwallet-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pinkwallet-com/agentic-access/pinkwallet-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinkwallet-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pinkwallet-com/plans/pinkwallet-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinkwallet-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pinkwallet-com/rules/pinkwallet-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pinkwallet-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pinkwallet-com/json-ld/pinkwallet-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pinkwallet-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pinkwallet-com/vocabulary/pinkwallet-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pinkwallet-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pinkwallet-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pinkwallet-com/asyncapi/pinkwallet-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pinkwallet-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pinkwallet-com/data-model/pinkwallet-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pinkwallet-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pinkwallet-com/conventions/pinkwallet-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pinkwallet-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pinkwallet-com/conventions/pinkwallet-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pinkwallet-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pinkwallet-com/errors/pinkwallet-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pinkwallet-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pinkwallet-com/conformance/pinkwallet-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinkwallet-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pinkwallet-com/llms/pinkwallet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinkwallet-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pinkwallet-com/mcp/pinkwallet-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pinkwallet-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pinkwallet-com/well-known/pinkwallet-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pinkwallet-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pinkwallet-com/hosts/pinkwallet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinkwallet-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pinkwallet-com/vendors/pinkwallet-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinkwallet-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://pinkwallet.com/help
- group: start
  title: ''
  type: Login
  url: https://pinkwallet.com/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pink-Agentic-Payments
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pinkwallet.com/agentic/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://pinkwallet.com/agentic/learn/best-payment-setup-for-ai-procurement
- group: auth
  href: https://artifacts.apis.io/pinkwallet-com/authentication/pinkwallet-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinkwallet-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pinkwallet-com/security/pinkwallet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinkwallet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinkwallet.com/
created: '2026-11-21'
description: PinkWallet provides banking accounts, a prepaid virtual Pink Card, and AI‑agentic payment services. Users can open USD, EUR, and GBP accounts in their own name, convert over 50 currencies at live rates, and invest in thousands of stocks, ETFs and crypto. The Pink Card enables AI tools like ChatGPT, Claude, and Cursor to be paid with stablecoins, bypassing foreign bank cards. The platform is regulated in the US, Canada, and the EU, offering SWIFT, SEPA, and ACH capabilities, with a public sandbox for developers to integrate agentic payments.
image: https://pro-res.pinkwallet.com/logo/logo.png
json_schemas:
- name: Account
  property_count: 9
  slug: pinkwallet-com-account
- name: BuyOrder
  property_count: 9
  slug: pinkwallet-com-buy-order
- name: Conversion
  property_count: 9
  slug: pinkwallet-com-conversion
- name: ConvertQuote
  property_count: 8
  slug: pinkwallet-com-convert-quote
- name: PaymentLink
  property_count: 12
  slug: pinkwallet-com-payment-link
- name: Transaction
  property_count: 8
  slug: pinkwallet-com-transaction
jsonld:
- class_count: 16
  name: Pinkwallet Com Context
  property_count: 36
  slug: pinkwallet-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentic-sandbox.pinkwallet.com requiring OAuth.
  name: PinkWallet MCP Server
  slug: pinkwallet-com-mcp-yml
modified: '2026-11-21'
name: PinkWallet
nav: Providers
network: true
overview: 'PinkWallet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Balances API, Bank Accounts API, Buy Crypto API, and 3 more. Tagged areas include Fintech, Banking, Payments, Artificial Intelligence, and Cryptocurrency.


  The PinkWallet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PinkWallet''s developer surface includes support, getting-started guide, authentication, and 23 more developer resources.'
plans:
- name: PinkWallet Plans Pricing
  plan_count: 1
  slug: pinkwallet-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: PinkWallet API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 1
  slug: pinkwallet-com-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 20.4
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.74
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PinkWallet Authentication
  slug: pinkwallet-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PinkWallet Domain Security
  slug: pinkwallet-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: pinkwallet-com-buy-crypto
  slug: pinkwallet-com-buy-crypto
  url: https://artifacts.apis.io/pinkwallet-com/skills/pinkwallet-com-buy-crypto.md
- name: pinkwallet-com-convert-flow
  slug: pinkwallet-com-convert-flow
  url: https://artifacts.apis.io/pinkwallet-com/skills/pinkwallet-com-convert-flow.md
- name: pinkwallet-com-create-payment-link
  slug: pinkwallet-com-create-payment-link
  url: https://artifacts.apis.io/pinkwallet-com/skills/pinkwallet-com-create-payment-link.md
slug: pinkwallet-com
tags:
- Fintech
- Banking
- Payments
- Artificial Intelligence
- Cryptocurrency
website: https://pinkwallet.com/
---
