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
  - scopes
  - security
  trial: false
  try_now: true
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
    openapi_examples: verified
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BankSA Agentic Access
  operation_count: 19
  slug: banksa-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://digital-api.banksa.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: BankSA Banking Account Balances API
  slug: banksa-banking-account-balances-api
- baseURL: https://digital-api.banksa.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: BankSA Banking Account Direct Debits API
  slug: banksa-banking-account-direct-debits-api
- baseURL: https://digital-api.banksa.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: BankSA Banking Account Scheduled Payments API
  slug: banksa-banking-account-scheduled-payments-api
- baseURL: https://digital-api.banksa.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: BankSA Banking Account Transactions API
  slug: banksa-banking-account-transactions-api
- baseURL: https://digital-api.banksa.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: BankSA Banking Accounts API
  slug: banksa-banking-accounts-api
- baseURL: https://digital-api.banksa.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: BankSA Banking Payees API
  slug: banksa-banking-payees-api
- baseURL: https://digital-api.banksa.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: BankSA Banking Products API
  slug: banksa-banking-products-api
artifact_total: 25
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-banksa-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-banksa-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-banksa-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-banksa-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-banksa-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-banksa-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-banksa-banking-products-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.banksa.com.au/business/payment-solutions/eftpos-fees
- group: commercial
  href: https://artifacts.apis.io/banksa/plans/banksa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/banksa-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/banksa/capabilities/banksa-capability-edges.yml
  title: BankSA Business Capability Map
  type: CapabilityMap
  url: capabilities/banksa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/banksa/agentic-access/banksa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/banksa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/banksa/security/banksa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/banksa-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.banksa.com.au/online-services/security-centre
- group: auth
  href: https://artifacts.apis.io/banksa/security/banksa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banksa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/banksa/authentication/banksa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/banksa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/banksa/scopes/banksa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/banksa-scopes.yml
- group: design
  href: https://artifacts.apis.io/banksa/conventions/banksa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/banksa-conventions.yml
- group: design
  href: https://artifacts.apis.io/banksa/errors/banksa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/banksa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/banksa/conformance/banksa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/banksa-conformance.yml
- group: design
  href: https://artifacts.apis.io/banksa/lifecycle/banksa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/banksa-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/banksa/lifecycle/banksa-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/banksa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/banksa/data-model/banksa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/banksa-data-model.yml
- group: agent
  href: https://artifacts.apis.io/banksa/mcp/banksa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/banksa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/banksa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/banksa/overlays/banksa-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/banksa-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/banksa/llms/banksa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/banksa-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.banksa.com.au/
- group: other
  title: ''
  type: OpenBanking
  url: https://www.banksa.com.au/online-services/open-banking
- group: docs
  title: ''
  type: APIReference
  url: https://www.banksa.com.au/online-services/open-banking/product-api
- group: design
  title: ''
  type: ErrorMapping
  url: https://www.banksa.com.au/online-services/open-banking/error-mapping
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.banksa.com.au/privacy/privacy-statement
- group: auth
  title: ''
  type: DomainSecurity
  url: https://www.banksa.com.au/security
- group: operate
  title: ''
  type: Support
  url: https://www.banksa.com.au/help
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bank-sa
- group: docs
  title: ''
  type: Documentation
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: other
  href: https://artifacts.apis.io/banksa/privacy/banksa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/banksa-privacy-policy.yml
created: '2026-07-20'
description: BankSA is a South Australian retail and business banking brand operating as a division of Westpac Banking Corporation (ABN 33 007 457 141, AFSL and Australian credit licence 233714). It is not a mutual or independent ADI - it shares the Westpac Group core banking platform alongside sibling brands St.George and Bank of Melbourne. Under Australia's Consumer Data Right (CDR / Open Banking) regime, BankSA exposes a live, public, unauthenticated Product Reference Data (PRD) API conforming to the DSB Consumer Data Standards, hosted at digital-api.banksa.com.au. Consumer and account data sharing beyond product reference data runs on the accredited-data-recipient (ADR) model with OAuth2 / OpenID Connect (FAPI) authorization; BankSA does not publish an open self-service developer portal for third-party integration outside the CDR channel.
finops:
- has_sources: true
  method: derived
  name: BankSA Finops
  primary_unit: terminal
  service_category: ''
  slug: banksa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/banksa.png
layout: provider
modified: '2026-07-21'
name: BankSA
nav: Providers
network: true
overview: 'BankSA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Data Right.


  The BankSA catalog on APIs.io includes 1 Spectral governance ruleset.


  BankSA''s developer surface includes pricing, authentication, API reference, support, documentation, and 24 more developer resources.'
plans:
- name: BankSA Plans Pricing
  plan_count: 5
  slug: banksa-plans-pricing
- name: BankSA Price Estimates
  plan_count: 0
  slug: banksa-price-estimates
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: BankSA API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: banksa-rules
scopes:
- name: BankSA Scopes
  scope_count: 9
  slug: banksa-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.11
      facet: regulatory
      mean: 20.4
      score: 41.1
      weight: 0.15
    base: 42.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.11
  coverage:
    artifact_dirs: 30
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 45.1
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
    score: 41.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/banksa/banksa-2026-07-21T114709.png
security:
- kind: authentication
  name: BankSA Authentication
  slug: banksa-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: BankSA Domain Security
  slug: banksa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BankSA Vulnerability Disclosure
  slug: banksa-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: Browse BankSA public banking products
  slug: banksa-browse-public-products
  url: https://artifacts.apis.io/banksa/skills/banksa-browse-public-products.md
- name: Read a consumer's BankSA account data (CDR)
  slug: banksa-consumer-account-data
  url: https://artifacts.apis.io/banksa/skills/banksa-consumer-account-data.md
slug: banksa
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Data Right
- Consumer Banking
- Australia
- Product Reference Data
website: https://www.banksa.com.au/
---
