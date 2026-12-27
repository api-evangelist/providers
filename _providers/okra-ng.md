---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Okra Agentic Access
  operation_count: 39
  slug: okra-ng-agentic-access
  summary_line: 39 operations · 11 acting
api_count: 6
apis:
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: Linked bank accounts.
  name: Okra Accounts API
  slug: okra-ng-accounts-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: Account authentication records and Link.
  name: Okra Auth API
  slug: okra-ng-auth-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: Account balances.
  name: Okra Balance API
  slug: okra-ng-balance-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: KYC identity on file with the bank.
  name: Okra Identity API
  slug: okra-ng-identity-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: Income verification.
  name: Okra Income API
  slug: okra-ng-income-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: Bank-to-bank payments.
  name: Okra Payments API
  slug: okra-ng-payments-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: Transaction history and spending patterns.
  name: Okra Transactions API
  slug: okra-ng-transactions-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: Callback management.
  name: Okra Webhooks API
  slug: okra-ng-webhooks-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: Reference list of connectable banks.
  name: Okra Banks API
  slug: okra-ng-banks-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: End-user (customer) management.
  name: Okra Customers API
  slug: okra-ng-customers-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: Scheduled financial reports.
  name: Okra Reports API
  slug: okra-ng-reports-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: Nigerian KYC checks (BVN, NUBAN, TIN, RC).
  name: Okra Verification API
  slug: okra-ng-verification-api
- baseURL: https://api.okra.ng/v2
  baseurl_source: declared
  description: Billing wallet used to fund API usage.
  name: Okra Wallet API
  slug: okra-ng-wallet-api
artifact_total: 30
collections:
- collection_type: open
  name: Okra API (Historical)
  slug: open-okra-africa
- collection_type: open
  name: Okra Accounts API
  slug: open-okra-ng-accounts-api
- collection_type: open
  name: Okra Accounts Auth API
  slug: open-okra-ng-auth-api
- collection_type: open
  name: Okra Accounts Balance API
  slug: open-okra-ng-balance-api
- collection_type: open
  name: Okra Accounts Identity API
  slug: open-okra-ng-identity-api
- collection_type: open
  name: Okra Accounts Income API
  slug: open-okra-ng-income-api
- collection_type: open
  name: Okra Accounts Payments API
  slug: open-okra-ng-payments-api
- collection_type: open
  name: Okra Accounts Transactions API
  slug: open-okra-ng-transactions-api
- collection_type: open
  name: Okra Accounts Webhooks API
  slug: open-okra-ng-webhooks-api
- collection_type: open
  name: Okra API
  slug: open-okra-ng
common:
- group: other
  href: https://artifacts.apis.io/okra-ng/capabilities/okra-ng-capability-edges.yml
  title: Okra Business Capability Map
  type: CapabilityMap
  url: capabilities/okra-ng-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/okra-ng/agentic-access/okra-ng-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/okra-ng-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/okra-ng/security/okra-ng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okra-ng-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/okra-ng/authentication/okra-ng-authentication.yml
  title: ''
  type: Authentication
  url: authentication/okra-ng-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/okraHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/okra-technologies
- group: company
  title: ''
  type: Website
  url: https://okra.ng/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.okra.ng/
- group: commercial
  href: https://artifacts.apis.io/okra-ng/plans/okra-ng-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/okra-ng-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/okra-ng/rate-limits/okra-ng-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/okra-ng-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/okra-ng/finops/okra-ng-finops.yml
  title: ''
  type: FinOps
  url: finops/okra-ng-finops.yml
created: '2026-06-21'
description: Okra was an African open-finance / open-banking infrastructure company based in Lagos, Nigeria. Its REST API connected applications to Nigerian bank accounts to retrieve authentication details, balances, transactions, identity, and income data, and to initiate bank-to-bank payments, with a Link widget and webhooks. Okra wound down operations in May 2025; this catalog documents the API as it was publicly published.
finops:
- has_sources: true
  method: generated
  name: Okra Finops
  primary_unit: ''
  service_category: Financial Services
  slug: okra-ng-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/okra-ng.png
layout: provider
modified: '2026-06-21'
name: Okra
nav: Providers
network: true
overview: 'Okra publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Auth API, Balance API, and 10 more. Tagged areas include Open Banking, Open Finance, Fintech, Africa, and Nigeria.


  The Okra catalog on APIs.io includes 1 Spectral governance ruleset.


  Okra''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Okra Plans Pricing
  plan_count: 3
  slug: okra-ng-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Okra Rate Limits
  slug: okra-ng-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Okra API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: okra-ng-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/okra-ng/okra-ng-2026-10-11T111834.png
security:
- kind: authentication
  name: Okra Authentication
  slug: okra-ng-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Okra Domain Security
  slug: okra-ng-domain-security
  summary_line: TLSv1.3 · HSTS
slug: okra-ng
tags:
- Open Banking
- Open Finance
- Fintech
- Africa
- Nigeria
- Financial Data
- Defunct
website: https://okra.ng/
---
