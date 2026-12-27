---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dealpath's REST API for programmatic access to deals, pipeline, and portfolio data. Bearer-token authentication (token provisioned by Dealpath); responses are JSON and advertise X-RateLimit-* headers.
  name: Dealpath API
  slug: dealpath-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://dealpath.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dealpath.stoplight.io/docs/dealpath-api
- group: docs
  title: ''
  type: Documentation
  url: https://dealpath.stoplight.io/docs/dealpath-api
- group: docs
  title: ''
  type: APIReference
  url: https://dealpath.stoplight.io/docs/dealpath-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dealpath.com/plans/
- group: start
  title: ''
  type: Login
  url: https://app.dealpath.com/account/login
- group: start
  title: ''
  type: SignUp
  url: https://www.dealpath.com/request-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dealpath.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dealpath.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.dealpath.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dealpath
- group: auth
  href: https://artifacts.apis.io/dealpath/authentication/dealpath-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dealpath-authentication.yml
- group: design
  href: https://artifacts.apis.io/dealpath/conventions/dealpath-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dealpath-conventions.yml
- group: operate
  href: https://artifacts.apis.io/dealpath/rate-limits/dealpath-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dealpath-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/dealpath/security/dealpath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealpath-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dealpath/well-known/dealpath-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dealpath-well-known.yml
- group: agent
  href: https://artifacts.apis.io/dealpath/llms/dealpath-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dealpath-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dealpath/terms/dealpath-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dealpath-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dealpath/privacy/dealpath-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dealpath-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dealpath/eligibility/dealpath-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dealpath-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dealpath/ai-preferences/dealpath-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dealpath-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dealpath/data-license/dealpath-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dealpath-data-license.yml
created: '2026-07-17'
description: Dealpath is an AI-powered deal management platform for commercial real estate investing, used by 300+ institutional firms to centralize deal data, automate workflows, and surface analytics across the full investment lifecycle from sourcing and pipeline management through underwriting, due diligence, IC approval, close, and portfolio insights. Its product areas include market tracking and comps, Dealpath Connect deal sourcing, pipeline visibility, deal execution, reporting dashboards, relationship/CRM management, and Dealpath AI. Dealpath exposes a bearer-token REST API at api.dealpath.com (documented on Stoplight) so customers can programmatically feed opportunities into their pipeline and establish bidirectional data flows with other business systems.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dealpath.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dealpath.com over HTTP.
  name: Dealpath MCP Server
  slug: dealpath
modified: '2026-07-18'
name: Dealpath
nav: Providers
network: true
overview: 'Dealpath is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Deal Management, and Commercial Real Estate.


  Dealpath''s developer surface includes documentation, API reference, pricing, signup flow, engineering blog, authentication, and 16 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 1
  name: Dealpath Rate Limits
  slug: dealpath-rate-limits
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 28.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.56
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dealpath/dealpath-2026-07-25T211514.png
security:
- kind: authentication
  name: Dealpath Authentication
  slug: dealpath-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dealpath Domain Security
  slug: dealpath-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dealpath
tags:
- Company
- Real Estate
- PropTech
- Deal Management
- Commercial Real Estate
- Investment Management
- Real Estate Technology
website: https://dealpath.com
---
