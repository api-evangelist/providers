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
  - sandbox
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
    cli: quarter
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
    openapi_examples: documented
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HTTPS event-ingestion API for streaming batches of newline-delimited JSON, OpenRTB 2.5-based ad-tech event records (e.g. MmxAuctionSummary) to the Metamarkets platform for near-real-time dashboarding.
  name: Metamarkets Real-Time Data Ingestion (RDI) API
  slug: metamarkets-real-time-data-ingestion-rdi-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://metamarkets.com
- group: auth
  href: https://artifacts.apis.io/metamarkets/security/metamarkets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metamarkets-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamarkets.com/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.metamarkets.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metamx
- group: operate
  title: ''
  type: Support
  url: mailto:support@metamarkets.com
- group: agent
  href: https://artifacts.apis.io/metamarkets/llms/metamarkets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metamarkets-llms.txt
- group: build
  href: https://artifacts.apis.io/metamarkets/packages/metamarkets-packages.yml
  title: ''
  type: Packages
  url: packages/metamarkets-packages.yml
- group: build
  href: https://artifacts.apis.io/metamarkets/packages/metamarkets-packages.yml
  title: ''
  type: SDKs
  url: packages/metamarkets-packages.yml
- group: build
  href: https://artifacts.apis.io/metamarkets/cli/metamarkets-cli.yml
  title: ''
  type: CLI
  url: cli/metamarkets-cli.yml
- group: auth
  href: https://artifacts.apis.io/metamarkets/authentication/metamarkets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metamarkets-authentication.yml
- group: design
  href: https://artifacts.apis.io/metamarkets/errors/metamarkets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/metamarkets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/metamarkets/conventions/metamarkets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/metamarkets-conventions.yml
- group: operate
  href: https://artifacts.apis.io/metamarkets/rate-limits/metamarkets-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metamarkets-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/metamarkets/sandbox/metamarkets-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/metamarkets-sandbox.yml
- group: design
  href: https://artifacts.apis.io/metamarkets/conformance/metamarkets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metamarkets-conformance.yml
- group: design
  href: https://artifacts.apis.io/metamarkets/components/metamarkets-components.yml
  title: ''
  type: Components
  url: components/metamarkets-components.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.metamarkets.com/docs/real-time-data-delivery
- group: design
  href: https://artifacts.apis.io/metamarkets/vocabulary/metamarkets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/metamarkets-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/metamarkets/data-model/metamarkets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metamarkets-data-model.yml
- group: build
  href: https://artifacts.apis.io/metamarkets/examples/metamarkets-rdi-examples.yml
  title: ''
  type: Examples
  url: examples/metamarkets-rdi-examples.yml
- group: commercial
  href: https://artifacts.apis.io/metamarkets/plans/metamarkets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metamarkets-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/metamarkets/lifecycle/metamarkets-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/metamarkets-lifecycle.yml
created: '2026-07-17'
description: Metamarkets built a real-time analytics platform for the programmatic advertising industry, giving ad exchanges, DSPs, SSPs, and publishers an interactive dashboard over billions of daily bid, impression, and spend events. Its Real-Time Data Ingestion (RDI) platform ingests well-formatted, standards-based ad-tech event data (adhering to OpenRTB 2.5, IAB guidelines, and ISO date/country/language/currency standards) over an authenticated HTTPS streaming endpoint and surfaces it in the Metamarkets dashboard within seconds for querying and analysis. Metamarkets was acquired by Snap Inc. in 2017; the primary metamarkets.com site is now defunct, but the legacy developer documentation for the RDI platform remains live at docs.metamarkets.com. Surfaced as a portfolio company of Anthemis and profiled in the API Evangelist network.
examples:
- key_count: 10
  name: Metamarkets Auction Summary Record
  slug: metamarkets-auction-summary-record
- key_count: 2
  name: Metamarkets Click Record
  slug: metamarkets-click-record
- key_count: 4
  name: Metamarkets Impression Record
  slug: metamarkets-impression-record
image: https://files.readme.io/7e7ea7f-small-MMX-logo.png
layout: provider
modified: '2026-09-16'
name: Metamarkets
nav: Providers
network: true
overview: 'Metamarkets is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Analytics, and Real-Time.


  Metamarkets'' developer surface includes documentation, getting-started guide, support, CLI, authentication, sandbox, API reference, and 16 more developer resources.'
plans:
- name: Metamarkets Plans Pricing
  plan_count: 0
  slug: metamarkets-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Metamarkets Rate Limits
  slug: metamarkets-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.0
    catalog_earned_first_party: 5.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metamarkets/metamarkets-2026-08-07T172649.png
security:
- kind: authentication
  name: Metamarkets Authentication
  slug: metamarkets-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Metamarkets Domain Security
  slug: metamarkets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metamarkets
tags:
- Company
- Advertising
- AdTech
- Analytics
- Real-Time
- Data Ingestion
- Programmatic Advertising
- OpenRTB
- Business Intelligence
- Defunct
website: https://metamarkets.com
---
