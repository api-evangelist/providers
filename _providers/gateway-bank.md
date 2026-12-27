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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Gateway Bank Agentic Access
  operation_count: 19
  slug: gateway-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://public.cdr-api.gatewaybank.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Gateway Bank Banking Account Balances API
  slug: gateway-bank-banking-account-balances-api
- baseURL: https://public.cdr-api.gatewaybank.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Gateway Bank Banking Account Direct Debits API
  slug: gateway-bank-banking-account-direct-debits-api
- baseURL: https://public.cdr-api.gatewaybank.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Gateway Bank Banking Account Scheduled Payments API
  slug: gateway-bank-banking-account-scheduled-payments-api
- baseURL: https://public.cdr-api.gatewaybank.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Gateway Bank Banking Account Transactions API
  slug: gateway-bank-banking-account-transactions-api
- baseURL: https://public.cdr-api.gatewaybank.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account endpoints
  name: Gateway Bank Banking Accounts API
  slug: gateway-bank-banking-accounts-api
- baseURL: https://public.cdr-api.gatewaybank.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Gateway Bank Banking Payees API
  slug: gateway-bank-banking-payees-api
- baseURL: https://public.cdr-api.gatewaybank.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Product endpoints
  name: Gateway Bank Banking Products API
  slug: gateway-bank-banking-products-api
artifact_total: 20
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-gateway-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-gateway-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-gateway-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-gateway-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-gateway-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-gateway-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-gateway-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/gateway-bank/capabilities/gateway-bank-capability-edges.yml
  title: Gateway Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/gateway-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gateway-bank/agentic-access/gateway-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gateway-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gateway-bank/security/gateway-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gateway-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gateway-bank/authentication/gateway-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gateway-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gateway-bank/scopes/gateway-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gateway-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/gateway-bank/conventions/gateway-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gateway-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/gateway-bank/errors/gateway-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gateway-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gateway-bank/conformance/gateway-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gateway-bank-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.gatewaybank.com.au/important-information/consumer-data-right-cdr/
- group: design
  href: https://artifacts.apis.io/gateway-bank/lifecycle/gateway-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gateway-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: agent
  href: https://artifacts.apis.io/gateway-bank/well-known/gateway-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gateway-bank-well-known.yml
- group: agent
  href: https://artifacts.apis.io/gateway-bank/mcp/gateway-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gateway-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gateway-bank/skills/gateway-bank-browse-products.md
  title: ''
  type: AgentSkill
  url: skills/gateway-bank-browse-products.md
- group: design
  href: https://artifacts.apis.io/gateway-bank/data-model/gateway-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gateway-bank-data-model.yml
- group: other
  href: https://artifacts.apis.io/gateway-bank/overlays/gateway-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gateway-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gateway-bank/llms/gateway-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gateway-bank-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.gatewaybank.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gatewaybank.com.au/important-information/consumer-data-right-cdr/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gatewaybank.com.au/important-information/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/gateway-bank-ltd
- group: commercial
  href: https://artifacts.apis.io/gateway-bank/terms/gateway-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gateway-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gateway-bank/compliance/gateway-bank-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gateway-bank-compliance.yml
- group: other
  href: https://artifacts.apis.io/gateway-bank/eligibility/gateway-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gateway-bank-eligibility.yml
created: '2026-07-20'
description: Gateway Bank Ltd is a 100% customer-owned Australian mutual bank headquartered in Sydney, New South Wales. Founded in 1955 as Gateway Credit Union and rebranded to Gateway Bank in 2018, it is an APRA-regulated Authorised Deposit-taking Institution (ADI) serving more than 30,000 members with over one billion dollars in assets across transaction and savings accounts, home, personal and car loans, reverse and commercial mortgages, term deposits and Visa debit cards. As an active ADI, Gateway Bank is a designated data holder under Australia's Consumer Data Right (CDR / Open Banking) and implements the full Data Standards Body (DSB) Consumer Data Standards Banking API surface - a public, unauthenticated Product Reference Data (PRD) API plus the consumer-authorized Accounts, Balances, Transactions, Direct Debits, Scheduled Payments and Payees endpoints accessed through the CDR Accredited Data Recipient model. Its registered CDR public base URI is https://public.cdr-api.gatewaybank.com.au.
  As a small customer-owned mutual, Gateway Bank does not operate a broader self-serve first-party developer portal beyond these CDR obligations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gateway-bank.png
layout: provider
modified: '2026-07-21'
name: Gateway Bank
nav: Providers
network: true
overview: 'Gateway Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Gateway Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Gateway Bank''s developer surface includes authentication, documentation, and 22 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Gateway Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: gateway-bank-rules
scopes:
- name: Gateway Bank Scopes
  scope_count: 5
  slug: gateway-bank-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 20.4
      score: 35.8
      weight: 0.15
    base: 40.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.12
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 52.2
    contract_governance: 31.8
    contract_quality: 49.5
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 35.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gateway-bank/gateway-bank-2026-07-21T114722.png
security:
- kind: authentication
  name: Gateway Bank Authentication
  slug: gateway-bank-authentication
  summary_line: none/oauth2/openIdConnect · 0 schemes
- kind: domain-security
  name: Gateway Bank Domain Security
  slug: gateway-bank-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Browse Gateway Bank banking products
  slug: gateway-bank-browse-products
  url: https://artifacts.apis.io/gateway-bank/skills/gateway-bank-browse-products.md
slug: gateway-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Mutual Bank
- Customer Owned
- Australia
- Product Reference Data
website: https://www.gatewaybank.com.au/
---
