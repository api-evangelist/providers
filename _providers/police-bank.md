---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  name: Police Bank Agentic Access
  operation_count: 19
  slug: police-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://public.cdr.prd.policebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Police Bank Banking Account Balances API
  slug: police-bank-banking-account-balances-api
- baseURL: https://public.cdr.prd.policebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Police Bank Banking Account Direct Debits API
  slug: police-bank-banking-account-direct-debits-api
- baseURL: https://public.cdr.prd.policebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Police Bank Banking Account Scheduled Payments API
  slug: police-bank-banking-account-scheduled-payments-api
- baseURL: https://public.cdr.prd.policebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Police Bank Banking Account Transactions API
  slug: police-bank-banking-account-transactions-api
- baseURL: https://public.cdr.prd.policebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Police Bank Banking Accounts API
  slug: police-bank-banking-accounts-api
- baseURL: https://public.cdr.prd.policebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Police Bank Banking Payees API
  slug: police-bank-banking-payees-api
- baseURL: https://public.cdr.prd.policebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Police Bank Banking Products API
  slug: police-bank-banking-products-api
artifact_total: 20
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-police-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-police-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-police-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-police-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-police-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-police-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-police-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/police-bank/capabilities/police-bank-capability-edges.yml
  title: Police Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/police-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/police-bank/agentic-access/police-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/police-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/police-bank/security/police-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/police-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.policebank.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.policebank.com.au/open-banking
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.policebank.com.au/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.policebank.com.au/contact-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://product.api.policebank.com.au/
- group: auth
  href: https://artifacts.apis.io/police-bank/authentication/police-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/police-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/police-bank/scopes/police-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/police-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/police-bank/errors/police-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/police-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/police-bank/conventions/police-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/police-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/police-bank/conformance/police-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/police-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/police-bank/lifecycle/police-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/police-bank-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/police-bank/mcp/police-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/police-bank-mcp.yml
- group: design
  href: https://artifacts.apis.io/police-bank/data-model/police-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/police-bank-data-model.yml
- group: other
  href: https://artifacts.apis.io/police-bank/overlays/police-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/police-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/police-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/police-bank/llms/police-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/police-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/police-bank/privacy/police-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/police-bank-privacy-policy.yml
created: '2026-07-20'
description: Police Bank is a mutual, member-owned Australian bank (ABN 95 087 650 799, ACN 087 650 799, AFSL / Australian Credit Licence No. 240018) founded to serve the New South Wales police community and their families and now open to the wider public. As an Authorised Deposit-taking Institution it participates in Australia's Consumer Data Right (Open Banking) regime as an active data holder - it publishes an unauthenticated Product Reference Data (PRD) API conforming to the Consumer Data Standards, and lets members share their banking data with ACCC-accredited data recipients. Police Bank states it is in the process of gaining ACCC accreditation to also receive data as an Accredited Data Recipient.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/police-bank.png
layout: provider
modified: '2026-07-21'
name: Police Bank
nav: Providers
network: true
overview: 'Police Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Police Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Police Bank''s developer surface includes documentation, support, authentication, and 17 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Police Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: police-bank-rules
scopes:
- name: Police Bank Scopes
  scope_count: 5
  slug: police-bank-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 20.4
      score: 23.0
      weight: 0.15
    base: 28.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.01
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.7
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 29.0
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
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/police-bank/police-bank-2026-07-21T114745.png
security:
- kind: authentication
  name: Police Bank Authentication
  slug: police-bank-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Police Bank Domain Security
  slug: police-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Look up Police Bank banking products (CDR PRD)
  slug: police-bank-lookup-banking-products
  url: https://artifacts.apis.io/police-bank/skills/police-bank-lookup-banking-products.md
slug: police-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Mutual Bank
- Product Reference Data
website: https://www.policebank.com.au/
---
