---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 20.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authenticated REST surface of the Kevala platform, mounted at https://api.kevala.com/der/ and implemented with Django REST Framework. Kevala's September 2024 platform release notes describe a "DER Met
  name: Kevala Platform API — DER Metering
  slug: kevala-platform-api-der-metering
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/kevala/security/kevala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kevala-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kevala.com
- group: start
  title: ''
  type: SignUp
  url: https://www.kevala.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.kevala.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kevala.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kevala.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.kevala.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KevalaAnalytics
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.kevala.com/release-notes
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kevalaanalytics/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/kevalaanalytics
- group: operate
  href: https://artifacts.apis.io/kevala/changelog/kevala-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kevala-changelog.yml
- group: design
  href: https://artifacts.apis.io/kevala/lifecycle/kevala-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kevala-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/kevala/authentication/kevala-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kevala-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kevala/scopes/kevala-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kevala-scopes.yml
- group: design
  href: https://artifacts.apis.io/kevala/errors/kevala-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kevala-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kevala/conventions/kevala-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kevala-conventions.yml
- group: design
  href: https://artifacts.apis.io/kevala/conformance/kevala-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kevala-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kevala/conformance/kevala-conformance.yml
  title: ''
  type: Compliance
  url: conformance/kevala-conformance.yml
- group: build
  href: https://artifacts.apis.io/kevala/packages/kevala-packages.yml
  title: ''
  type: Packages
  url: packages/kevala-packages.yml
- group: commercial
  href: https://artifacts.apis.io/kevala/plans/kevala-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kevala-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kevala/rate-limits/kevala-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kevala-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/kevala/llms/kevala-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kevala-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kevala/terms/kevala-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kevala-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kevala/privacy/kevala-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kevala-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kevala/eligibility/kevala-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kevala-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kevala/ai-preferences/kevala-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kevala-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kevala/data-license/kevala-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kevala-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: Kevala's DER service does publish an OpenAPI document and a ReDoc reference at https://api.kevala.com/der/openapi/ and /der/redoc/, but both return HTTP 403 "Authentication credentials were not provided." to anonymous callers, and the platform behind them is reachable only with an Auth0 token issued to an active subscription.
  evidence:
  - status: 403
    url: https://api.kevala.com/der/openapi/
  - status: 403
    url: https://api.kevala.com/der/redoc/
  - status: 403
    url: https://api.kevala.com/der/
  - status: 404
    url: https://www.kevala.com/llms.txt
  - status: 302
    url: https://app.kevala.com/
  reason: customer-only-docs
  state: gated
created: '2026-08-23'
description: Kevala Inc. is a San Francisco based grid intelligence company, founded in 2014, that builds a cloud-based electric-grid data and analytics platform for utilities, regulators and government agencies, renewable energy developers, and transportation electrification planners. The platform merges address-specific geospatial data, utility network models and hyper-granular time-series data into map-based analytics for integrated grid planning, distributed energy resource (DER) adoption forecasting, project siting, power flow analysis, locational carbon accounting, production cost modeling, and predictive interconnection siting metrics, with exports compatible with CYME, Synergi, PSS/E and OpenDSS. Kevala licenses its data and analysis by subscription and operates an authenticated platform API at api.kevala.com; the DER metering surface publishes an OpenAPI document and a ReDoc reference, but both require platform credentials and no public developer portal, API reference or machine-readable
  specification is served anonymously.
image: https://cdn.prod.website-files.com/62a236e9692c48e1d16898b3/6359863c0193ad9598083d1c_kevala-logo-copy.png
layout: provider
modified: '2026-08-23'
name: Kevala
nav: Providers
network: true
overview: 'Kevala is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electricity, Electric Grid, and Grid Analytics.


  Kevala''s developer surface includes signup flow, engineering blog, release notes, changelog, authentication, and 23 more developer resources.'
plans:
- name: Kevala Plans Pricing
  plan_count: 0
  slug: kevala-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Kevala Rate Limits
  slug: kevala-rate-limits
scopes:
- name: Kevala Scopes
  scope_count: 14
  slug: kevala-scopes
  summary_line: 14 scopes
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 13.2
      score: 27.7
      weight: 0.15
    base: 24.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.73
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 26.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 27.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kevala/kevala-2026-09-02T150027.png
security:
- kind: authentication
  name: Kevala Authentication
  slug: kevala-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Kevala Domain Security
  slug: kevala-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kevala
tags:
- Company
- Energy
- Electricity
- Electric Grid
- Grid Analytics
- Distributed Energy Resources
- Utilities
- Geospatial
- Analytics
- Carbon Accounting
- Electric Vehicles
- Sustainability
website: https://www.kevala.com
---
