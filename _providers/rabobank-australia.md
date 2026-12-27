---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://openbanking.api.rabobank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Rabobank Australia Banking Account Balances API
  slug: rabobank-australia-banking-account-balances-api
- baseURL: https://openbanking.api.rabobank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Rabobank Australia Banking Account Direct Debits API
  slug: rabobank-australia-banking-account-direct-debits-api
- baseURL: https://openbanking.api.rabobank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Rabobank Australia Banking Account Scheduled Payments API
  slug: rabobank-australia-banking-account-scheduled-payments-api
- baseURL: https://openbanking.api.rabobank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Rabobank Australia Banking Account Transactions API
  slug: rabobank-australia-banking-account-transactions-api
- baseURL: https://openbanking.api.rabobank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Rabobank Australia Banking Accounts API
  slug: rabobank-australia-banking-accounts-api
- baseURL: https://openbanking.api.rabobank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Rabobank Australia Banking Payees API
  slug: rabobank-australia-banking-payees-api
- baseURL: https://openbanking.api.rabobank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Rabobank Australia Banking Products API
  slug: rabobank-australia-banking-products-api
artifact_total: 19
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-rabobank-australia-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-rabobank-australia-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-rabobank-australia-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-rabobank-australia-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-rabobank-australia-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-rabobank-australia-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-rabobank-australia-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/rabobank-australia/capabilities/rabobank-australia-capability-edges.yml
  title: Rabobank Australia Business Capability Map
  type: CapabilityMap
  url: capabilities/rabobank-australia-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/rabobank-australia/security/rabobank-australia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rabobank-australia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rabobank-australia/authentication/rabobank-australia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rabobank-australia-authentication.yml
- group: design
  href: https://artifacts.apis.io/rabobank-australia/conventions/rabobank-australia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rabobank-australia-conventions.yml
- group: design
  href: https://artifacts.apis.io/rabobank-australia/errors/rabobank-australia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rabobank-australia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rabobank-australia/lifecycle/rabobank-australia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rabobank-australia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rabobank-australia/conformance/rabobank-australia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rabobank-australia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rabobank-australia/conformance/rabobank-australia-conformance.yml
  title: ''
  type: Compliance
  url: conformance/rabobank-australia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rabobank-australia/scopes/rabobank-australia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rabobank-australia-scopes.yml
- group: operate
  href: https://artifacts.apis.io/rabobank-australia/lifecycle/rabobank-australia-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/rabobank-australia-lifecycle.yml
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#banking-apis
- group: design
  href: https://artifacts.apis.io/rabobank-australia/data-model/rabobank-australia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rabobank-australia-data-model.yml
- group: agent
  href: https://artifacts.apis.io/rabobank-australia/mcp/rabobank-australia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rabobank-australia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rabobank-australia/skills/rabobank-australia-list-products.md
  title: ''
  type: AgentSkill
  url: skills/rabobank-australia-list-products.md
- group: other
  href: https://artifacts.apis.io/rabobank-australia/overlays/rabobank-australia-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rabobank-australia-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rabobank-australia/llms/rabobank-australia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rabobank-australia-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.rabobank.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openbanking.api.rabobank.com.au/ob/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rabobank.com.au/support/open-banking
- group: operate
  title: ''
  type: Support
  url: https://www.rabobank.com.au/support/faqs/open-banking
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rabobank.com.au/termsandconditions
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/rabobankaustralia
created: '2026-07-20'
description: Rabobank Australia is the Australian arm of Rabobank Group, the Netherlands-headquartered cooperative bank and one of the world's leading food and agribusiness specialist lenders. In Australia it operates as an Authorised Deposit-taking Institution (ADI), offering rural and agribusiness finance alongside consumer online savings accounts and term deposits, including SMSF products. As a member-focused, cooperatively owned institution rather than a shareholder-driven bank, its Australian retail and business deposit products fall under the Consumer Data Right (CDR / Open Banking). Rabobank therefore exposes a public, unauthenticated Product Reference Data (PRD) API that conforms to the Data Standards Body (DSB) Consumer Data Standards, while authenticated consumer data sharing follows the CDR accredited data recipient (ADR) model built on OAuth2 / OpenID Connect (FAPI).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rabobank-australia.png
layout: provider
modified: '2026-07-21'
name: Rabobank Australia
nav: Providers
network: true
overview: 'Rabobank Australia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Rabobank Australia catalog on APIs.io includes 1 Spectral governance ruleset.


  Rabobank Australia''s developer surface includes authentication, API reference, documentation, support, and 18 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Rabobank Australia API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: rabobank-australia-rules
scopes:
- name: Rabobank Australia Scopes
  scope_count: 10
  slug: rabobank-australia-scopes
  summary_line: 10 scopes
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 20.4
      score: 35.8
      weight: 0.15
    base: 38.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.62
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 30.4
    contract_governance: 31.8
    contract_quality: 49.5
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 40.6
  provenance:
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
screenshot: https://apis.io/screenshots/rabobank-australia/rabobank-australia-2026-07-21T114745.png
security:
- kind: authentication
  name: Rabobank Australia Authentication
  slug: rabobank-australia-authentication
  summary_line: none/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Rabobank Australia Domain Security
  slug: rabobank-australia-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Discover Rabobank Australia banking products
  slug: rabobank-australia-list-products
  url: https://artifacts.apis.io/rabobank-australia/skills/rabobank-australia-list-products.md
slug: rabobank-australia
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Agribusiness
- Product Reference Data
website: https://www.rabobank.com.au/
---
