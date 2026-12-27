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
  name: Hume Bank Agentic Access
  operation_count: 19
  slug: hume-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://ibankob.humebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Hume Bank Banking Account Balances API
  slug: hume-bank-banking-account-balances-api
- baseURL: https://ibankob.humebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Hume Bank Banking Account Direct Debits API
  slug: hume-bank-banking-account-direct-debits-api
- baseURL: https://ibankob.humebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Hume Bank Banking Account Scheduled Payments API
  slug: hume-bank-banking-account-scheduled-payments-api
- baseURL: https://ibankob.humebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Hume Bank Banking Account Transactions API
  slug: hume-bank-banking-account-transactions-api
- baseURL: https://ibankob.humebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Hume Bank Banking Accounts API
  slug: hume-bank-banking-accounts-api
- baseURL: https://ibankob.humebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Hume Bank Banking Payees API
  slug: hume-bank-banking-payees-api
- baseURL: https://ibankob.humebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Hume Bank Banking Products API
  slug: hume-bank-banking-products-api
artifact_total: 21
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-hume-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-hume-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-hume-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-hume-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-hume-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-hume-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-hume-bank-banking-products-api
common:
- group: commercial
  href: https://artifacts.apis.io/hume-bank/plans/hume-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hume-bank-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hume-bank/capabilities/hume-bank-capability-edges.yml
  title: Hume Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/hume-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hume-bank/agentic-access/hume-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hume-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hume-bank/security/hume-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hume-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hume-bank/authentication/hume-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hume-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/hume-bank/conventions/hume-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hume-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/hume-bank/conformance/hume-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hume-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/hume-bank/errors/hume-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hume-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hume-bank/data-model/hume-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hume-bank-data-model.yml
- group: design
  href: https://artifacts.apis.io/hume-bank/lifecycle/hume-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hume-bank-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/hume-bank/mcp/hume-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hume-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hume-bank/llms/hume-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hume-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/hume-bank/overlays/hume-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hume-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hume-bank/skills/hume-bank-product-lookup.md
  title: ''
  type: AgentSkill
  url: skills/hume-bank-product-lookup.md
- group: company
  title: ''
  type: Website
  url: https://www.humebank.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.humebank.com.au/tools-help/open-banking/
- group: docs
  title: ''
  type: Documentation
  url: https://www.humebank.com.au/tools-help/open-banking/
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#consumer-data-standards-banking-apis
- group: commercial
  title: ''
  type: Pricing
  url: https://www.humebank.com.au/interest-rates/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.humebank.com.au/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.humebank.com.au/terms-of-use/
- group: start
  title: ''
  type: Login
  url: https://ibank.humebank.com.au/
- group: operate
  title: ''
  type: Support
  url: https://www.humebank.com.au/tools-help/get-in-touch/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/humebank
- group: commercial
  href: https://artifacts.apis.io/hume-bank/terms/hume-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hume-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hume-bank/privacy/hume-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hume-bank-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/hume-bank/data-license/hume-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hume-bank-data-license.yml
created: '2026-07-20'
description: Hume Bank is a customer-owned (mutual) Australian bank headquartered in Albury, New South Wales. Founded in 1955 as the Hume Co-operative Building & Investment Society, it became Hume Building Society and then Hume Bank on 1 July 2014, serving roughly 65,000 customers with around A$1.70 billion in assets. As an authorised deposit-taking institution (ADI) it participates in Australia's Consumer Data Right (CDR / Open Banking) regime, exposing a public, unauthenticated Product Reference Data (PRD) API built to the Consumer Data Standards for its retail and business deposit and credit card products, alongside the accredited-data-recipient consent flows required of a CDR data holder.
finops:
- has_sources: true
  method: derived
  name: Hume Bank Finops
  primary_unit: interest rate p.a
  service_category: ''
  slug: hume-bank-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hume-bank.png
layout: provider
modified: '2026-07-22'
name: Hume Bank
nav: Providers
network: true
overview: 'Hume Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Hume Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Hume Bank''s developer surface includes authentication, documentation, API reference, pricing, support, and 22 more developer resources.'
plans:
- name: Hume Bank Plans Pricing
  plan_count: 9
  slug: hume-bank-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Hume Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: hume-bank-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 20.4
      score: 23.0
      weight: 0.15
    base: 46.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.73
  coverage:
    artifact_dirs: 30
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 46.7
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
      standard: cdr-banking
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/hume-bank/hume-bank-2026-07-21T114727.png
security:
- kind: authentication
  name: Hume Bank Authentication
  slug: hume-bank-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Hume Bank Domain Security
  slug: hume-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Hume Bank product lookup
  slug: hume-bank-product-lookup
  url: https://artifacts.apis.io/hume-bank/skills/hume-bank-product-lookup.md
slug: hume-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Mutual
- Product Reference Data
website: https://www.humebank.com.au/
---
