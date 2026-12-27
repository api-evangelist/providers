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
    agentic_access: true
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
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Avenue Bank Agentic Access
  operation_count: 19
  slug: avenue-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://api.avenuebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Avenue Bank Banking Account Balances API
  slug: avenue-bank-banking-account-balances-api
- baseURL: https://api.avenuebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Avenue Bank Banking Account Direct Debits API
  slug: avenue-bank-banking-account-direct-debits-api
- baseURL: https://api.avenuebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Avenue Bank Banking Account Scheduled Payments API
  slug: avenue-bank-banking-account-scheduled-payments-api
- baseURL: https://api.avenuebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Avenue Bank Banking Account Transactions API
  slug: avenue-bank-banking-account-transactions-api
- baseURL: https://api.avenuebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Avenue Bank Banking Accounts API
  slug: avenue-bank-banking-accounts-api
- baseURL: https://api.avenuebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Avenue Bank Banking Payees API
  slug: avenue-bank-banking-payees-api
- baseURL: https://api.avenuebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Avenue Bank Banking Products API
  slug: avenue-bank-banking-products-api
artifact_total: 22
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-avenue-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-avenue-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-avenue-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-avenue-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-avenue-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-avenue-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-avenue-bank-banking-products-api
common:
- group: agent
  href: https://artifacts.apis.io/avenue-bank/agentic-access/avenue-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/avenue-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/avenue-bank/security/avenue-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avenue-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avenuebank.com.au/
- group: company
  title: ''
  type: Blog
  url: https://www.avenuebank.com.au/news/
- group: operate
  title: ''
  type: Support
  url: https://www.avenuebank.com.au/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avenuebank.com.au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avenuebank.com.au/legal/
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/avenuebank
- group: start
  title: ''
  type: SignUp
  url: https://application.avenuebank.com.au
- group: agent
  href: https://artifacts.apis.io/avenue-bank/llms/avenue-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avenue-bank-llms.txt
- group: auth
  href: https://artifacts.apis.io/avenue-bank/authentication/avenue-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avenue-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/avenue-bank/scopes/avenue-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/avenue-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/avenue-bank/conventions/avenue-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/avenue-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/avenue-bank/errors/avenue-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/avenue-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/avenue-bank/conformance/avenue-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avenue-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/avenue-bank/lifecycle/avenue-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avenue-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/avenue-bank/data-model/avenue-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/avenue-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/avenue-bank/mcp/avenue-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/avenue-bank-mcp.yml
- group: other
  href: https://artifacts.apis.io/avenue-bank/overlays/avenue-bank-cds-banking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avenue-bank-cds-banking-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/avenue-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/avenue-bank/privacy/avenue-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avenue-bank-privacy-policy.yml
created: '2026-07-20'
description: Avenue Bank Ltd (ABN 24 628 073 085, AFSL 520239) is an Australian Authorised Deposit-taking Institution (ADI) regulated by APRA, holding a full (unrestricted) banking licence granted in 2024 after operating as a Restricted ADI from 2021. Founded by Dale Hurley and Colin Porter (co-founders of CreditorWatch) and majority-backed by Sherman Ma's Liberty Financial Group as its largest strategic shareholder, Avenue is a digital business bank that is the first and only Australian bank specialising exclusively in bank guarantees for SMEs, alongside term deposits. As an ADI, Avenue is a designated data holder class under Australia's Consumer Data Right (CDR / Open Banking) and is therefore subject to the shared Data Standards Body (DSB) Consumer Data Standards Banking API surface (Get Products through Get Payees) that every ADI data holder implements verbatim under the /cds-au/v1 path. Avenue holds a permanent ACCC exemption (granted 6 June 2025, s56GD) covering the term-deposit aspect
  of its bank guarantee product, publishes no first-party developer portal, and a probe of its API host on 2026-07-21 returned HTTP 403 (WAF) rather than a CDS-conformant payload, so its live CDR data-holder surface is documented here against the standard but recorded as unverified.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avenue-bank.png
layout: provider
modified: '2026-07-21'
name: Avenue Bank
nav: Providers
network: true
overview: 'Avenue Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Data Right.


  The Avenue Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Avenue Bank''s developer surface includes engineering blog, support, signup flow, authentication, and 17 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Avenue Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: avenue-bank-rules
scopes:
- name: Avenue Bank Scopes
  scope_count: 5
  slug: avenue-bank-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 20.4
      score: 28.1
      weight: 0.15
    base: 19.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.88
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 18.2
    contract_quality: 13.7
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 20.9
  provenance:
    agentic_access: first-party
    conformance: derived
    contracts:
      callable: 0.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: cdr-banking
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/avenue-bank/avenue-bank-2026-07-21T114700.png
security:
- kind: authentication
  name: Avenue Bank Authentication
  slug: avenue-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 2 schemes
- kind: domain-security
  name: Avenue Bank Domain Security
  slug: avenue-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Read consented accounts and balances
  slug: avenue-bank-accounts-and-balances
  url: https://artifacts.apis.io/avenue-bank/skills/avenue-bank-accounts-and-balances.md
- name: List Avenue Bank products (public CDR PRD)
  slug: avenue-bank-product-reference
  url: https://artifacts.apis.io/avenue-bank/skills/avenue-bank-product-reference.md
- name: Retrieve consented account transactions
  slug: avenue-bank-transactions
  url: https://artifacts.apis.io/avenue-bank/skills/avenue-bank-transactions.md
slug: avenue-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Data Right
- Consumer Banking
- Business Banking
- Bank Guarantees
- Australia
- ADI
website: https://www.avenuebank.com.au/
---
