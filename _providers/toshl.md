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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST JSON API for the Toshl personal finance platform. Manage accounts, entries (expenses and incomes with repeats per RFC 5545, transactions, images, locations), budgets, categories, tags, currencies
  name: Toshl API
  slug: toshl-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/toshl/security/toshl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toshl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toshl.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.toshl.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.toshl.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.toshl.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.toshl.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toshl.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toshl.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://toshl.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://toshl.com/signup
- group: start
  title: ''
  type: Login
  url: https://toshl.com/login
- group: company
  title: ''
  type: Blog
  url: https://toshl.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.toshl.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/toshl
- group: operate
  title: ''
  type: StatusPage
  url: https://status.toshl.com
- group: auth
  href: https://artifacts.apis.io/toshl/authentication/toshl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toshl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/toshl/scopes/toshl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/toshl-scopes.yml
- group: design
  href: https://artifacts.apis.io/toshl/errors/toshl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toshl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toshl/conventions/toshl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/toshl-conventions.yml
- group: operate
  href: https://artifacts.apis.io/toshl/changelog/toshl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/toshl-changelog.yml
- group: design
  href: https://artifacts.apis.io/toshl/conformance/toshl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toshl-conformance.yml
- group: design
  href: https://artifacts.apis.io/toshl/lifecycle/toshl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/toshl-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/toshl/llms/toshl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toshl-llms.txt
- group: agent
  href: https://artifacts.apis.io/toshl/well-known/toshl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toshl-well-known.yml
- group: build
  href: https://artifacts.apis.io/toshl/packages/toshl-packages.yml
  title: ''
  type: Packages
  url: packages/toshl-packages.yml
- group: operate
  href: https://artifacts.apis.io/toshl/rate-limits/toshl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/toshl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toshl/terms/toshl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/toshl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/toshl/privacy/toshl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/toshl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/toshl/eligibility/toshl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/toshl-eligibility.yml
created: '2026-07-17'
description: Toshl Finance is a personal finance and budgeting platform (a 500 Global portfolio company, founded in Slovenia) that helps people track expenses, organize bills, and budget across mobile and web apps, with bank account connections or manual entry. Its Toshl API at api.toshl.com exposes the user's complete personal-finance graph - accounts, entries (expenses and incomes), budgets, categories, tags, locations, images, currencies, exports, planning, and bank institutions/connections/imports - as a REST JSON API with OAuth 2.0 (per-resource read/read-write scopes) or long-lived personal tokens.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toshl.png
layout: provider
modified: '2026-07-21'
name: Toshl
nav: Providers
network: true
overview: 'Toshl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Finance, Budgeting, Expense Tracking, Fintech, and Banking.


  Toshl''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, support, and 22 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 0
  name: Toshl Rate Limits
  slug: toshl-rate-limits
scopes:
- name: Toshl Scopes
  scope_count: 16
  slug: toshl-scopes
  summary_line: 16 scopes · authorizationCode/implicit
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.75
      facet: regulatory
      mean: 20.4
      score: 25.4
      weight: 0.15
    base: 32.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.75
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 32.7
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/toshl/toshl-2026-09-02T163937.png
security:
- kind: authentication
  name: Toshl Authentication
  slug: toshl-authentication
  summary_line: oauth2/http-basic · 2 schemes
- kind: domain-security
  name: Toshl Domain Security
  slug: toshl-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: toshl
tags:
- Personal Finance
- Budgeting
- Expense Tracking
- Fintech
- Banking
- Consumer App
- Company
website: https://toshl.com
---
