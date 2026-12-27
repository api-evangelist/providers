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
    dry_run_mode: na
    dynamic_client_registration: true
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
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Suncorp Bank Agentic Access
  operation_count: 19
  slug: suncorp-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- description: Suncorp Bank's merchant payment gateway, a Suncorp-branded instance of Mastercard Payment Gateway Services (MPGS). It offers merchants a REST/JSON (and NVP) API plus hosted checkout, hosted batch, and
  name: Suncorp Bank Gateway (Mastercard) Payments API
  slug: suncorp-bank-gateway-payments-api
- baseURL: https://id-ob.suncorpbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Suncorp Bank Banking Account Balances API
  slug: suncorp-bank-banking-account-balances-api
- baseURL: https://id-ob.suncorpbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Suncorp Bank Banking Account Direct Debits API
  slug: suncorp-bank-banking-account-direct-debits-api
- baseURL: https://id-ob.suncorpbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Suncorp Bank Banking Account Scheduled Payments API
  slug: suncorp-bank-banking-account-scheduled-payments-api
- baseURL: https://id-ob.suncorpbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Suncorp Bank Banking Account Transactions API
  slug: suncorp-bank-banking-account-transactions-api
- baseURL: https://id-ob.suncorpbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Suncorp Bank Banking Accounts API
  slug: suncorp-bank-banking-accounts-api
- baseURL: https://id-ob.suncorpbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Suncorp Bank Banking Payees API
  slug: suncorp-bank-banking-payees-api
- baseURL: https://id-ob.suncorpbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Suncorp Bank Banking Products API
  slug: suncorp-bank-banking-products-api
artifact_total: 21
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-suncorp-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-suncorp-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-suncorp-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-suncorp-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-suncorp-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-suncorp-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-suncorp-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/suncorp-bank/capabilities/suncorp-bank-capability-edges.yml
  title: Suncorp Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/suncorp-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/suncorp-bank/agentic-access/suncorp-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/suncorp-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/suncorp-bank/security/suncorp-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suncorp-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/suncorp-bank/authentication/suncorp-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/suncorp-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/suncorp-bank/scopes/suncorp-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/suncorp-bank-scopes.yml
- group: agent
  href: https://artifacts.apis.io/suncorp-bank/well-known/suncorp-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suncorp-bank-well-known.yml
- group: design
  href: https://artifacts.apis.io/suncorp-bank/conformance/suncorp-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suncorp-bank-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cdr.gov.au/find-a-provider
- group: design
  href: https://artifacts.apis.io/suncorp-bank/errors/suncorp-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/suncorp-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/suncorp-bank/lifecycle/suncorp-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/suncorp-bank-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cdr.gov.au/performance
- group: operate
  title: ''
  type: Deprecation
  url: https://www.suncorpbank.com.au/variation
- group: design
  href: https://artifacts.apis.io/suncorp-bank/conventions/suncorp-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/suncorp-bank-conventions.yml
- group: agent
  href: https://artifacts.apis.io/suncorp-bank/mcp/suncorp-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/suncorp-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/suncorp-bank/llms/suncorp-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suncorp-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/suncorp-bank/overlays/suncorp-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/suncorp-bank-cds-banking-products-overlay.yaml
- group: design
  href: https://artifacts.apis.io/suncorp-bank/data-model/suncorp-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suncorp-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/suncorp-bank/skills/suncorp-bank-product-reference-data.md
  title: ''
  type: AgentSkill
  url: skills/suncorp-bank-product-reference-data.md
- group: company
  title: ''
  type: Website
  url: https://www.suncorpbank.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.suncorpbank.com.au/help-support/open-banking.html
- group: docs
  title: ''
  type: Documentation
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/suncorp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/suncorp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.suncorpbank.com.au/about-us/legal/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.suncorpbank.com.au/about-us/legal.html
- group: operate
  title: ''
  type: Support
  url: https://www.suncorpbank.com.au/help-support/open-banking.html
created: '2026-07-20'
description: Suncorp Bank is an Australian retail and business bank headquartered in Brisbane, Queensland, offering transaction and savings accounts, home and personal lending, credit cards, and business banking. Formerly the banking arm of Suncorp Group, it was acquired by Australia and New Zealand Banking Group (ANZ) on 31 July 2024 and now operates as a division of ANZ while retaining the Suncorp Bank brand under a multi-year transition. As an authorised deposit-taking institution (ADI) it is a data holder under Australia's Consumer Data Right (CDR / Open Banking) and exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the Consumer Data Standards, powered by the Frollo PRD portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/suncorp-bank.png
layout: provider
modified: '2026-07-21'
name: Suncorp Bank
nav: Providers
network: true
overview: 'Suncorp Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 5 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Suncorp Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Suncorp Bank''s developer surface includes authentication, documentation, support, and 23 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Suncorp Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: suncorp-bank-rules
scopes:
- name: Suncorp Bank Scopes
  scope_count: 10
  slug: suncorp-bank-scopes
  summary_line: 10 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 20.4
      score: 36.0
      weight: 0.15
    base: 43.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.75
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 41.3
    contract_governance: 31.8
    contract_quality: 51.3
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 45.8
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
    score: 36.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/suncorp-bank/suncorp-bank-2026-07-21T114752.png
security:
- kind: authentication
  name: Suncorp Bank Authentication
  slug: suncorp-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 2 schemes
- kind: domain-security
  name: Suncorp Bank Domain Security
  slug: suncorp-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Look up Suncorp Bank products (CDR PRD)
  slug: suncorp-bank-product-reference-data
  url: https://artifacts.apis.io/suncorp-bank/skills/suncorp-bank-product-reference-data.md
slug: suncorp-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Product Reference Data
- Consumer Data Right
website: https://www.suncorpbank.com.au/
---
