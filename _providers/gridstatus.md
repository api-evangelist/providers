---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Grid Status Agentic Access
  operation_count: 37
  slug: gridstatus-agentic-access
  summary_line: 37 operations
api_count: 1
apis:
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: API name and version.
  name: Grid Status API Info API
  slug: gridstatus-api-info-api
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  description: Usage and limits for the current user or organization.
  name: Grid Status API Usage API
  slug: gridstatus-api-usage-api
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  description: Block-averaged prices for an ISO.
  name: Grid Status Block Pricing Data API
  slug: gridstatus-block-pricing-data-api
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  description: Transmission constraints, binding activity, and shift factors.
  name: Grid Status Constraints API
  slug: gridstatus-constraints-api
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  description: Bulk per-day CSV export files on S3.
  name: Grid Status CSV Exports API
  slug: gridstatus-csv-exports-api
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  description: Ingest audit history for a dataset.
  name: Grid Status Dataset Audit API
  slug: gridstatus-dataset-audit-api
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  description: List datasets and fetch per-dataset metadata.
  name: Grid Status Dataset Metadata API
  slug: gridstatus-dataset-metadata-api
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  description: Recent row insert/update activity for a dataset.
  name: Grid Status Dataset Updates API
  slug: gridstatus-dataset-updates-api
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  description: Nodes, hubs, and zones behind LMP datasets.
  name: Grid Status Pricing Locations API
  slug: gridstatus-pricing-locations-api
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  description: Query dataset rows with filters, resampling, and pagination.
  name: Grid Status Query Data API
  slug: gridstatus-query-data-api
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  description: Daily peak reports (paid plans).
  name: Grid Status Reports API
  slug: gridstatus-reports-api
- baseURL: https://api.gridstatus.io/v1
  baseurl_source: declared
  description: The Outages API from Grid Status — 6 operation(s) for outages.
  name: Grid Status Outages API
  slug: gridstatus-outages-api
artifact_total: 32
collections:
- collection_type: open
  name: Grid Status API Info API
  slug: open-gridstatus-api-info-api
- collection_type: open
  name: Grid Status API Info API Usage API
  slug: open-gridstatus-api-usage-api
- collection_type: open
  name: Grid Status API Info Block Pricing Data API
  slug: open-gridstatus-block-pricing-data-api
- collection_type: open
  name: Grid Status API Info Constraints API
  slug: open-gridstatus-constraints-api
- collection_type: open
  name: Grid Status API Info CSV Exports API
  slug: open-gridstatus-csv-exports-api
- collection_type: open
  name: Grid Status API Info Dataset Audit API
  slug: open-gridstatus-dataset-audit-api
- collection_type: open
  name: Grid Status API Info Dataset Metadata API
  slug: open-gridstatus-dataset-metadata-api
- collection_type: open
  name: Grid Status API Info Dataset Updates API
  slug: open-gridstatus-dataset-updates-api
- collection_type: open
  name: Grid Status API Info Pricing Locations API
  slug: open-gridstatus-pricing-locations-api
- collection_type: open
  name: Grid Status API Info Query Data API
  slug: open-gridstatus-query-data-api
- collection_type: open
  name: Grid Status API Info Reports API
  slug: open-gridstatus-reports-api
- collection_type: open
  name: Grid Status API
  slug: open-gridstatus
common:
- group: agent
  href: https://artifacts.apis.io/gridstatus/agentic-access/gridstatus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gridstatus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gridstatus/security/gridstatus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridstatus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gridstatus/authentication/gridstatus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gridstatus-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gridstatus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/grid-status
- group: company
  title: ''
  type: Website
  url: https://www.gridstatus.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gridstatus.io
- group: commercial
  href: https://artifacts.apis.io/gridstatus/plans/gridstatus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gridstatus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gridstatus/rate-limits/gridstatus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gridstatus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gridstatus/finops/gridstatus-finops.yml
  title: ''
  type: FinOps
  url: finops/gridstatus-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.gridstatus.io/rss/
created: '2026-07-11'
description: Grid Status is a United States electricity grid and power market data platform. The hosted Grid Status API (api.gridstatus.io) exposes hundreds of curated datasets - day-ahead and real-time LMP and settlement point prices, load and load forecasts, fuel mix, ancillary services, storage, and transmission constraints - across CAISO, ERCOT, PJM, MISO, NYISO, SPP, ISONE, and IESO through a uniform dataset query model authenticated with an API key. Grid Status also maintains the open-source gridstatus Python library (BSD-3-Clause) for pulling raw data directly from ISO/RTO sources, and the gridstatusio client for the hosted API.
finops:
- has_sources: true
  method: generated
  name: Grid Status Finops
  primary_unit: ''
  service_category: Analytics and Data
  slug: gridstatus-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gridstatus.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.gridstatus.io over HTTP.
  name: Grid Status MCP Server
  slug: gridstatus
modified: '2026-07-11'
name: Grid Status
nav: Providers
network: true
overview: 'Grid Status publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API Info API, API Usage API, Block Pricing Data API, and 9 more. Tagged areas include Day-Ahead Prices, Electricity, Grid Data, Energy Markets, and LMP.


  The Grid Status catalog on APIs.io includes 1 Spectral governance ruleset.


  Grid Status'' developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Grid Status Plans Pricing
  plan_count: 4
  slug: gridstatus-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 7
  name: Grid Status Rate Limits
  slug: gridstatus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Grid Status API Rules
  rule_count: 45
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 12
  slug: gridstatus-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.2
      score: 5.6
      weight: 0.15
    base: 32.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.78
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.7
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 31.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gridstatus/gridstatus-2026-07-25T220330.png
security:
- kind: authentication
  name: Grid Status Authentication
  slug: gridstatus-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Grid Status Domain Security
  slug: gridstatus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gridstatus
tags:
- Day-Ahead Prices
- Electricity
- Grid Data
- Energy Markets
- LMP
- Load
- Fuel Mix
- Open Source
website: https://www.gridstatus.io
---
