---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Papaya Global Agentic Access
  operation_count: 32
  slug: papaya-global-agentic-access
  summary_line: 32 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.papayaglobal.com/api/v1
  baseurl_source: declared
  description: Obtain access tokens for API authentication
  name: Papaya Global Authentication API
  slug: papaya-global-authentication-api
- baseURL: https://api.papayaglobal.com/api/v1
  baseurl_source: declared
  description: Manage payment recipients including individuals and organizations
  name: Papaya Global Beneficiaries API
  slug: papaya-global-beneficiaries-api
- baseURL: https://api.papayaglobal.com/api/v1
  baseurl_source: declared
  description: Manage payment groups to consolidate payment requests
  name: Papaya Global Groups API
  slug: papaya-global-groups-api
- baseURL: https://api.papayaglobal.com/api/v1
  baseurl_source: declared
  description: Manage payment instructions and execution
  name: Papaya Global Payments API
  slug: papaya-global-payments-api
- baseURL: https://api.papayaglobal.com/api/v1
  baseurl_source: declared
  description: Manage organizational wallets for payment funding
  name: Papaya Global Wallets API
  slug: papaya-global-wallets-api
artifact_total: 24
collections:
- collection_type: open
  name: Papaya Global Workforce Payments Authentication API
  slug: open-papaya-global-authentication-api
- collection_type: open
  name: Papaya Global Workforce Payments Authentication Beneficiaries API
  slug: open-papaya-global-beneficiaries-api
- collection_type: open
  name: Papaya Global Workforce Payments Authentication Groups API
  slug: open-papaya-global-groups-api
- collection_type: open
  name: Papaya Global Workforce Authentication Payments API
  slug: open-papaya-global-payments-api
- collection_type: open
  name: Papaya Global Workforce Payments Authentication Wallets API
  slug: open-papaya-global-wallets-api
common:
- group: other
  href: https://artifacts.apis.io/papaya-global/capabilities/papaya-global-capability-edges.yml
  title: Papaya Global Business Capability Map
  type: CapabilityMap
  url: capabilities/papaya-global-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/papaya-global/agentic-access/papaya-global-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/papaya-global-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/papaya-global/security/papaya-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/papaya-global-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/papaya-global/authentication/papaya-global-authentication.yml
  title: ''
  type: Authentication
  url: authentication/papaya-global-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.papayaglobal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.papayaglobal.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/papayaglobal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/papaya-global
- group: company
  title: ''
  type: Blog
  url: https://www.papayaglobal.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.papayaglobal.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.saashub.com/papaya-global-status
- group: other
  title: ''
  type: X
  url: https://twitter.com/Papaya_Global
- group: commercial
  href: https://artifacts.apis.io/papaya-global/plans/papaya-global-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/papaya-global-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/papaya-global/rate-limits/papaya-global-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/papaya-global-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/papaya-global/finops/papaya-global-finops.yml
  title: ''
  type: FinOps
  url: finops/papaya-global-finops.yml
created: '2026-06-13'
description: Global payroll and workforce management platform with a REST API for managing international payroll, contractor payments, worker records, and compliance across 160+ countries.
examples:
- key_count: 4
  name: Create Beneficiary
  slug: create-beneficiary
- key_count: 4
  name: Create Payment
  slug: create-payment
- key_count: 4
  name: Obtain Token
  slug: obtain-token
finops:
- has_sources: false
  method: generated
  name: Papaya Global Finops
  primary_unit: ''
  service_category: ''
  slug: papaya-global-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/papaya-global.png
json_schemas:
- name: Beneficiary
  property_count: 13
  slug: beneficiary
- name: Payment
  property_count: 13
  slug: payment
- name: Wallet
  property_count: 9
  slug: wallet
jsonld:
- class_count: 8
  name: Papaya Global Context
  property_count: 39
  slug: papaya-global-context
layout: provider
modified: '2026-06-13'
name: Papaya Global
nav: Providers
network: true
overview: 'Papaya Global publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Beneficiaries API, Groups API, and 2 more. Tagged areas include Payroll, Global Workforce, Human Resources, Payments, and Employer of Record.


  The Papaya Global catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Papaya Global''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Papaya Global Plans Pricing
  plan_count: 6
  slug: papaya-global-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Papaya Global Rate Limits
  slug: papaya-global-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Papaya Global — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: papaya-global-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 18.8
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 68.9
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/papaya-global/papaya-global-2026-06-20T191348.png
security:
- kind: authentication
  name: Papaya Global Authentication
  slug: papaya-global-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Papaya Global Domain Security
  slug: papaya-global-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: papaya-global
tags:
- Payroll
- Global Workforce
- Human Resources
- Payments
- Employer of Record
- Contractor Management
- Compliance
- Cross-Border Payments
website: https://www.papayaglobal.com/
---
