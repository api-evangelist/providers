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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Embedded-finance REST API for submitting and converting leads, managing finance applications and agreements, funds requests and credit-backed offers. Authenticated with a JWT bearer token plus an x-ap
  name: Muse Finance API
  slug: muse-finance-api
artifact_total: 5
asyncapis:
- description: ''
  name: Muse Finance Webhooks
  slug: muse-finance-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://getmymuse.com/blog/
- group: company
  title: ''
  type: Website
  url: https://getmymuse.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://muse-portal-prod.portal.getmymuse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.getmymuse.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://cdn-live.funding-systems.com/api-documents/finance-api/swagger.html
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.getmymuse.com/docs/getting-started
- group: start
  title: ''
  type: Login
  url: https://muse-portal-prod.portal.getmymuse.com/
- group: operate
  title: ''
  type: Support
  url: mailto:technical-support@getmymuse.com
- group: auth
  href: https://artifacts.apis.io/muse-finance/authentication/muse-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/muse-finance-authentication.yml
- group: design
  href: https://artifacts.apis.io/muse-finance/conventions/muse-finance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/muse-finance-conventions.yml
- group: design
  href: https://artifacts.apis.io/muse-finance/errors/muse-finance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/muse-finance-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/muse-finance/rate-limits/muse-finance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/muse-finance-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/muse-finance/asyncapi/muse-finance-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/muse-finance-webhooks.yml
- group: design
  href: https://artifacts.apis.io/muse-finance/data-model/muse-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/muse-finance-data-model.yml
- group: agent
  href: https://artifacts.apis.io/muse-finance/mcp/muse-finance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/muse-finance-mcp.yml
- group: design
  href: https://artifacts.apis.io/muse-finance/conformance/muse-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/muse-finance-conformance.yml
- group: design
  href: https://artifacts.apis.io/muse-finance/lifecycle/muse-finance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/muse-finance-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/muse-finance/changelog/muse-finance-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/muse-finance-changelog.yml
- group: agent
  href: https://artifacts.apis.io/muse-finance/llms/muse-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/muse-finance-llms.txt
- group: auth
  href: https://artifacts.apis.io/muse-finance/security/muse-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muse-finance-domain-security.yml
created: '2026-07-17'
description: Muse Finance is a UK embedded-finance platform (Muse Finance Limited, London & Hastings) providing modular working-capital infrastructure — invoice finance, trade finance and supply finance — that lenders, originators, foreign-exchange providers and payment platforms integrate as a white-label product or via a REST API. The Muse Finance API lets partners submit and convert leads, manage finance applications and agreements, raise funds requests, submit exchange rates, and handle credit-backed offers, with JWT + API-key authentication and webhook or polling event notifications. Backed by Techstars.
image: https://getmymuse.com/favicon-96x96.png
layout: provider
modified: '2026-10-06'
name: Muse Finance
nav: Providers
network: true
overview: 'Muse Finance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Embedded Finance, Invoice Finance, Trade Finance, and Lending.


  The Muse Finance catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Muse Finance''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, changelog, and 13 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 1
  name: Muse Finance Rate Limits
  slug: muse-finance-rate-limits
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 35.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.86
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 34.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/muse-finance/muse-finance-2026-08-07T184450.png
security:
- kind: authentication
  name: Muse Finance Authentication
  slug: muse-finance-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Muse Finance Domain Security
  slug: muse-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: muse-finance
tags:
- Company
- Embedded Finance
- Invoice Finance
- Trade Finance
- Lending
- Fintech
- Working Capital
- United Kingdom
website: https://getmymuse.com/
---
