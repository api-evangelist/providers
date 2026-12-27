---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST endpoints for searching infrastructure concessions and retrieving detail, sectors, countries, operators, and aggregate stats (GET /api/v1/concessions, /api/v1/concessions/:id, /api/v1/sectors, /a
  name: Concessio REST API
  slug: concessio-rest-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/concessio-io/rate-limits/concessio-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/concessio-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/concessio-io/plans/concessio-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/concessio-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/concessio-io/conventions/concessio-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/concessio-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/concessio-io/authentication/concessio-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/concessio-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/concessio-io/lifecycle/concessio-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/concessio-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/concessio-io/errors/concessio-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/concessio-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/concessio-io/llms/concessio-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/concessio-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/concessio-io/mcp/concessio-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/concessio-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/concessio-io/hosts/concessio-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/concessio-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/concessio-io/vendors/concessio-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/concessio-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/concessio-io/security/concessio-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concessio-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://concessio.io/
- group: docs
  title: ''
  type: Documentation
  url: https://concessio.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://concessio.io/docs/api-reference
- group: operate
  title: ''
  type: StatusPage
  url: https://concessio.io/status
- group: company
  title: ''
  type: Blog
  url: https://concessio.io/insights
- group: operate
  title: ''
  type: Support
  url: https://concessio.io/contact
- group: start
  title: ''
  type: Login
  url: https://app.concessio.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://concessio.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://concessio.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/concessioapp
- group: commercial
  href: https://artifacts.apis.io/concessio-io/terms/concessio-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/concessio-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/concessio-io/privacy/concessio-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/concessio-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/concessio-io/eligibility/concessio-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/concessio-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/concessio-io/ai-preferences/concessio-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/concessio-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/concessio-io/data-license/concessio-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/concessio-io-data-license.yml
created: '2026-11-04'
description: Concessio (concessio.io) is an infrastructure concession intelligence platform that infrastructure funds, investment banks, lenders, lawyers and operators use to source, analyze and monitor government-granted concession assets worldwide - airports, toll roads, ports, water systems, transmission and rail. It tracks 22,000+ concessions across 185 countries, with transaction and ownership-event histories, contract clauses extracted from concession agreements, KPIs and regulatory data, and exposes that data through a documented REST API and an MCP server for AI assistants.
image: https://concessio.io/concessio-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.concessio.io over SSE requiring an API key; 6 tools listed.
  name: Concessio MCP Server
  slug: concessio
modified: '2026-11-04'
name: Concessio
nav: Providers
network: true
overview: 'Concessio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Concessions, Investment Intelligence, and Financial Data.


  Concessio''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 21 more developer resources.'
plans:
- name: Concessio Plans Pricing
  plan_count: 3
  slug: concessio-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Concessio Rate Limits
  slug: concessio-io-rate-limits
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 33.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.02
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Concessio Authentication
  slug: concessio-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Concessio Domain Security
  slug: concessio-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: concessio-io
tags:
- Company
- Infrastructure
- Concessions
- Investment Intelligence
- Financial Data
- Project Finance
- MCP
website: https://concessio.io/
---
