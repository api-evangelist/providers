---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 104
  human_in_the_loop: 1
  name: Lead Bank Agentic Access
  operation_count: 157
  slug: lead-bank-agentic-access
  summary_line: 157 operations · 104 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Embedded-credit API supporting term loans, revolving lines of credit, in-app financing, and buy-now-pay-later products. Covers origination, underwriting, servicing, and disbursement.
  name: Lead Bank Lend API
  slug: lend
- description: Money-movement API spanning ACH, instant payments (RTP / FedNow), domestic and international wires, stablecoin transfers, and partner-configurable payment controls.
  name: Lead Bank Move API
  slug: move
- description: Card-issuing API for physical and virtual credit and debit cards plus custom-generated account numbers used in card-program back-ends.
  name: Lead Bank Issue API
  slug: issue
- description: Deposit-account API for opening and managing FDIC-insured accounts on behalf of partner-program end users, including multi-currency balances and flexible account structures.
  name: Lead Bank Store API
  slug: store
- description: File-based integration channel over SFTP for partners that ingest or emit batch files (NACHA, reconciliation, settlement reports).
  name: Lead Bank File Integrations (SFTP)
  slug: file-integrations
- description: Outbound webhook events covering account, payment, card, and lending lifecycle changes. Endpoints configured per partner program.
  name: Lead Bank Webhooks
  slug: webhooks
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Account Number API from Lead Bank — 7 operation(s) for account number.
  name: Lead Bank Account Number API
  slug: lead-bank-account-number-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The ACH API from Lead Bank — 5 operation(s) for ach.
  name: Lead Bank ACH API
  slug: lead-bank-ach-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Blockchain Payment API from Lead Bank — 2 operation(s) for blockchain payment.
  name: Lead Bank Blockchain Payment API
  slug: lead-bank-blockchain-payment-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Compliance API from Lead Bank — 11 operation(s) for compliance.
  name: Lead Bank Compliance API
  slug: lead-bank-compliance-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Entity API from Lead Bank — 2 operation(s) for entity.
  name: Lead Bank Entity API
  slug: lead-bank-entity-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Events API from Lead Bank — 2 operation(s) for events.
  name: Lead Bank Events API
  slug: lead-bank-events-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Funding API from Lead Bank — 3 operation(s) for funding.
  name: Lead Bank Funding API
  slug: lead-bank-funding-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Instant Payments API from Lead Bank — 7 operation(s) for instant payments.
  name: Lead Bank Instant Payments API
  slug: lead-bank-instant-payments-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Internal Transfer API from Lead Bank — 2 operation(s) for internal transfer.
  name: Lead Bank Internal Transfer API
  slug: lead-bank-internal-transfer-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Lending API from Lead Bank — 3 operation(s) for lending.
  name: Lead Bank Lending API
  slug: lead-bank-lending-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Lending Simulation API from Lead Bank — 1 operation(s) for lending simulation.
  name: Lead Bank Lending Simulation API
  slug: lead-bank-lending-simulation-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Originator API from Lead Bank — 5 operation(s) for originator.
  name: Lead Bank Originator API
  slug: lead-bank-originator-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Simulation API from Lead Bank — 11 operation(s) for simulation.
  name: Lead Bank Simulation API
  slug: lead-bank-simulation-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Subledger Balances API from Lead Bank — 2 operation(s) for subledger balances.
  name: Lead Bank Subledger Balances API
  slug: lead-bank-subledger-balances-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Wire API from Lead Bank — 4 operation(s) for wire.
  name: Lead Bank Wire API
  slug: lead-bank-wire-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The OAuth API from Lead Bank — 1 operation(s) for oauth.
  name: Lead Bank O Auth API
  slug: lead-bank-oauth-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Application API from Lead Bank — 3 operation(s) for application.
  name: Lead Bank Application API
  slug: lead-bank-application-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Core Account API from Lead Bank — 2 operation(s) for core account.
  name: Lead Bank Core Account API
  slug: lead-bank-core-account-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Core Balance API from Lead Bank — 2 operation(s) for core balance.
  name: Lead Bank Core Balance API
  slug: lead-bank-core-balance-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Core Transaction API from Lead Bank — 2 operation(s) for core transaction.
  name: Lead Bank Core Transaction API
  slug: lead-bank-core-transaction-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Files API from Lead Bank — 2 operation(s) for files.
  name: Lead Bank Files API
  slug: lead-bank-files-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Receivable API from Lead Bank — 2 operation(s) for receivable.
  name: Lead Bank Receivable API
  slug: lead-bank-receivable-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Receivable Sale API from Lead Bank — 2 operation(s) for receivable sale.
  name: Lead Bank Receivable Sale API
  slug: lead-bank-receivable-sale-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The User Account API from Lead Bank — 8 operation(s) for user account.
  name: Lead Bank User Account API
  slug: lead-bank-user-account-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The User Credit Balance API from Lead Bank — 6 operation(s) for user credit balance.
  name: Lead Bank User Credit Balance API
  slug: lead-bank-user-credit-balance-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The User Credit Transaction API from Lead Bank — 3 operation(s) for user credit transaction.
  name: Lead Bank User Credit Transaction API
  slug: lead-bank-user-credit-transaction-api
artifact_total: 57
collections:
- collection_type: open
  name: Lead Bank Account Number API
  slug: open-lead-bank-account-number-api
- collection_type: open
  name: Lead Bank Account Number ACH API
  slug: open-lead-bank-ach-api
- collection_type: open
  name: Lead Bank Account Number Blockchain Payment API
  slug: open-lead-bank-blockchain-payment-api
- collection_type: open
  name: Lead Bank Account Number Compliance API
  slug: open-lead-bank-compliance-api
- collection_type: open
  name: Lead Bank Account Number Entity API
  slug: open-lead-bank-entity-api
- collection_type: open
  name: Lead Bank Account Number Events API
  slug: open-lead-bank-events-api
- collection_type: open
  name: Lead Bank Account Number Funding API
  slug: open-lead-bank-funding-api
- collection_type: open
  name: Lead Bank Account Number Instant Payments API
  slug: open-lead-bank-instant-payments-api
- collection_type: open
  name: Lead Bank Account Number Internal Transfer API
  slug: open-lead-bank-internal-transfer-api
- collection_type: open
  name: Lead Bank Account Number Lending API
  slug: open-lead-bank-lending-api
- collection_type: open
  name: Lead Bank Account Number Lending Simulation API
  slug: open-lead-bank-lending-simulation-api
- collection_type: open
  name: Lead Bank Account Number OAuth API
  slug: open-lead-bank-oauth-api
- collection_type: open
  name: Lead Bank Account Number Originator API
  slug: open-lead-bank-originator-api
- collection_type: open
  name: Lead Bank Account Number Simulation API
  slug: open-lead-bank-simulation-api
- collection_type: open
  name: Lead Bank Account Number Subledger Balances API
  slug: open-lead-bank-subledger-balances-api
- collection_type: open
  name: Lead Bank Account Number Wire API
  slug: open-lead-bank-wire-api
- collection_type: open
  name: Lead Bank
  slug: open-lead-bank
common:
- group: commercial
  href: https://artifacts.apis.io/lead-bank/plans/lead-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lead-bank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lead-bank/rate-limits/lead-bank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lead-bank-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lead-bank/finops/lead-bank-finops.yml
  title: ''
  type: FinOps
  url: finops/lead-bank-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lead.bank/blog
- group: other
  href: https://artifacts.apis.io/lead-bank/capabilities/lead-bank-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/lead-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lead-bank/agentic-access/lead-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lead-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lead-bank/security/lead-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lead-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lead-bank/authentication/lead-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lead-bank-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://lead.bank/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lead.bank/
- group: start
  title: ''
  type: PartnerPortal
  url: https://partners.lead.bank/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lead.bank/changelog
- group: operate
  title: ''
  type: ContactSales
  url: https://lead.bank/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lead-bank
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.lead.bank/llms.txt
created: '2026-05-23'
description: Lead Bank is a Kansas City-chartered FDIC-insured bank operating as a sponsor bank and embedded-finance infrastructure provider for fintech partners. The platform is organized around four product pillars - Lend (term loans, lines of credit, BNPL, in-app financing), Move (ACH, instant payments, wires, international wires, stablecoin transfers, payment controls), Issue (physical and virtual credit / debit cards, custom account numbers), and Store (FDIC-insured multi-currency deposit accounts). APIs and file integrations (SFTP) are documented at docs.lead.bank but access is gated through Lead Bank's partner-onboarding process. Recognized on the Forbes Next Billion-Dollar Startups and CNBC Disruptor 50 lists.
finops:
- has_sources: false
  method: generated
  name: Lead Bank Finops
  primary_unit: ''
  service_category: API
  slug: lead-bank-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lead-bank.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.lead.bank over HTTP; 3 tools listed.
  name: Lead Bank MCP Server
  slug: lead-bank
modified: '2026-10-06'
name: Lead Bank
nav: Providers
network: true
overview: 'Lead Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Account Number API, ACH API, Blockchain Payment API, and 29 more. Tagged areas include Banking, Sponsor Bank, Embedded Finance, Banking as a Service, and Payments.


  The Lead Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Lead Bank''s developer surface includes engineering blog, authentication, documentation, changelog, and 11 more developer resources.'
plans:
- name: Lead Bank Plans Pricing
  plan_count: 1
  slug: lead-bank-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Lead Bank Rate Limits
  slug: lead-bank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Lead Bank API Rules
  rule_count: 57
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 17
  slug: lead-bank-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 59.8
    developer_ergonomics: 23.8
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 60.5
      total: 43
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lead-bank/lead-bank-2026-06-20T184345.png
security:
- kind: authentication
  name: Lead Bank Authentication
  slug: lead-bank-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lead Bank Domain Security
  slug: lead-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lead-bank
tags:
- Banking
- Sponsor Bank
- Embedded Finance
- Banking as a Service
- Payments
- Lending
- Cards
- Deposits
website: https://lead.bank/
---
