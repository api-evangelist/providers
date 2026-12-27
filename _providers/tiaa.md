---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: TIAA Agentic Access
  operation_count: 12
  slug: tiaa-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 2
apis:
- description: The TIAA Gateway is a cloud-based API layer enabling product portability and interoperability across retirement ecosystem partners. It allows banking institutions, financial aggregators, and plan spon
  name: TIAA Gateway API
  slug: tiaa-gateway-api
- description: TIAA Payroll360 enables direct API connections between HR and payroll systems and TIAA's plan administration platform, automating deductions management, employer onboarding, and payroll data integrity
  name: TIAA Payroll360 API
  slug: tiaa-payroll360-api
- baseURL: https://api.tiaa.org/fdx/v6
  baseurl_source: declared
  description: Customer account information and balances
  name: TIAA Accounts API
  slug: tiaa-accounts-api
- baseURL: https://api.tiaa.org/sia/v1
  baseurl_source: contract
  description: Contribution and allocation management
  name: TIAA Contributions API
  slug: tiaa-contributions-api
- baseURL: https://api.tiaa.org/fdx/v6
  baseurl_source: declared
  description: Customer profile and identity
  name: TIAA Customer API
  slug: tiaa-customer-api
- baseURL: https://api.tiaa.org/fdx/v6
  baseurl_source: declared
  description: Investment positions and holdings
  name: TIAA Investments API
  slug: tiaa-investments-api
- baseURL: https://api.tiaa.org/sia/v1
  baseurl_source: contract
  description: Participant account management
  name: TIAA Participants API
  slug: tiaa-participants-api
- baseURL: https://api.tiaa.org/sia/v1
  baseurl_source: contract
  description: Plan configuration and eligibility
  name: TIAA Plans API
  slug: tiaa-plans-api
- baseURL: https://api.tiaa.org/sia/v1
  baseurl_source: contract
  description: Income projections and illustrations
  name: TIAA Projections API
  slug: tiaa-projections-api
- baseURL: https://api.tiaa.org/fdx/v6
  baseurl_source: declared
  description: Tax document and income data
  name: TIAA Tax API
  slug: tiaa-tax-api
- baseURL: https://api.tiaa.org/fdx/v6
  baseurl_source: declared
  description: Account transaction history
  name: TIAA Transactions API
  slug: tiaa-transactions-api
artifact_total: 39
collections:
- collection_type: open
  name: TIAA Financial Data Exchange Accounts API
  slug: open-tiaa-accounts-api
- collection_type: open
  name: TIAA Financial Data Exchange Accounts Contributions API
  slug: open-tiaa-contributions-api
- collection_type: open
  name: TIAA Financial Data Exchange Accounts Customer API
  slug: open-tiaa-customer-api
- collection_type: open
  name: TIAA Financial Data Exchange API
  slug: open-tiaa-fdx
- collection_type: open
  name: TIAA Financial Data Exchange Accounts Investments API
  slug: open-tiaa-investments-api
- collection_type: open
  name: TIAA Financial Data Exchange Accounts Participants API
  slug: open-tiaa-participants-api
- collection_type: open
  name: TIAA Financial Data Exchange Accounts Plans API
  slug: open-tiaa-plans-api
- collection_type: open
  name: TIAA Financial Data Exchange Accounts Projections API
  slug: open-tiaa-projections-api
- collection_type: open
  name: TIAA Secure Income Account API
  slug: open-tiaa-sia
- collection_type: open
  name: TIAA Financial Data Exchange Accounts Tax API
  slug: open-tiaa-tax-api
- collection_type: open
  name: TIAA Financial Data Exchange Accounts Transactions API
  slug: open-tiaa-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/tiaa/capabilities/tiaa-capability-edges.yml
  title: TIAA Business Capability Map
  type: CapabilityMap
  url: capabilities/tiaa-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tiaa/overview
- group: commercial
  href: https://artifacts.apis.io/tiaa/plans/tiaa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiaa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tiaa/rate-limits/tiaa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tiaa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tiaa/finops/tiaa-finops.yml
  title: ''
  type: FinOps
  url: finops/tiaa-finops.yml
- group: agent
  href: https://artifacts.apis.io/tiaa/agentic-access/tiaa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tiaa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tiaa/security/tiaa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiaa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tiaa/authentication/tiaa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiaa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tiaa/scopes/tiaa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tiaa-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.tiaa.org
- group: company
  title: ''
  type: Website
  url: https://www.tiaa.org
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tiaa.org/public/fdx
- group: company
  title: ''
  type: Blog
  url: https://www.tiaa.org/public/learn
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tiaa
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tiaa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiaa.org/public/pdf/t/privacy_notice.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiaa.org/public/pdf/t/tiaa_website_terms_of_use.pdf
- group: design
  href: https://artifacts.apis.io/tiaa/json-ld/tiaa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tiaa-context.jsonld
- group: docs
  href: https://artifacts.apis.io/tiaa/json-schema/tiaa-account-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tiaa-account-schema.json
- group: docs
  href: https://artifacts.apis.io/tiaa/json-schema/tiaa-participant-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tiaa-participant-schema.json
created: '2024'
description: TIAA (Teachers Insurance and Annuity Association of America) is a leading provider of financial services in the academic, research, medical, cultural, and government fields. Originally founded to provide retirement security for educators, TIAA now offers retirement services, insurance, brokerage, and investment management products to individuals and institutions. TIAA operates a developer portal at developer.tiaa.org exposing APIs for financial data aggregation (FDX standard), secure income account management, and gateway integrations enabling plan portability and fintech connectivity.
examples:
- key_count: 2
  name: TIAA Fdx List Accounts Example
  slug: tiaa-fdx-list-accounts-example
- key_count: 2
  name: TIAA Fdx List Transactions Example
  slug: tiaa-fdx-list-transactions-example
- key_count: 2
  name: TIAA Sia Enroll Participant Example
  slug: tiaa-sia-enroll-participant-example
- key_count: 2
  name: TIAA Sia Get Income Projection Example
  slug: tiaa-sia-get-income-projection-example
finops:
- has_sources: true
  method: generated
  name: TIAA Finops
  primary_unit: ''
  service_category: Financial Services
  slug: tiaa-finops
  template: false
image: https://www.tiaa.org/content/dam/prod/tiaa/images/tiaa-logo.svg
json_schemas:
- name: TIAA Account
  property_count: 8
  slug: tiaa-account
- name: TIAA SIA Participant
  property_count: 9
  slug: tiaa-participant
json_structures:
- name: TIAA Account Structure
  property_count: 0
  slug: tiaa-account-structure
jsonld:
- class_count: 16
  name: Tiaa Context
  property_count: 15
  slug: tiaa-context
layout: provider
modified: '2026-05-19'
name: TIAA
nav: Providers
network: true
overview: 'TIAA publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, Contributions API, Customer API, and 8 more. Tagged areas include Finance, Financial Data, Fintech, Insurance, and Investment Management.


  The TIAA catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TIAA''s developer surface includes authentication, developer portal, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: TIAA Plans Pricing
  plan_count: 1
  slug: tiaa-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: TIAA Rate Limits
  slug: tiaa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TIAA — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tiaa-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: TIAA API Rules
  rule_count: 13
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 6
  slug: tiaa-rules
scopes:
- name: TIAA Scopes
  scope_count: 8
  slug: tiaa-scopes
  summary_line: 8 scopes · authorizationCode/clientCredentials
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 16.6
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.55
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 61.3
    developer_ergonomics: 22.1
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tiaa/tiaa-2026-06-20T195329.png
security:
- kind: authentication
  name: TIAA Authentication
  slug: tiaa-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: TIAA Domain Security
  slug: tiaa-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tiaa
tags:
- Finance
- Financial Data
- Fintech
- Insurance
- Investment Management
- Retirement
- Wealth Management
- Fortune 100
website: https://www.tiaa.org
---
