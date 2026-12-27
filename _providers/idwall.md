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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful JSON API for identity verification, background checks, public-data consultation, document (CNH) validation, verification reports (relatorios) built from configurable matrices (matrizes), peopl
  name: IDwall API v2
  slug: idwall-api-v2
artifact_total: 4
asyncapis:
- description: ''
  name: Idwall Webhooks
  slug: idwall-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.idwall.co/feed/
- group: company
  title: ''
  type: Website
  url: https://idwall.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.idwall.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.idwall.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.idwall.co/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.idwall.co/reference/por-onde-comecar
- group: company
  title: ''
  type: Blog
  url: https://idwall.co/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.idwall.co
- group: operate
  title: ''
  type: Support
  url: https://idwall.co/contato/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.idwall.co/changelog
- group: agent
  href: https://artifacts.apis.io/idwall/llms/idwall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idwall-llms.txt
- group: auth
  href: https://artifacts.apis.io/idwall/authentication/idwall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/idwall-authentication.yml
- group: design
  href: https://artifacts.apis.io/idwall/errors/idwall-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/idwall-problem-types.yml
- group: design
  href: https://artifacts.apis.io/idwall/conventions/idwall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/idwall-conventions.yml
- group: design
  href: https://artifacts.apis.io/idwall/lifecycle/idwall-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/idwall-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/idwall/changelog/idwall-changelog.yml
  title: IDwall changelog artifact
  type: ChangeLog
  url: changelog/idwall-changelog.yml
- group: agent
  href: https://artifacts.apis.io/idwall/well-known/idwall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/idwall-well-known.yml
- group: auth
  href: https://artifacts.apis.io/idwall/security/idwall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idwall-domain-security.yml
- group: build
  href: https://artifacts.apis.io/idwall/packages/idwall-packages.yml
  title: ''
  type: Packages
  url: packages/idwall-packages.yml
- group: design
  href: https://artifacts.apis.io/idwall/asyncapi/idwall-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/idwall-webhooks.yml
created: '2026-07-17'
description: IDwall (idwall.co) is a Brazilian identity verification, KYC, and anti-fraud platform. Its REST API lets companies run background checks and consult public data sources, validate documents such as the CNH (Brazilian driver's license), assemble verification reports (relatorios) from configurable matrices (matrizes), retrieve previously queried people (pessoas), and receive webhook notifications when a report's status changes. Authentication is a per-account API token passed in the Authorization header; the production base URL is https://api-v2.idwall.co and all responses are JSON. There is no sandbox - contracted tokens run against production. IDwall was backed by 500 Global and GGV Capital.
image: https://idwall.co/static/favicon.png
layout: provider
modified: '2026-10-06'
name: IDwall
nav: Providers
network: true
overview: 'IDwall is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity Verification, KYC, Fraud Prevention, and Background Checks.


  The IDwall catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  IDwall''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 13 more developer resources.'
random_paper: 37
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 31.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.8
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 30.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/idwall/idwall-2026-07-25T222043.png
security:
- kind: authentication
  name: IDwall Authentication
  slug: idwall-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IDwall Domain Security
  slug: idwall-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: idwall
tags:
- Company
- Identity Verification
- KYC
- Fraud Prevention
- Background Checks
- Document Verification
- Compliance
- Onboarding
- Brazil
website: https://idwall.co
---
