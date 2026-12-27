---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://evidence.dev
  baseurl_source: spec
  description: The open-source core. SQL statements embedded in Markdown files run against configured data sources and render charts and components into a static BI website (Svelte/Vite). The interface is a Node CLI
  name: Evidence Framework (SQL + Markdown)
  slug: evidence-framework
- baseURL: https://evidence.dev
  baseurl_source: spec
  description: 'Universal SQL, the query engine built into Evidence core and powered by DuckDB''s WebAssembly distribution. It extracts data sources to Parquet and lets you query across multiple sources with a single '
  name: Evidence USQL / Query Layer
  slug: usql-query-layer
- baseURL: https://evidence.dev
  baseurl_source: spec
  description: The managed hosting and deployment platform for Evidence projects. Adds a managed query engine, multi-level caching, row-level security, scheduled data syncs, a browser-based IDE, and AI authoring ass
  name: Evidence Cloud
  slug: evidence-cloud
artifact_total: 9
collections:
- collection_type: open
  name: Evidence (Framework - not a REST API)
  slug: open-evidence-dev
common:
- group: auth
  href: https://artifacts.apis.io/evidence-dev/security/evidence-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/evidence-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/evidence-dev/security/evidence-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evidence-dev-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evidence-dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evidence-dev
- group: company
  title: ''
  type: Website
  url: https://evidence.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evidence.dev/
- group: commercial
  href: https://artifacts.apis.io/evidence-dev/plans/evidence-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evidence-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/evidence-dev/rate-limits/evidence-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evidence-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evidence-dev/finops/evidence-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/evidence-dev-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://evidence.dev/blog
- group: other
  href: https://artifacts.apis.io/evidence-dev/compliance/evidence-dev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/evidence-dev-compliance.yml
created: '2026-06-20'
description: Evidence is an open-source (MIT) business-intelligence-as-code framework that turns SQL queries plus Markdown into fast, version-controlled static data apps and dashboards. It is built on Svelte/Vite, runs queries through a DuckDB-WASM "Universal SQL" engine, and is consumed as a framework/CLI rather than a hosted REST API. Evidence Cloud adds managed hosting, a managed query engine, scheduled data syncs, and AI authoring assistance.
finops:
- has_sources: true
  method: generated
  name: Evidence Finops
  primary_unit: ''
  service_category: Analytics and Business Intelligence
  slug: evidence-dev-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/evidence-dev.png
layout: provider
modified: '2026-06-20'
name: Evidence
nav: Providers
network: true
overview: 'Evidence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Framework (SQL + Markdown), USQL / Query Layer, and Cloud. Tagged areas include Business Intelligence, BI-as-Code, SQL, Markdown, and Data Apps.


  Evidence''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Evidence Plans Pricing
  plan_count: 5
  slug: evidence-dev-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Evidence Rate Limits
  slug: evidence-dev-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 23.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.43
  coverage:
    artifact_dirs: 12
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 22.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/evidence-dev/evidence-dev-2026-06-20T180912.png
security:
- kind: domain-security
  name: Evidence Domain Security
  slug: evidence-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Evidence Trust Center
  slug: evidence-dev-trust-center
  summary_line: SOC 2
slug: evidence-dev
tags:
- Business Intelligence
- BI-as-Code
- SQL
- Markdown
- Data Apps
- Open Source
website: https://evidence.dev/
---
