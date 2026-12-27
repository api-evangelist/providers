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
- baseURL: https://public.cdr-api.86400.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: ubank Banking Account Balances API
  slug: ubank-banking-account-balances-api
- baseURL: https://public.cdr-api.86400.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: ubank Banking Account Direct Debits API
  slug: ubank-banking-account-direct-debits-api
- baseURL: https://public.cdr-api.86400.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: ubank Banking Account Scheduled Payments API
  slug: ubank-banking-account-scheduled-payments-api
- baseURL: https://public.cdr-api.86400.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: ubank Banking Account Transactions API
  slug: ubank-banking-account-transactions-api
- baseURL: https://public.cdr-api.86400.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account endpoints
  name: ubank Banking Accounts API
  slug: ubank-banking-accounts-api
- baseURL: https://public.cdr-api.86400.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Payee endpoints
  name: ubank Banking Payees API
  slug: ubank-banking-payees-api
- baseURL: https://public.cdr-api.86400.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Product endpoints
  name: ubank Banking Products API
  slug: ubank-banking-products-api
artifact_total: 19
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-ubank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-ubank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-ubank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-ubank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-ubank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-ubank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-ubank-banking-products-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ubank.com.au/newsroom
- group: other
  href: https://artifacts.apis.io/ubank/capabilities/ubank-capability-edges.yml
  title: ubank Business Capability Map
  type: CapabilityMap
  url: capabilities/ubank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/ubank/security/ubank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ubank/authentication/ubank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ubank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ubank/scopes/ubank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ubank-scopes.yml
- group: design
  href: https://artifacts.apis.io/ubank/conventions/ubank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ubank-conventions.yml
- group: design
  href: https://artifacts.apis.io/ubank/errors/ubank-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ubank-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ubank/lifecycle/ubank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ubank-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ubank.com.au/
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/ubank/conformance/ubank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ubank-conformance.yml
- group: design
  href: https://artifacts.apis.io/ubank/data-model/ubank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ubank-data-model.yml
- group: other
  href: https://artifacts.apis.io/ubank/overlays/ubank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ubank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ubank/mcp/ubank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ubank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ubank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ubank/llms/ubank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubank-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.ubank.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ubank.com.au/cdr/apis
- group: operate
  title: ''
  type: Support
  url: https://www.ubank.com.au/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ubank.com.au/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ubank
- group: other
  href: https://artifacts.apis.io/ubank/privacy/ubank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ubank-privacy-policy.yml
created: '2026-07-20'
description: ubank is an Australian digital-only bank offering savings accounts and home loans online and over the phone. Launched in 2008 as the online banking brand of National Australia Bank (NAB), ubank operates under NAB's authorised deposit-taking institution (ADI) licence and is registered in the Consumer Data Right (CDR) ecosystem as the "UBank" data holder brand under NAB (ABN 12 004 044 937). After NAB acquired neobank 86 400 in 2021, its customers and technology were migrated onto the 86 400 platform, which is why ubank's public CDR API surface is hosted at public.cdr-api.86400.com.au. As a CDR data holder, ubank exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the Consumer Data Standards, while authenticated consumer banking data is shared only with accredited data recipients under the CDR's OAuth2/OIDC (FAPI) authorization model.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ubank.png
layout: provider
modified: '2026-10-06'
name: ubank
nav: Providers
network: true
overview: 'ubank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Banking, Open Banking, and CDR.


  The ubank catalog on APIs.io includes 1 Spectral governance ruleset.


  ubank''s developer surface includes engineering blog, authentication, documentation, support, and 18 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: ubank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: ubank-rules
scopes:
- name: ubank Scopes
  scope_count: 9
  slug: ubank-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 20.4
      score: 26.6
      weight: 0.15
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.13
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.1
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 38.1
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
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ubank/ubank-2026-07-21T114753.png
security:
- kind: authentication
  name: ubank Authentication
  slug: ubank-authentication
  summary_line: none/oauth2/openIdConnect · 0 schemes
- kind: domain-security
  name: ubank Domain Security
  slug: ubank-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Look up ubank banking products
  slug: ubank-lookup-products
  url: https://artifacts.apis.io/ubank/skills/ubank-lookup-products.md
slug: ubank
tags:
- Finance
- Banks
- Banking
- Open Banking
- CDR
- Consumer Data Right
- Product Reference Data
- Digital Bank
- Consumer Banking
- Australia
website: https://www.ubank.com.au/
---
