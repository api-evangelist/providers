---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'B2B REST API for investment-portfolio consolidation and analytics: create portfolios, ingest transactions, and retrieve NAV, P&L, TWR, and IRR time series. Authenticated with a static API key in the A'
  name: GorilaCORE
  slug: gorilacore
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://gorila.com.br
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gorila.com.br/core/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://core.gorila.com.br/docs
- group: docs
  title: ''
  type: APIReference
  url: https://gorila.com.br/core/en/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://gorila.com.br/core/en/docs/quickstart/
- group: operate
  title: ''
  type: ChangeLog
  url: https://gorila.com.br/core/changelog/
- group: company
  title: ''
  type: Blog
  url: https://gorila.com.br/blog/
- group: operate
  title: ''
  type: Support
  url: https://gorila.com.br/contato/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gorilainvest
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gorila.com.br/
- group: start
  title: ''
  type: SignUp
  url: https://view.gorila.com.br/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gorila.com.br/termos-de-uso/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gorila.com.br/politica-de-privacidade/
- group: auth
  href: https://artifacts.apis.io/gorila/authentication/gorila-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gorila-authentication.yml
- group: design
  href: https://artifacts.apis.io/gorila/conventions/gorila-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gorila-conventions.yml
- group: design
  href: https://artifacts.apis.io/gorila/lifecycle/gorila-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gorila-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/gorila/mcp/gorila-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gorila-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gorila/llms/gorila-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gorila-llms.txt
- group: auth
  href: https://artifacts.apis.io/gorila/security/gorila-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gorila-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gorila/terms/gorila-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gorila-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gorila/privacy/gorila-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gorila-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gorila/eligibility/gorila-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gorila-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gorila/data-license/gorila-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gorila-data-license.yml
created: '2026-07-17'
description: 'Gorila is a Brazilian investment-technology company that consolidates, calculates, and reconciles investment portfolios across every custodian. Its developer product, GorilaCORE, is a B2B REST API that lets financial institutions, fintechs, brokerages, multi-family offices, and advisors build their own investment-consolidation and portfolio-analytics experiences: create portfolios, ingest transactions, and retrieve NAV, P&L, time-weighted return (TWR), and internal-rate-of-return (IRR) time series computed from millions of transactions across hundreds of thousands of products. Gorila is backed by Ribbit Capital.'
image: https://gorila.com.br/img/preview-site.webp
layout: provider
modified: '2026-07-19'
name: Gorila
nav: Providers
network: true
overview: 'Gorila is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investment, Portfolio Management, and Wealth Management.


  Gorila''s developer surface includes documentation, API reference, getting-started guide, changelog, engineering blog, support, signup flow, and 16 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 30.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.9
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 30.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gorila/gorila-2026-07-25T220111.png
security:
- kind: authentication
  name: Gorila Authentication
  slug: gorila-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gorila Domain Security
  slug: gorila-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gorila
tags:
- Company
- Fintech
- Investment
- Portfolio Management
- Wealth Management
- Financial Data
- Investment Consolidation
- Brazil
website: https://gorila.com.br
---
