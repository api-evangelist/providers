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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Salt Edge Agentic Access
  operation_count: 18
  slug: salt-edge-agentic-access
  summary_line: 18 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: REST API for retrieving end-user accounts, transactions, balances, and identity across 5,000+ banks worldwide.
  name: Salt Edge Account Information API
  slug: account-information-api
- description: Initiate single, recurring, and bulk SEPA / domestic payments via PSD2 PISP.
  name: Salt Edge Payment Initiation API
  slug: payment-initiation-api
- description: APIs for banks adopting open banking - exposes their data to TPPs through Salt Edge's compliance gateway.
  name: Salt Edge Partners (Compliance Solution) API
  slug: partners-api
- description: Categorize and enrich transactions, identify merchants, and surface financial insights.
  name: Salt Edge Data Enrichment API
  slug: data-enrichment-api
- baseURL: https://www.saltedge.com/api/v5
  baseurl_source: declared
  description: The Accounts API from Salt Edge — 1 operation(s) for accounts.
  name: Salt Edge Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts for a connection
    question: What accounts are linked to a connection?
  phrasing_ops: 1
  slug: salt-edge-accounts-api
- baseURL: https://www.saltedge.com/api/v5
  baseurl_source: declared
  description: The Connect Sessions API from Salt Edge — 1 operation(s) for connect sessions.
  name: Salt Edge Connect Sessions API
  phrasing_intents:
  - id: createConnectSession
    intent: Start a hosted connection flow
    question: How do I start a hosted connection flow for a customer?
  phrasing_ops: 1
  slug: salt-edge-connect-sessions-api
- baseURL: https://www.saltedge.com/api/v5
  baseurl_source: declared
  description: The Connections API from Salt Edge — 4 operation(s) for connections.
  name: Salt Edge Connections API
  phrasing_intents:
  - id: listConnections
    intent: List a customer's connections
    question: Which bank connections does a customer have?
  - id: createConnection
    intent: Connect a bank account
    question: How do I link a customer's bank account?
  - id: showConnection
    intent: Show a connection
    question: What status is a connection in?
  - id: removeConnection
    intent: Disconnect a bank connection
    question: How do I unlink a bank account from a customer?
  - id: reconnectConnection
    intent: Reconnect a connection with new credentials
    question: How do I reconnect a connection with new login details?
  - id: refreshConnection
    intent: Refresh a connection's data
    question: How do I pull fresh data from a connection?
  phrasing_ops: 6
  slug: salt-edge-connections-api
- baseURL: https://www.saltedge.com/api/v5
  baseurl_source: declared
  description: The Consents API from Salt Edge — 2 operation(s) for consents.
  name: Salt Edge Consents API
  phrasing_intents:
  - id: listConsents
    intent: List account information consents
    question: Which bank data consents does a customer have?
  - id: revokeConsent
    intent: Revoke an account information consent
    question: How do I stop a bank from pulling data for a customer?
  phrasing_ops: 2
  slug: salt-edge-consents-api
- baseURL: https://www.saltedge.com/api/v5
  baseurl_source: declared
  description: The Countries API from Salt Edge — 1 operation(s) for countries.
  name: Salt Edge Countries API
  phrasing_intents:
  - id: listCountries
    intent: List countries supported for connections
    question: Which countries can I connect bank accounts from?
  phrasing_ops: 1
  slug: salt-edge-countries-api
- baseURL: https://www.saltedge.com/api/v5
  baseurl_source: declared
  description: The Customers API from Salt Edge — 2 operation(s) for customers.
  name: Salt Edge Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List or find customers
    question: How do I find a customer by id?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to my app?
  - id: removeCustomer
    intent: Remove a customer
    question: How do I delete a customer?
  phrasing_ops: 3
  slug: salt-edge-customers-api
- baseURL: https://www.saltedge.com/api/v5
  baseurl_source: declared
  description: The Holder Info API from Salt Edge — 1 operation(s) for holder info.
  name: Salt Edge Holder Info API
  phrasing_intents:
  - id: getHolderInfo
    intent: Get the account holder's name and address
    question: What name and address is on file for a connection's account holder?
  phrasing_ops: 1
  slug: salt-edge-holder-info-api
- baseURL: https://www.saltedge.com/api/v5
  baseurl_source: declared
  description: The Providers API from Salt Edge — 2 operation(s) for providers.
  name: Salt Edge Providers API
  phrasing_intents:
  - id: listProviders
    intent: List banks available for connections
    question: Which banks can I connect accounts from?
  - id: showProvider
    intent: Get details of one bank provider
    question: What does a single provider record include?
  phrasing_ops: 2
  slug: salt-edge-providers-api
- baseURL: https://www.saltedge.com/api/v5
  baseurl_source: declared
  description: The Transactions API from Salt Edge — 1 operation(s) for transactions.
  name: Salt Edge Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions for a connection
    question: How do I pull transaction history for a bank connection?
  phrasing_ops: 1
  slug: salt-edge-transactions-api
artifact_total: 30
collections:
- collection_type: open
  name: Salt Edge Account Information Accounts API
  slug: open-salt-edge-accounts-api
- collection_type: open
  name: Salt Edge Account Information Accounts Connect Sessions API
  slug: open-salt-edge-connect-sessions-api
- collection_type: open
  name: Salt Edge Account Information Accounts Connections API
  slug: open-salt-edge-connections-api
- collection_type: open
  name: Salt Edge Account Information Accounts Consents API
  slug: open-salt-edge-consents-api
- collection_type: open
  name: Salt Edge Account Information Accounts Countries API
  slug: open-salt-edge-countries-api
- collection_type: open
  name: Salt Edge Account Information Accounts Customers API
  slug: open-salt-edge-customers-api
- collection_type: open
  name: Salt Edge Account Information Accounts Holder Info API
  slug: open-salt-edge-holder-info-api
- collection_type: open
  name: Salt Edge Account Information Accounts Providers API
  slug: open-salt-edge-providers-api
- collection_type: open
  name: Salt Edge Account Information Accounts Transactions API
  slug: open-salt-edge-transactions-api
- collection_type: open
  name: Salt Edge Account Information API
  slug: open-salt-edge
common:
- group: company
  title: ''
  type: Website
  url: https://www.saltedge.com/
- group: other
  href: https://artifacts.apis.io/salt-edge/capabilities/salt-edge-capability-edges.yml
  title: Salt Edge Business Capability Map
  type: CapabilityMap
  url: capabilities/salt-edge-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/salt-edge/agentic-access/salt-edge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salt-edge-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salt-edge/security/salt-edge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salt-edge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salt-edge/authentication/salt-edge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salt-edge-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.saltedge.com/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saltedge
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/salt-edge
- group: start
  title: ''
  type: Portal
  url: https://www.saltedge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.saltedge.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.saltedge.com/pricing
- group: commercial
  href: https://artifacts.apis.io/salt-edge/plans/salt-edge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salt-edge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/salt-edge/rate-limits/salt-edge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salt-edge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salt-edge/finops/salt-edge-finops.yml
  title: ''
  type: FinOps
  url: finops/salt-edge-finops.yml
created: '2026-05-08'
description: Salt Edge is a global open-banking aggregator providing account information, payment initiation, data enrichment, merchant identification, AML transaction monitoring, and open-banking compliance solutions across 5,000+ banks. The Salt Edge API exposes Account Information (AIS) and Payment Initiation (PIS) services plus add-on Data Enrichment and AML endpoints under a single REST surface.
finops:
- has_sources: true
  method: generated
  name: Salt Edge Finops
  primary_unit: ''
  service_category: Open Banking
  slug: salt-edge-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salt-edge.png
layout: provider
modified: '2026-05-08'
name: Salt Edge
nav: Providers
network: true
overview: 'Salt Edge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Connect Sessions API, Connections API, and 10 more. Tagged areas include Fintech, Open Banking, PSD2, Aggregator, and Global.


  The Salt Edge catalog on APIs.io includes 1 Spectral governance ruleset.


  Salt Edge''s developer surface includes authentication, engineering blog, developer portal, documentation, pricing, and 9 more developer resources.'
plans:
- name: Salt Edge Plans Pricing
  plan_count: 4
  slug: salt-edge-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Salt Edge Rate Limits
  slug: salt-edge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Salt Edge API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: salt-edge-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 20.4
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.8
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/salt-edge/salt-edge-2026-06-20T193356.png
security:
- kind: authentication
  name: Salt Edge Authentication
  slug: salt-edge-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Salt Edge Domain Security
  slug: salt-edge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salt-edge
tags:
- Fintech
- Open Banking
- PSD2
- Aggregator
- Global
- AISP
- PISP
- Compliance
- AML
- Data Aggregation
website: https://www.saltedge.com/
---
