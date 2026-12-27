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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 0
  name: Fin.com Agentic Access
  operation_count: 135
  slug: fin-agentic-access
  summary_line: 135 operations · 76 acting
api_count: 2
apis:
- baseURL: https://api.fin.com
  baseurl_source: declared
  description: Issue and refresh the bearer tokens the Orchestration API uses, from a client_id and client_secret.
  name: Fin.com Authentication API (Orchestration)
  slug: fin-authentication-api
- baseURL: https://api.fin.com
  baseurl_source: declared
  description: Retrieve wallet balance information
  name: Fin.com Balances API (Orchestration)
  slug: fin-balances-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: 'Where a customer''s money can be sent: a bank account or a USDC wallet.'
  name: Fin.com Beneficiaries API (v4)
  slug: fin-beneficiaries-api
- baseURL: https://api.fin.com
  baseurl_source: declared
  description: 'Reference data for building requests to the Orchestration API: countries, subdivisions, occupations, purposes and sources of funds.'
  name: Fin.com Catalogue API (Orchestration)
  slug: fin-catalogue-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: 'The people and businesses an organisation serves: adding them, their verification links, their statuses, Start again and Delete.'
  name: Fin.com Customers API (v4)
  slug: fin-customers-api
- baseURL: https://api.fin.com
  baseurl_source: declared
  description: Transaction history and management for beneficiaries
  name: Fin.com Transactions API (Orchestration)
  slug: fin-transactions-api
- baseURL: https://api.fin.com
  baseurl_source: declared
  description: Create and manage virtual accounts for USD to USDC conversions
  name: Fin.com Virtual Accounts API (Orchestration)
  slug: fin-virtual-accounts-api
- baseURL: https://api.fin.com
  baseurl_source: declared
  description: Webhook events the Orchestration API sends for customers, beneficiaries, virtual accounts, transactions, batches and crypto payments.
  name: Fin.com Webhooks API (Orchestration)
  slug: fin-webhooks-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: Customers' accounts, each in one currency.
  name: Fin.com Accounts API (v4)
  slug: fin-accounts-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: What was done in this environment, by whom and when.
  name: Fin.com Audit log API (v4)
  slug: fin-audit-log-api
- baseURL: https://api.fin.com
  baseurl_source: declared
  description: Accept crypto deposits from exchange and external wallets and settle them to a destination wallet
  name: Fin.com Crypto Orchestration API
  slug: fin-crypto-orchestration-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: Every event in the environment from the last 30 days, with each delivery of it.
  name: Fin.com Events API (v4)
  slug: fin-events-api
- baseURL: https://api.fin.com
  baseurl_source: declared
  description: Retrieve fees and foreign exchange rates
  name: Fin.com Fees & FX Rates API (Orchestration)
  slug: fin-fees-fx-rates-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: The organisation's own wallets elsewhere, and withdrawing its USDC to them.
  name: Fin.com Funding wallets and withdrawals API (v4)
  slug: fin-funding-wallets-and-withdrawals-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: The organisation a key belongs to, and what it can use in the key's environment.
  name: Fin.com Organisation API (v4)
  slug: fin-organisation-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: What Fin has asked a customer for, and whether they've answered.
  name: Fin.com Requests for information API (v4)
  slug: fin-requests-for-information-api
- baseURL: https://sandbox.fin.com
  baseurl_source: declared
  description: Pretend deposits, and choosing how a transfer ends. Sandbox only.
  name: Fin.com Sandbox money API (v4)
  slug: fin-sandbox-money-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: Money arriving, sent and moved, and how each transfer ended.
  name: Fin.com Transfers API (v4)
  slug: fin-transfers-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: The organisation's USDC wallet, its own balance and each customer's, and customers' deposit wallets.
  name: Fin.com USDC wallets and balances API (v4)
  slug: fin-usdc-wallets-and-balances-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: 'Sending a customer''s verification from your own app: their details, answers, documents, selfie and people, and submit with their consent.'
  name: Fin.com Verification API (v4)
  slug: fin-verification-api
- baseURL: https://live.fin.com
  baseurl_source: declared
  description: 'Where Fin sends an environment''s events: adding, changing, pausing and deleting endpoints, and sending to one by hand.'
  name: Fin.com Webhook endpoints API (v4)
  slug: fin-webhook-endpoints-api
artifact_total: 66
asyncapis:
- description: ''
  name: Fin Webhooks
  slug: fin-webhooks
collections:
- collection_type: open
  name: Fin.com Authentication API
  slug: open-fin-authentication-api
- collection_type: open
  name: Fin.com Authentication Balances API
  slug: open-fin-balances-api
- collection_type: open
  name: Fin.com Authentication Beneficiaries API
  slug: open-fin-beneficiaries-api
- collection_type: open
  name: Fin.com Authentication Catalogue API
  slug: open-fin-catalogue-api
- collection_type: open
  name: Fin.com Authentication Crypto Orchestration API
  slug: open-fin-crypto-orchestration-api
- collection_type: open
  name: Fin.com Authentication Customers API
  slug: open-fin-customers-api
- collection_type: open
  name: Fin.com Authentication Fees & FX Rates API
  slug: open-fin-fees-fx-rates-api
- collection_type: open
  name: Fin.com Authentication Transactions API
  slug: open-fin-transactions-api
- collection_type: open
  name: Fin.com Authentication Virtual Accounts API
  slug: open-fin-virtual-accounts-api
common:
- group: auth
  href: https://artifacts.apis.io/fin/scopes/fin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fin-scopes.yml
- group: agent
  href: https://artifacts.apis.io/fin/llms/fin-orchestration-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fin-orchestration-llms.txt
- group: operate
  href: https://artifacts.apis.io/fin/rate-limits/fin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fin/plans/fin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fin-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fin/rules/fin-rules.yml
  title: ''
  type: Spectral
  url: rules/fin-rules.yml
- group: design
  href: https://artifacts.apis.io/fin/json-ld/fin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fin-context.jsonld
- group: design
  href: https://artifacts.apis.io/fin/vocabulary/fin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fin/conventions/fin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fin-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.fin.com/get-started/security
- group: auth
  href: https://artifacts.apis.io/fin/security/fin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fin-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/fin/a2a/fin-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fin-a2a.yml
- group: build
  href: https://artifacts.apis.io/fin/mcp/fin-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fin-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fin/mcp/fin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fin-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fin/well-known/fin-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fin-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/fin/well-known/fin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fin-well-known.yml
- group: other
  href: https://artifacts.apis.io/fin/hosts/fin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fin-hosts.yml
- group: build
  href: https://artifacts.apis.io/fin/integrations/fin-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fin-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fin/vendors/fin-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fin-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.fin.com
- group: start
  title: Orchestration API docs
  type: DeveloperPortal
  url: https://developer.fin.com/
- group: docs
  title: API v4 docs
  type: Documentation
  url: https://docs.fin.com/
- group: docs
  title: Orchestration API docs
  type: Documentation
  url: https://developer.fin.com/
- group: docs
  title: API v4 reference
  type: APIReference
  url: https://docs.fin.com/reference
- group: docs
  title: Orchestration API reference
  type: APIReference
  url: https://developer.fin.com/api-reference
- group: start
  title: API v4 quickstart
  type: GettingStarted
  url: https://docs.fin.com/get-started/quickstart
- group: start
  title: Orchestration API setup guide
  type: GettingStarted
  url: https://developer.fin.com/guides/get-started/fin-com-setup-guide
- group: operate
  title: ''
  type: Support
  url: https://docs.fin.com/get-started/get-help
- group: company
  title: ''
  type: Blog
  url: https://www.fin.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.fin.com/account-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.fin.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.fin.com
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.fin.com/changelogs/2026-09-09
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://legal.fin.com/privacy-policy
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fin.com/rss.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fin-dot-com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/findotcom_
- group: other
  href: https://artifacts.apis.io/fin/overlays/fin-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fin-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/fin/authentication/fin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fin-authentication.yml
- group: design
  href: https://artifacts.apis.io/fin/conventions/fin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fin-conventions.yml
- group: design
  href: https://artifacts.apis.io/fin/errors/fin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fin/asyncapi/fin-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fin-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fin/conformance/fin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fin-conformance.yml
- group: design
  href: https://artifacts.apis.io/fin/lifecycle/fin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fin-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://fin.instatus.com
- group: operate
  href: https://artifacts.apis.io/fin/changelog/fin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fin-changelog.yml
- group: start
  href: https://artifacts.apis.io/fin/sandbox/fin-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fin-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fin/data-model/fin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fin-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fin/agentic-access/fin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fin/security/fin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fin-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fin/llms/fin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fin-llms.txt
- group: operate
  href: https://artifacts.apis.io/fin/deprecation/fin-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/fin-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/fin/capabilities/fin-capability-edges.yml
  title: Fin.com Business Capability Map
  type: X-CapabilityMap
  url: capabilities/fin-capability-edges.yml
created: '2026-07-17'
description: Fin.com is a New York-based cross-border payments company that gives businesses one API to collect, hold, convert and pay out money, with stablecoins such as USDC on one side of every flow. It issues named virtual accounts, pays out by bank and local rails, converts stablecoins and accepts crypto payments from exchanges. Fin.com was co-founded by Nabeel Alamgir and Mustafa Dar and announced a $20 million seed round on September 15, 2026, led by Expa and Garrett Camp with participation from Coinbase Ventures. Its regulated entity is FIN.COM Payments Inc., registered with FINTRAC and the Bank of Canada. It documents an Orchestration API at developer.fin.com and a version 4 API at docs.fin.com. Fin.com is a separate company from Fin (formerly TipLink, fin.tech) and Fin (formerly Intercom, fin.ai).
image: https://cdn.sanity.io/images/xemwqsar/production/0e65aec0795ced77ed5301b8627cbb88059d11d2-1200x630.webp?w=1200&h=630&q=80&fit=crop
json_schemas:
- name: AccountList
  property_count: 6
  slug: fin-account-list
- name: Account
  property_count: 13
  slug: fin-account
- name: AttachDocumentsToBusinessCustomerV2Input
  property_count: 4
  slug: fin-attach-documents-to-business-customer-v2-input
- name: BeneficiaryList
  property_count: 6
  slug: fin-beneficiary-list
- name: Beneficiary
  property_count: 8
  slug: fin-beneficiary
- name: Business
  property_count: 14
  slug: fin-business-customer-detail-v2
- name: CreateBusinessCustomerV2Input
  property_count: 10
  slug: fin-create-business-customer-v2-input
- name: CreateIndividualCustomerV2Input
  property_count: 5
  slug: fin-create-individual-customer-v2-input
- name: CustomerList
  property_count: 6
  slug: fin-customer-list
- name: Customer
  property_count: 23
  slug: fin-customer
- name: EventList
  property_count: 6
  slug: fin-event-list
- name: Event
  property_count: 6
  slug: fin-event
- name: Individual
  property_count: 15
  slug: fin-individual-customer-detail-v2
- name: Pagination
  property_count: 4
  slug: fin-pagination
- name: RequiredDocumentGroup
  property_count: 5
  slug: fin-required-document-group
- name: TokenResponse
  property_count: 1
  slug: fin-token-response
- name: TransferList
  property_count: 6
  slug: fin-transfer-list
- name: Transfer
  property_count: 29
  slug: fin-transfer
- name: VirtualAccountV3
  property_count: 11
  slug: fin-virtual-account-v3
- name: WebhookEndpointList
  property_count: 6
  slug: fin-webhook-endpoint-list
- name: WebhookEndpoint
  property_count: 19
  slug: fin-webhook-endpoint
jsonld:
- class_count: 61
  name: Fin Context
  property_count: 230
  slug: fin-context
layout: provider
mcp_servers:
- description: Remote MCP server at developer.fin.com over HTTP; 3 tools listed.
  name: Fin.com Docs MCP
  slug: fin-com-docs-mcp
modified: '2026-12-24'
name: Fin.com
nav: Providers
network: true
overview: 'Fin.com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Authentication API (Orchestration), Balances API (Orchestration), Beneficiaries API (v4), and 18 more. Tagged areas include Company, Payments, Cross-Border Payments, Stablecoins, and Fintech.


  The Fin.com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fin.com''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 46 more developer resources.'
plans:
- name: Fin.com Plans Pricing
  plan_count: 1
  slug: fin-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Fin.com Rate Limits
  slug: fin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Fin.com API Rules
  rule_count: 65
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 15
  slug: fin-rules
scopes:
- name: Fin.com Scopes
  scope_count: 20
  slug: fin-scopes
  summary_line: 20 scopes
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.11
      facet: regulatory
      mean: 19.5
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.61
  coverage:
    artifact_dirs: 43
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 23.7
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 79.7
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fin/fin-2026-07-25T214454.png
security:
- kind: authentication
  name: Fin.com Authentication
  slug: fin-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Fin.com Domain Security
  slug: fin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fin.com Vulnerability Disclosure
  slug: fin-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: fin-onboard-and-payout
  slug: fin-onboard-and-payout
  url: https://artifacts.apis.io/fin/skills/fin-onboard-and-payout.md
- name: fin
  slug: fin-orchestration-api
  url: https://artifacts.apis.io/fin/skills/fin-orchestration-api.md
- name: fin-receive-webhooks
  slug: fin-receive-webhooks
  url: https://artifacts.apis.io/fin/skills/fin-receive-webhooks.md
- name: fin-collect-into-usdc
  slug: fin-virtual-account-collect
  url: https://artifacts.apis.io/fin/skills/fin-virtual-account-collect.md
slug: fin
tags:
- Company
- Payments
- Cross-Border Payments
- Stablecoins
- Fintech
- Money Movement
- Foreign Exchange
- Virtual Accounts
- Cryptocurrency
website: https://www.fin.com
---
