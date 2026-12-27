---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  score: 31.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://public.cdr.mystate.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: MyState Bank Banking Account Balances API
  slug: mystate-bank-banking-account-balances-api
- baseURL: https://public.cdr.mystate.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: MyState Bank Banking Account Direct Debits API
  slug: mystate-bank-banking-account-direct-debits-api
- baseURL: https://public.cdr.mystate.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: MyState Bank Banking Account Scheduled Payments API
  slug: mystate-bank-banking-account-scheduled-payments-api
- baseURL: https://public.cdr.mystate.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: MyState Bank Banking Account Transactions API
  slug: mystate-bank-banking-account-transactions-api
- baseURL: https://public.cdr.mystate.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: MyState Bank Banking Accounts API
  slug: mystate-bank-banking-accounts-api
- baseURL: https://public.cdr.mystate.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: MyState Bank Banking Payees API
  slug: mystate-bank-banking-payees-api
- baseURL: https://public.cdr.mystate.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: MyState Bank Banking Products API
  slug: mystate-bank-banking-products-api
artifact_total: 19
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-mystate-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-mystate-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-mystate-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-mystate-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-mystate-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-mystate-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-mystate-bank-banking-products-api
- collection_type: open
  name: CDR Banking Banking Account Balances Products API
  slug: open-mystate-bank-products-api
common:
- group: other
  href: https://artifacts.apis.io/mystate-bank/capabilities/mystate-bank-capability-edges.yml
  title: MyState Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/mystate-bank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/mystate-bank/security/mystate-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mystate-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mystate.com.au/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mystate-limited
- group: company
  title: ''
  type: InvestorRelations
  url: https://mystatelimited.com.au/
- group: docs
  title: ''
  type: ProductReferenceData
  url: https://public.cdr.mystate.com.au/cds-au/v1/banking/products
- group: other
  title: ''
  type: Standards
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: operate
  title: ''
  type: Support
  url: https://mystate.com.au/help-centre/open-banking-help/
- group: docs
  title: ''
  type: Documentation
  url: https://mystate.com.au/help-centre/open-banking-help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mystate.com.au/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mystate.com.au/legal/
- group: design
  href: https://artifacts.apis.io/mystate-bank/conventions/mystate-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mystate-bank-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mystate-bank/authentication/mystate-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mystate-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/mystate-bank/errors/mystate-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mystate-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mystate-bank/conformance/mystate-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mystate-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/mystate-bank/lifecycle/mystate-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mystate-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/mystate-bank/data-model/mystate-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mystate-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/mystate-bank/mcp/mystate-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mystate-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mystate-bank/llms/mystate-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mystate-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/mystate-bank/overlays/mystate-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mystate-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mystate-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/mystate-bank/privacy/mystate-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mystate-bank-privacy-policy.yml
created: '2026-07-20'
description: MyState Bank is an Australian retail bank headquartered in Hobart, Tasmania, and the principal banking brand of ASX-listed MyState Limited (ASX:MYS). It traces its origins to a Tasmanian credit union serving teachers, police and nurses, formed its current group in the 2009 merger of Tasmanian Perpetual Trustees and MyState Financial, was authorised to use the MyState Bank name in 2014, and in February 2025 completed a merger with Queensland regional lender Auswide Bank to create one of Australia's larger regional banking groups. As an authorised deposit-taking institution (ADI) it is a regulated data holder under the Australian Consumer Data Right (CDR / Open Banking) and exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the Consumer Data Standards (CDS). Consumer data sharing beyond PRD is protected under the CDR's accredited-data-recipient model.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mystate-bank.png
layout: provider
modified: '2026-07-21'
name: MyState Bank
nav: Providers
network: true
overview: 'MyState Bank publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Data Right.


  The MyState Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  MyState Bank''s developer surface includes support, documentation, authentication, and 20 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: MyState Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: mystate-bank-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.8
      facet: regulatory
      mean: 20.4
      score: 25.7
      weight: 0.15
    base: 38.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.5
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 39.6
  provenance:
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
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mystate-bank/mystate-bank-2026-07-21T130910.png
security:
- kind: authentication
  name: MyState Bank Authentication
  slug: mystate-bank-authentication
  summary_line: none/oauth2/mutualTLS · 3 schemes
- kind: domain-security
  name: MyState Bank Domain Security
  slug: mystate-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Compare MyState Bank banking products
  slug: mystate-bank-compare-products
  url: https://artifacts.apis.io/mystate-bank/skills/mystate-bank-compare-products.md
slug: mystate-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Data Right
- Consumer Banking
- Australia
- Product Reference Data
website: https://www.mystate.com.au/
---
