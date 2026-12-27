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
- baseURL: https://api.auswidebank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Auswide Bank Banking Account Balances API
  slug: auswide-bank-banking-account-balances-api
- baseURL: https://api.auswidebank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Auswide Bank Banking Account Direct Debits API
  slug: auswide-bank-banking-account-direct-debits-api
- baseURL: https://api.auswidebank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Auswide Bank Banking Account Scheduled Payments API
  slug: auswide-bank-banking-account-scheduled-payments-api
- baseURL: https://api.auswidebank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Auswide Bank Banking Account Transactions API
  slug: auswide-bank-banking-account-transactions-api
- baseURL: https://api.auswidebank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Account endpoints
  name: Auswide Bank Banking Accounts API
  slug: auswide-bank-banking-accounts-api
- baseURL: https://api.auswidebank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Auswide Bank Banking Payees API
  slug: auswide-bank-banking-payees-api
- baseURL: https://api.auswidebank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Product endpoints
  name: Auswide Bank Banking Products API
  slug: auswide-bank-banking-products-api
artifact_total: 19
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-auswide-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-auswide-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-auswide-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-auswide-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-auswide-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-auswide-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-auswide-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/auswide-bank/capabilities/auswide-bank-capability-edges.yml
  title: Auswide Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/auswide-bank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/auswide-bank/security/auswide-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auswide-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/auswide-bank/authentication/auswide-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/auswide-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/auswide-bank/scopes/auswide-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/auswide-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/auswide-bank/conformance/auswide-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/auswide-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/auswide-bank/errors/auswide-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/auswide-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/auswide-bank/lifecycle/auswide-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/auswide-bank-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/auswide-bank/lifecycle/auswide-bank-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/auswide-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/auswide-bank/conventions/auswide-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/auswide-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/auswide-bank/data-model/auswide-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/auswide-bank-data-model.yml
- group: other
  href: https://artifacts.apis.io/auswide-bank/overlays/auswide-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/auswide-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/auswide-bank/llms/auswide-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auswide-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/auswide-bank/mcp/auswide-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/auswide-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/auswide-bank/skills/auswide-bank-product-lookup.md
  title: ''
  type: AgentSkill
  url: skills/auswide-bank-product-lookup.md
- group: company
  title: ''
  type: Website
  url: https://www.auswidebank.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.auswidebank.com.au/help/banking-support/open-banking/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/auswide-bank-ltd/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auswidebank.com.au/about/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.auswidebank.com.au/about/website-terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.auswidebank.com.au/about/contact-us/
- group: commercial
  href: https://artifacts.apis.io/auswide-bank/terms/auswide-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auswide-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auswide-bank/eligibility/auswide-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auswide-bank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/auswide-bank/data-license/auswide-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/auswide-bank-data-license.yml
created: '2026-07-20'
description: Auswide Bank Ltd is an Australian authorised deposit-taking institution (ADI) headquartered in Bundaberg, Queensland, offering home loans, savings and transaction accounts, term deposits, credit cards, and personal and business banking. Formerly Wide Bay Australia and previously ASX-listed (ABA), Auswide is now a division of MyState Bank Limited, a wholly owned subsidiary of the ASX-listed MyState Limited (ASX MYS) following the 2025 merger. As an active CDR data holder under Australia's Consumer Data Right (Open Banking), Auswide exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the DSB Consumer Data Standards, alongside the accredited-data-recipient consumer data sharing channels required of every Australian bank.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/auswide-bank.png
layout: provider
modified: '2026-07-21'
name: Auswide Bank
nav: Providers
network: true
overview: 'Auswide Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Auswide Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Auswide Bank''s developer surface includes authentication, documentation, support, and 20 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Auswide Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: auswide-bank-rules
scopes:
- name: Auswide Bank Scopes
  scope_count: 5
  slug: auswide-bank-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 20.4
      score: 34.6
      weight: 0.15
    base: 40.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.23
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
    contract_governance: 18.2
    contract_quality: 49.5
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
  previous_composite: 42.2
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
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/auswide-bank/auswide-bank-2026-07-21T114702.png
security:
- kind: authentication
  name: Auswide Bank Authentication
  slug: auswide-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: Auswide Bank Domain Security
  slug: auswide-bank-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 1
skills:
- name: Look up Auswide Bank banking products
  slug: auswide-bank-product-lookup
  url: https://artifacts.apis.io/auswide-bank/skills/auswide-bank-product-lookup.md
slug: auswide-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Product Reference Data
- ADI
website: https://www.auswidebank.com.au/
---
