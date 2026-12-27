---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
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
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Carto Agentic Access
  operation_count: 4
  slug: carto-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- description: Serves vector tables, SQL-query-backed tilesets, tileset sources, and raster/H3/quadbin tilesets for visualization in deck.gl, MapLibre, Google Maps, Amazon Location, or Mapbox GL clients.
  name: CARTO Maps API
  slug: maps-api
- description: Executes SQL (including CARTO's spatial functions and analytics extensions) against a connected data warehouse from applications, returning GeoJSON / JSON results for spatial analysis, scoring, and da
  name: CARTO SQL API
  slug: sql-api
- description: Executes visually-designed CARTO Workflows (spatial data pipelines) programmatically, enabling scheduled, CI-driven, or application- triggered spatial analytics runs.
  name: CARTO Workflows API
  slug: workflows-api
- description: Ingests files and URLs (CSV, GeoJSON, Shapefile, etc.) into a user's connected CARTO data warehouse for downstream spatial analysis and mapping.
  name: CARTO Import API
  slug: import-api
- description: Curated catalog of third-party spatial datasets (demographics, POIs, mobility, financial, environmental) accessible via subscription and queryable directly from the customer's cloud data warehouse.
  name: CARTO Data Observatory
  slug: data-observatory
- description: Manages CARTO user accounts, organizations, and API access tokens, including OAuth clients used for secure programmatic access.
  name: CARTO Accounts API
  slug: accounts-api
- description: Client library providing deck.gl layers for CARTO vector, H3, quadbin, raster, and query sources, simplifying application-layer integration with the Maps API.
  name: CARTO for deck.gl
  slug: deck-gl
- description: React library of components and hooks for building CARTO-powered location intelligence applications with widgets, filters, and deck.gl map integration.
  name: CARTO for React
  slug: carto-for-react
- baseURL: https://gcp-us-east1.api.carto.com
  baseurl_source: declared
  description: The Jobs API from Carto — 2 operation(s) for jobs.
  name: Carto Jobs API
  phrasing_intents:
  - id: submitJob
    intent: Run an asynchronous SQL query
    question: How do I run a long-running SQL query without waiting for the result?
  - id: getJobStatus
    intent: Check an asynchronous SQL job
    question: Has my long-running SQL job finished?
  phrasing_ops: 2
  slug: carto-jobs-api
- baseURL: https://gcp-us-east1.api.carto.com
  baseurl_source: declared
  description: The SQL API from Carto — 1 operation(s) for sql.
  name: Carto SQL API
  phrasing_intents:
  - id: runQuery
    intent: Run a synchronous SQL query on a connection
    question: How do I run a SQL query against a data warehouse connection synchronously?
  - id: runQueryPost
    intent: Run a synchronous SQL query with a POST body
    question: Can I send a long SQL query body in a POST request to a connection?
  phrasing_ops: 2
  slug: carto-sql-api
artifact_total: 46
collections:
- collection_type: open
  name: CARTO Platform Jobs API
  slug: open-carto-jobs-api
- collection_type: open
  name: CARTO Platform Jobs SQL API
  slug: open-carto-sql-api
- collection_type: open
  name: CARTO Platform API
  slug: open-carto
common:
- group: commercial
  href: https://artifacts.apis.io/carto/plans/carto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carto/rate-limits/carto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carto/finops/carto-finops.yml
  title: ''
  type: FinOps
  url: finops/carto-finops.yml
- group: agent
  href: https://artifacts.apis.io/carto/agentic-access/carto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/carto/security/carto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/carto/authentication/carto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carto-authentication.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/CartoDB/agent-skills
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carto
- group: company
  title: ''
  type: Website
  url: https://carto.com
- group: start
  title: CARTO Documentation
  type: Portal
  url: https://docs.carto.com/
- group: other
  title: CARTO for Developers
  type: Developer
  url: https://docs.carto.com/carto-for-developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.carto.com/getting-started/quickstart-guides
- group: auth
  title: ''
  type: Authentication
  url: https://docs.carto.com/carto-for-developers/fundamentals/authorization
- group: operate
  title: ''
  type: FAQ
  url: https://docs.carto.com/faqs
- group: other
  title: ''
  type: WhatsNew
  url: https://docs.carto.com/whats-new
- group: other
  title: ''
  type: Glossary
  url: https://carto.com/glossary
- group: learn
  title: ''
  type: Webinars
  url: https://carto.com/webinars
- group: company
  title: ''
  type: Blog
  url: https://carto.com/blog
- group: company
  title: ''
  type: Partners
  url: https://carto.com/partners
- group: commercial
  title: ''
  type: Pricing
  url: https://carto.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://docs.carto.com/faqs/support-packages
- group: operate
  title: ''
  type: StatusPage
  url: https://status.carto.com
- group: start
  title: ''
  type: Login
  url: https://auth.carto.com/u/login
- group: start
  title: ''
  type: Signup
  url: https://auth.carto.com/u/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carto.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carto.com/privacy
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/CartoDB
- group: build
  title: ''
  type: Integrations
  url: https://carto.com/integrations/index.html
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://carto.com/blog/carto-mcp-server-turn-your-ai-agents-into-geospatial-experts/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.carto.com/llms.txt
- group: other
  href: https://artifacts.apis.io/carto/privacy/carto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carto-privacy-policy.yml
created: '2025-01-08'
description: CARTO is a cloud-native location intelligence platform that lets developers and analysts build spatial applications directly on top of modern data warehouses (BigQuery, Snowflake, Redshift, Databricks). It exposes a Maps API for vector and tileset map data, an SQL API for spatial analytics, a Workflows API for executing no-code spatial pipelines, an Import API for data ingestion, and the Data Observatory for curated third-party spatial datasets — all backed by OAuth access tokens and API access tokens.
finops:
- has_sources: true
  method: derived
  name: Carto Finops
  primary_unit: ''
  service_category: ''
  slug: carto-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carto.png
jsonld:
- class_count: 0
  name: Carto Context
  property_count: 9
  slug: carto-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at docs.carto.com over HTTP.
  name: Carto MCP Server
  slug: carto
modified: '2026-05-19'
name: Carto
nav: Providers
network: true
overview: 'Carto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Jobs API, SQL API, and 8 more. Tagged areas include Location Intelligence, Geospatial, Mapping, GIS, and SQL.


  The Carto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Carto''s developer surface includes authentication, developer portal, getting-started guide, FAQ, engineering blog, pricing, support, and 24 more developer resources.'
plans:
- name: Carto Plans Pricing
  plan_count: 4
  slug: carto-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Carto Rate Limits
  slug: carto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Carto API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: carto-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.97
  coverage:
    artifact_dirs: 30
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 43.5
    discoverability: 66.7
    operational_transparency: 26.2
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/carto/carto-2026-06-20T174026.png
security:
- kind: authentication
  name: Carto Authentication
  slug: carto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Carto Domain Security
  slug: carto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 23
skills:
- name: carto-arcgis-migration
  slug: carto-arcgis-migration
- name: carto-basics
  slug: carto-basics
- name: carto-composite-scoring
  slug: carto-composite-scoring
- name: carto-connect-datawarehouse
  slug: carto-connect-datawarehouse
- name: carto-create-builder-maps
  slug: carto-create-builder-maps
- name: carto-create-workflow
  slug: carto-create-workflow
- name: carto-develop-app
  slug: carto-develop-app
- name: carto-explore-datawarehouse
  slug: carto-explore-datawarehouse
- name: carto-find-spatial-data
  slug: carto-find-spatial-data
- name: carto-geocoding
  slug: carto-geocoding
- name: carto-gwr
  slug: carto-gwr
- name: carto-hotspot-analysis
  slug: carto-hotspot-analysis
- name: carto-import-export-data
  slug: carto-import-export-data
- name: carto-manage-platform
  slug: carto-manage-platform
- name: carto-preview-builder-map
  slug: carto-preview-builder-map
- name: carto-query-datawarehouse
  slug: carto-query-datawarehouse
- name: carto-render-inline-map
  slug: carto-render-inline-map
- name: carto-routing-od-analysis
  slug: carto-routing-od-analysis
- name: carto-site-selection
  slug: carto-site-selection
- name: carto-spatial-autocorrelation
  slug: carto-spatial-autocorrelation
- name: carto-spatial-enrichment
  slug: carto-spatial-enrichment
- name: carto-territory-planning
  slug: carto-territory-planning
- name: carto-trade-area-analysis
  slug: carto-trade-area-analysis
slug: carto
tags:
- Location Intelligence
- Geospatial
- Mapping
- GIS
- SQL
- BigQuery
- Snowflake
- Data Warehouse
website: https://carto.com
---
