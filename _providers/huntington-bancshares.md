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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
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
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Huntington Bancshares Agentic Access
  operation_count: 4
  slug: huntington-bancshares-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.huntington.com
  baseurl_source: declared
  description: Account information and balances
  name: Huntington Bancshares Accounts API
  slug: huntington-bancshares-accounts-api
- baseURL: https://api.huntington.com
  baseurl_source: declared
  description: Payment initiation and management
  name: Huntington Bancshares Payments API
  slug: huntington-bancshares-payments-api
- baseURL: https://api.huntington.com
  baseurl_source: declared
  description: Transaction reporting and history
  name: Huntington Bancshares Transactions API
  slug: huntington-bancshares-transactions-api
artifact_total: 15
collections:
- collection_type: open
  name: Huntington Bank Treasury Management Accounts API
  slug: open-huntington-bancshares-accounts-api
- collection_type: open
  name: Huntington Bank Treasury Management Accounts Payments API
  slug: open-huntington-bancshares-payments-api
- collection_type: open
  name: Huntington Bank Treasury Management Accounts Transactions API
  slug: open-huntington-bancshares-transactions-api
- collection_type: open
  name: Huntington Bank Treasury Management API
  slug: open-huntington-bank-treasury-management-api
common:
- group: commercial
  href: https://artifacts.apis.io/huntington-bancshares/plans/huntington-bancshares-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/huntington-bancshares-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/huntington-bancshares/rate-limits/huntington-bancshares-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/huntington-bancshares-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/huntington-bancshares/finops/huntington-bancshares-finops.yml
  title: ''
  type: FinOps
  url: finops/huntington-bancshares-finops.yml
- group: other
  href: https://artifacts.apis.io/huntington-bancshares/capabilities/huntington-bancshares-capability-edges.yml
  title: Huntington Bancshares Business Capability Map
  type: CapabilityMap
  url: capabilities/huntington-bancshares-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/huntington-bancshares/agentic-access/huntington-bancshares-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/huntington-bancshares-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/huntington-bancshares/security/huntington-bancshares-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huntington-bancshares-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/huntington-bancshares/authentication/huntington-bancshares-authentication.yml
  title: ''
  type: Authentication
  url: authentication/huntington-bancshares-authentication.yml
- group: auth
  href: https://artifacts.apis.io/huntington-bancshares/scopes/huntington-bancshares-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/huntington-bancshares-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/huntington-national-bank
- group: start
  title: ''
  type: Portal
  url: https://hnbdevportal.huntington.com/
- group: company
  title: ''
  type: Website
  url: https://www.huntington.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.huntington.com/privacy
created: '2026-03-21'
description: Huntington Bancshares is a regional bank holding company that provides full-service consumer and business banking, insurance, investment, mortgage, equipment leasing, and commercial banking services. Huntington operates a developer portal at hnbdevportal.huntington.com built on Apigee X, offering API-first treasury management solutions with over 500 interfaces that process more than 10 million transaction events daily.
finops:
- has_sources: true
  method: generated
  name: Huntington Bancshares Finops
  primary_unit: ''
  service_category: Banking & Treasury Management
  slug: huntington-bancshares-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/huntington-bancshares.png
layout: provider
modified: '2026-05-19'
name: Huntington Bancshares
nav: Providers
network: true
overview: 'Huntington Bancshares publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Accounts API, Payments API, and Transactions API. Tagged areas include Banking, ERP Integration, Open Banking, Payments, and Treasury.


  The Huntington Bancshares catalog on APIs.io includes 1 Spectral governance ruleset.


  Huntington Bancshares'' developer surface includes authentication, developer portal, and 10 more developer resources.'
plans:
- name: Huntington Bancshares Plans Pricing
  plan_count: 2
  slug: huntington-bancshares-plans-pricing
press:
- date: ''
  title: Huntington Launches Huntington Heads Up® with AI to ...
  url: https://ir.huntington.com/news-presentations/press-releases/detail/172/huntington-launches-huntington-heads-up-with-ai-to-improve-customers-digital-banking-experience
- date: ''
  title: Huntington Bank Announces Treasury Management ...
  url: https://www.prnewswire.com/news-releases/huntington-bank-announces-treasury-management-connectivity-ecosystem-to-empower-businesses-with-more-sophisticated-personalized-financial-intelligence-302593271.html
- date: ''
  title: BANK INVESTMENT AIMS TO IMPROVE REVENUE ...
  url: https://ir.huntington.com/news-presentations/press-releases/detail/854/bank-investment-aims-to-improve-revenue-cycle-for-healthcare-industry
- date: ''
  title: Veuu Announces Partnership with Huntington Bancshares ...
  url: https://www.nasdaq.com/press-release/veuu-announces-partnership-with-huntington-bancshares-inc.-to-enhance-health-care
- date: ''
  title: Huntington Launches Huntington Heads Up® with AI to ...
  url: https://www.prnewswire.com/news-releases/huntington-launches-huntington-heads-up-with-ai-to-improve-customers-digital-banking-experience-300794687.html
random_paper: 37
rate_limits:
- limit_count: 2
  name: Huntington Bancshares Rate Limits
  slug: huntington-bancshares-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Huntington Bancshares API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: huntington-bancshares-rules
scopes:
- name: Huntington Bancshares Scopes
  scope_count: 3
  slug: huntington-bancshares-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.4
      score: 16.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.64
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 57.1
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/huntington-bancshares/huntington-bancshares-2026-06-20T182949.png
security:
- kind: authentication
  name: Huntington Bancshares Authentication
  slug: huntington-bancshares-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Huntington Bancshares Domain Security
  slug: huntington-bancshares-domain-security
  summary_line: TLSv1.3 · DMARC
slug: huntington-bancshares
tags:
- Banking
- ERP Integration
- Open Banking
- Payments
- Treasury
- Fortune 1000
website: https://www.huntington.com/
---
