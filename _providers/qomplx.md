---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    error_semantics: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TimeEngine (package name `mdtsdb`) is QOMPLX's multi-dimensional time-series database and analytics engine. It exposes an HTTP interface for event ingestion (`/api/v1/ingest`), query-language executio
  name: QOMPLX TimeEngine HTTP API
  slug: qomplx-timeengine
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/qomplx/security/qomplx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qomplx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qomplx.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QOMPLX-INC
- group: build
  href: https://artifacts.apis.io/qomplx/packages/qomplx-packages.yml
  title: ''
  type: Packages
  url: packages/qomplx-packages.yml
- group: build
  href: https://artifacts.apis.io/qomplx/packages/qomplx-packages.yml
  title: ''
  type: SDKs
  url: packages/qomplx-packages.yml
- group: auth
  href: https://artifacts.apis.io/qomplx/authentication/qomplx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qomplx-authentication.yml
- group: design
  href: https://artifacts.apis.io/qomplx/errors/qomplx-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/qomplx-error-codes.yml
- group: design
  href: https://artifacts.apis.io/qomplx/conventions/qomplx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qomplx-conventions.yml
- group: design
  href: https://artifacts.apis.io/qomplx/lifecycle/qomplx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qomplx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qomplx/conformance/qomplx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qomplx-conformance.yml
- group: operate
  href: https://artifacts.apis.io/qomplx/rate-limits/qomplx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qomplx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qomplx/plans/qomplx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qomplx-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/qomplx/llms/qomplx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qomplx-llms.txt
coverage:
  checked: '2026-08-26'
  detail: QOMPLX's only published API contract is the source of three first-party TimeEngine client libraries on GitHub — there is no OpenAPI, AsyncAPI, GraphQL SDL or Postman collection anywhere, and www.qomplx.com is now a single-page Ghost install where every content page in its own sitemap, including the terms of service, SLA and vulnerability-disclosure policy, returns a 301 self-redirect loop.
  evidence:
  - status: 404
    url: https://www.qomplx.com/openapi.json
  - status: 200
    url: https://www.qomplx.com/llms.txt
  - status: 301
    url: https://www.qomplx.com/vulnerability-disclosure-policy/
  - status: 301
    url: https://www.qomplx.com/service-level-agreement/
  - status: 404
    url: https://www.qomplx.com/pricing/
  - status: 200
    url: https://github.com/QOMPLX-INC/te-python-client
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-08-26'
description: QOMPLX, Inc. is a Reston, Virginia research and technology company building risk-analytics and cybersecurity products — Identity Threat Detection and Response (ITDR) for Active Directory and cloud credentials, Managed Detection and Response (MDR), attack-surface monitoring, Active Directory security assessment, offensive security services and vCISO engagements — sold into finance, legal and insurance. Its underlying data platform, QOMPLX:OS (Q:OS), includes TimeEngine, a multi-dimensional time-series database and analytics engine that QOMPLX exposes over an HTTP and WebSocket interface. QOMPLX publishes first-party TimeEngine client libraries for Python, Java and Erlang on GitHub, but ships no OpenAPI, AsyncAPI, GraphQL SDL or Postman collection, and operates no public developer portal, API reference or pricing page. As of this pass its own website has been reduced to a single-page Ghost install and every content page listed in its sitemap returns a 301 self-redirect loop.
image: https://www.qomplx.com/favicon.png
layout: provider
modified: '2026-08-26'
name: Qomplx
nav: Providers
network: true
overview: 'Qomplx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Identity Threat Detection, Managed Detection and Response, and Attack Surface Management.


  Qomplx''s developer surface includes authentication and 12 more developer resources.'
plans:
- name: Qomplx Plans Pricing
  plan_count: 0
  slug: qomplx-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Qomplx Rate Limits
  slug: qomplx-rate-limits
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 16.6
      score: 10.2
      weight: 0.15
    base: 11.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.53
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 10.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qomplx/qomplx-2026-09-02T152534.png
security:
- kind: authentication
  name: Qomplx Authentication
  slug: qomplx-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Qomplx Domain Security
  slug: qomplx-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: qomplx
tags:
- Company
- Cybersecurity
- Identity Threat Detection
- Managed Detection and Response
- Attack Surface Management
- Time Series
- Analytics
- Risk Management
- Insurance
- Data Platform
website: https://www.qomplx.com/
---
