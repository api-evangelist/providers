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
  band: agent-ready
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bank of us Agentic Access
  operation_count: 19
  slug: bank-of-us-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://api.bankofus.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Bank of us Banking Account Balances API
  slug: bank-of-us-banking-account-balances-api
- baseURL: https://api.bankofus.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Bank of us Banking Account Direct Debits API
  slug: bank-of-us-banking-account-direct-debits-api
- baseURL: https://api.bankofus.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Bank of us Banking Account Scheduled Payments API
  slug: bank-of-us-banking-account-scheduled-payments-api
- baseURL: https://api.bankofus.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Bank of us Banking Account Transactions API
  slug: bank-of-us-banking-account-transactions-api
- baseURL: https://api.bankofus.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Bank of us Banking Accounts API
  slug: bank-of-us-banking-accounts-api
- baseURL: https://api.bankofus.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Bank of us Banking Payees API
  slug: bank-of-us-banking-payees-api
- baseURL: https://api.bankofus.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Bank of us Banking Products API
  slug: bank-of-us-banking-products-api
artifact_total: 21
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-bank-of-us-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-bank-of-us-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-bank-of-us-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-bank-of-us-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-bank-of-us-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-bank-of-us-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-bank-of-us-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/bank-of-us/capabilities/bank-of-us-capability-edges.yml
  title: Bank of us Business Capability Map
  type: CapabilityMap
  url: capabilities/bank-of-us-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bank-of-us/agentic-access/bank-of-us-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bank-of-us-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-us/authentication/bank-of-us-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bank-of-us-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-us/scopes/bank-of-us-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bank-of-us-scopes.yml
- group: design
  href: https://artifacts.apis.io/bank-of-us/conformance/bank-of-us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bank-of-us-conformance.yml
- group: design
  href: https://artifacts.apis.io/bank-of-us/errors/bank-of-us-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bank-of-us-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bank-of-us/lifecycle/bank-of-us-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bank-of-us-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bank-of-us/lifecycle/bank-of-us-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bank-of-us-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bank-of-us/conventions/bank-of-us-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bank-of-us-conventions.yml
- group: design
  href: https://artifacts.apis.io/bank-of-us/data-model/bank-of-us-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bank-of-us-data-model.yml
- group: other
  href: https://artifacts.apis.io/bank-of-us/overlays/bank-of-us-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bank-of-us-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bank-of-us/llms/bank-of-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bank-of-us-llms.txt
- group: agent
  href: https://artifacts.apis.io/bank-of-us/mcp/bank-of-us-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bank-of-us-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bank-of-us/skills/bank-of-us-product-lookup.md
  title: ''
  type: AgentSkill
  url: skills/bank-of-us-product-lookup.md
- group: agent
  href: https://artifacts.apis.io/bank-of-us/well-known/bank-of-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bank-of-us-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-us/well-known/bank-of-us-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bank-of-us-security.txt
- group: auth
  href: https://artifacts.apis.io/bank-of-us/security/bank-of-us-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bank-of-us-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-us/security/bank-of-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-of-us-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://bankofus.com.au/.well-known/security.txt
- group: company
  title: ''
  type: Website
  url: https://www.bankofus.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://bankofus.com.au/open-banking
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bankofus.com.au/open-banking
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#consumer-data-standards-banking-apis
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bank-of-us/
- group: company
  title: ''
  type: Blog
  url: https://www.bankofus.com.au/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankofus.com.au/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.bankofus.com.au/contact
created: '2026-07-20'
description: Bank of us is Tasmania's only customer-owned bank, a mutual authorised deposit-taking institution (ADI) trading as B&E Ltd (brand "BNE LTD") and headquartered in Launceston, Tasmania. Formed from the former Bass & Equitable Building Society and rebranded to Bank of us in 2016, it is owned by its members rather than shareholders and offers home loans, personal and business banking, savings, and term deposits. As a regulated ADI it participates in Australia's Consumer Data Right (CDR / Open Banking) as a data holder, exposing a public, unauthenticated Product Reference Data (PRD) API that conforms to the Data Standards Body (DSB) Consumer Data Standards, and enabling customers to share account and transaction data with accredited data recipients under ACCC oversight.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bank-of-us.png
layout: provider
modified: '2026-07-21'
name: Bank of us
nav: Providers
network: true
overview: 'Bank of us publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Bank of us catalog on APIs.io includes 1 Spectral governance ruleset.


  Bank of us'' developer surface includes authentication, documentation, API reference, engineering blog, support, and 22 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Bank of us API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: bank-of-us-rules
scopes:
- name: Bank of us Scopes
  scope_count: 5
  slug: bank-of-us-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 20.4
      score: 40.2
      weight: 0.15
    base: 36.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.68
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    conformance: derived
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
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bank-of-us/bank-of-us-2026-07-21T114712.png
security:
- kind: authentication
  name: Bank of us Authentication
  slug: bank-of-us-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: Bank of us Domain Security
  slug: bank-of-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bank of us Vulnerability Disclosure
  slug: bank-of-us-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: Look up Bank of us banking products
  slug: bank-of-us-product-lookup
  url: https://artifacts.apis.io/bank-of-us/skills/bank-of-us-product-lookup.md
slug: bank-of-us
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Tasmania
- Mutual
- Product Reference Data
website: https://www.bankofus.com.au/
---
