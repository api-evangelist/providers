---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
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
  score: 26.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.maproll.io
  baseurl_source: declared
  description: Renders static SVG and PNG maps from URL query parameters (GET /map.svg, /map.png) or from values posted as JSON or CSV (POST /render/map), including choropleths, markers, routes, labels, legends, the
  name: maproll Map API
  slug: maproll-map-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/maproll-io/plans/maproll-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maproll-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maproll-io/rules/maproll-io-rules.yml
  title: ''
  type: Spectral
  url: rules/maproll-io-rules.yml
- group: design
  href: https://artifacts.apis.io/maproll-io/json-ld/maproll-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maproll-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/maproll-io/vocabulary/maproll-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maproll-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/maproll-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/maproll-io/data-model/maproll-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maproll-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/maproll-io/changelog/maproll-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/maproll-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/maproll-io/conventions/maproll-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maproll-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/maproll-io/authentication/maproll-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maproll-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/maproll-io/lifecycle/maproll-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/maproll-io-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.maproll.io/healthz
- group: design
  href: https://artifacts.apis.io/maproll-io/lifecycle/maproll-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/maproll-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/maproll-io/errors/maproll-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/maproll-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/maproll-io/errors/maproll-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maproll-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maproll-io/conformance/maproll-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maproll-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/maproll-io/overlays/maproll-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/maproll-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/maproll-io/llms/maproll-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maproll-io-llms.txt
- group: build
  href: https://artifacts.apis.io/maproll-io/mcp/maproll-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/maproll-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/maproll-io/hosts/maproll-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/maproll-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/maproll-io/vendors/maproll-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/maproll-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/maproll-io/packages/maproll-io-packages.yml
  title: ''
  type: SDKs
  url: packages/maproll-io-packages.yml
- group: build
  href: https://artifacts.apis.io/maproll-io/packages/maproll-io-packages.yml
  title: ''
  type: Packages
  url: packages/maproll-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/maproll-io/security/maproll-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maproll-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.maproll.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.maproll.io/static-map-api/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.maproll.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.maproll.io/docs/api/get-map/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.maproll.io/docs/getting-started/quick-start/
- group: company
  title: ''
  type: Blog
  url: https://www.maproll.io/content/
- group: operate
  title: ''
  type: Support
  url: https://www.maproll.io/contact/
- group: start
  title: ''
  type: SignUp
  url: https://app.maproll.io/
- group: agent
  title: ''
  type: MCPServer
  url: https://www.maproll.io/mcp/
- group: build
  title: ''
  type: Examples
  url: https://www.maproll.io/examples/
- group: other
  title: ''
  type: X
  url: https://x.com/maproll_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCICDaracOmtI0m3tUiHlIwA
created: '2026-12-25'
description: maproll turns data into static maps from a single URL or a plain-English sentence. Its Map API renders production-ready SVG and PNG maps (choropleths, markers, routes, region labels, legends and branding) via GET /map.{svg,png} query parameters or by POSTing values as JSON or CSV, returning cached images that embed anywhere an image tag works with no JavaScript, SDK or tile server. It also offers an AI map builder for journalists, report writers and newsletters, and an MCP server (@maproll/mcp on npm) that lets Claude, Cursor, VS Code and other MCP clients build permanent, embeddable maproll map URLs.
image: https://files.micropage.sh/projects/71/7b4cd590-38f4-4ddd-a657-c13681dfe02e.png
json_schemas:
- name: PostRenderMapRequest
  property_count: 5
  slug: maproll-io-post-render-map-request
jsonld:
- class_count: 1
  name: Maproll Io Context
  property_count: 5
  slug: maproll-io-context
layout: provider
mcp_servers:
- description: ''
  name: maproll MCP Server
  slug: https-www-maproll-io-mcp
modified: '2026-12-25'
name: maproll
nav: Providers
network: true
overview: 'maproll is listed with 1 API on the [APIs.io](https://apis.io/) network: Map API. Tagged areas include Company, Maps, Static Maps, Data Visualization, and Choropleth.


  The maproll catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  maproll''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 28 more developer resources.'
plans:
- name: maproll Plans Pricing
  plan_count: 1
  slug: maproll-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: maproll Rate Limits
  slug: maproll-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: maproll API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: maproll-io-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 39.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.75
  coverage:
    artifact_dirs: 27
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 24.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: maproll Authentication
  slug: maproll-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: maproll Domain Security
  slug: maproll-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: render-map-from-posted-data
  slug: maproll-io-render-map-from-posted-data
  url: https://artifacts.apis.io/maproll-io/skills/maproll-io-render-map-from-posted-data.md
- name: render-map-from-url
  slug: maproll-io-render-map-from-url
  url: https://artifacts.apis.io/maproll-io/skills/maproll-io-render-map-from-url.md
slug: maproll-io
tags:
- Company
- Maps
- Static Maps
- Data Visualization
- Choropleth
- Geospatial
- MCP
- AI Agents
website: https://www.maproll.io/
---
