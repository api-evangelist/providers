---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Precip Agentic Access
  operation_count: 66
  slug: precip-agentic-access
  summary_line: 66 operations · 16 acting
api_count: 1
apis:
- description: 'Remote Model Context Protocol servers for AI assistants such as Claude, ChatGPT and Cursor: https://api.precip.ai/mcp (sign-in via OAuth or a personal API key; free and personal allowances, plus accou'
  name: Precip MCP Server
  slug: precip-mcp-server
- description: 'Append-only Icechunk/Zarr v3 archive of every real-time run of the precip-rate-v4 5-minute precipitation nowcast over CONUS, published 24 hours after initialization for independent evaluation; no API '
  name: Precip Nowcast Archive (Icechunk)
  slug: precip-nowcast-archive
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: Inspect your API plan capabilities and manage organizations
  name: Precip Account & Organizations API
  slug: precip-account-organizations-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: 'Create and manage threshold alert rules for your organization. Rules created via the API are webhook-only by default (`delivery_medium: "webhook"`) and deliver signed `threshold_rule.triggered` events'
  name: Precip Alert Rules API
  slug: precip-alert-rules-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: 'Endpoints for hourly atmospheric variables: temperature, humidity, pressure, wind, clouds'
  name: Precip Atmospheric Data API
  slug: precip-atmospheric-data-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: Bulk data export for multiple locations
  name: Precip Bulk Export API
  slug: precip-bulk-export-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: Embeddable UI components for web integration
  name: Precip Embed Widgets API
  slug: precip-embed-widgets-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: Single-call weather forecast with hourly and daily values
  name: Precip Forecast API
  slug: precip-forecast-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: Map tile and visualization services
  name: Precip Map Services API
  slug: precip-map-services-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: Model Context Protocol server endpoints for AI tool integration
  name: Precip MCP Servers API
  slug: precip-mcp-servers-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: Pay-per-use endpoints using the x402 protocol (no API key required)
  name: Precip Pay-per-use (x402) API
  slug: precip-pay-per-use-x402-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: Endpoints for retrieving precipitation measurements and forecasts
  name: Precip Precipitation Data API
  slug: precip-precipitation-data-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: Read, add, and delete the locations saved in your Precip account or organization
  name: Precip Saved Locations API
  slug: precip-saved-locations-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: Endpoints for soil moisture and temperature data
  name: Precip Soil Data API
  slug: precip-soil-data-api
- baseURL: https://api.precip.ai
  baseurl_source: declared
  description: Get a signed HTTPS request when a threshold rule of your organization fires
  name: Precip Webhooks API
  slug: precip-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Precip Webhooks
  slug: precip-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/precip/llms/precip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/precip-llms.txt
- group: agent
  href: https://artifacts.apis.io/precip/agentic-access/precip-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/precip-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/precip/rate-limits/precip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/precip-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/precip/plans/precip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/precip-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/precip/rules/precip-rules.yml
  title: ''
  type: Spectral
  url: rules/precip-rules.yml
- group: design
  href: https://artifacts.apis.io/precip/json-ld/precip-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/precip-context.jsonld
- group: design
  href: https://artifacts.apis.io/precip/vocabulary/precip-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/precip-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/precip/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/precip/asyncapi/precip-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/precip-webhooks.yml
- group: design
  href: https://artifacts.apis.io/precip/data-model/precip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/precip-data-model.yml
- group: design
  href: https://artifacts.apis.io/precip/components/precip-components.yml
  title: ''
  type: Components
  url: components/precip-components.yml
- group: design
  href: https://artifacts.apis.io/precip/conventions/precip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/precip-conventions.yml
- group: auth
  href: https://artifacts.apis.io/precip/authentication/precip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/precip-authentication.yml
- group: design
  href: https://artifacts.apis.io/precip/lifecycle/precip-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/precip-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/precip/errors/precip-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/precip-error-codes.yml
- group: design
  href: https://artifacts.apis.io/precip/errors/precip-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/precip-problem-types.yml
- group: design
  href: https://artifacts.apis.io/precip/conformance/precip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/precip-conformance.yml
- group: other
  href: https://artifacts.apis.io/precip/overlays/precip-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/precip-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/precip/mcp/precip-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/precip-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/precip/mcp/precip-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/precip-mcp.yml
- group: agent
  href: https://artifacts.apis.io/precip/well-known/precip-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/precip-well-known.yml
- group: other
  href: https://artifacts.apis.io/precip/hosts/precip-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/precip-hosts.yml
- group: build
  href: https://artifacts.apis.io/precip/integrations/precip-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/precip-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/precip/vendors/precip-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/precip-vendors.yml
- group: auth
  href: https://artifacts.apis.io/precip/security/precip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/precip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://precip.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://precip.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.precip.ai/overview
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.precip.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.precip.ai/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://api-docs.precip.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://precip.ai/support
- group: company
  title: ''
  type: Blog
  url: https://precip.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getprecip
- group: start
  title: ''
  type: Login
  url: https://app.precip.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://precip.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://precip.ai/privacy
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/32676802-d9015bc3-6852-4b2e-a834-1beb5edada5a?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D32676802-d9015bc3-6852-4b2e-a834-1beb5edada5a%26entityType%3Dcollection%26workspaceId%3Ded6054d6-9313-456d-8f4c-ddf8b0a33325
created: '2026-12-23'
description: Precip (Precipitation Inc., precip.ai) is a hyper-local weather intelligence company that measures what actually fell using radar, quality-controlled gauges and machine learning, with no physical gauges required. Its developer platform exposes observed and forecast precipitation, soil moisture and temperature, atmospheric variables, raster map tiles for Mapbox/Leaflet/ArcGIS/QGIS, embeddable widgets, threshold alert rules with signed webhooks, bulk exports, remote MCP servers for AI assistants, and pay-per-use access over the x402 stablecoin protocol. Backed by Y Combinator.
image: https://precip.ai/images/brand/og-default.png
json_schemas:
- name: AlertRule
  property_count: 23
  slug: precip-alert-rule
- name: FeatureCollection[HourlyProperties]
  property_count: 2
  slug: precip-feature-collection-hourly-relative-humidity-properties
- name: FeatureCollection[HourlyProperties]
  property_count: 2
  slug: precip-feature-collection-hourly-specific-humidity-properties
- name: PrecipSinceResponse
  property_count: 3
  slug: precip-precip-since-response
- name: WebhookDelivery
  property_count: 14
  slug: precip-webhook-delivery
- name: WebhookEndpoint
  property_count: 13
  slug: precip-webhook-endpoint
jsonld:
- class_count: 52
  name: Precip Context
  property_count: 105
  slug: precip-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.precip.ai requiring OAuth; 35 tools listed.
  name: Precip MCP servers
  slug: precip-mcp-server-x402
modified: '2026-12-23'
name: Precip
nav: Providers
network: true
overview: 'Precip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account & Organizations API, Alert Rules API, Atmospheric Data API, and 12 more. Tagged areas include Company, Weather, Precipitation, Climate, and Agriculture.


  The Precip catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Precip''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, engineering blog, and 31 more developer resources.'
plans:
- name: Precip Plans Pricing
  plan_count: 7
  slug: precip-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 9
  name: Precip Rate Limits
  slug: precip-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Precip API Rules
  rule_count: 66
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 8
  slug: precip-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.06
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.5
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Precip Authentication
  slug: precip-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Precip Domain Security
  slug: precip-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 7
skills:
- name: precip-account-org-task
  slug: precip-account-org-task
  url: https://artifacts.apis.io/precip/skills/precip-account-org-task.md
- name: precip-bulk-precip-since
  slug: precip-bulk-precip-since
  url: https://artifacts.apis.io/precip/skills/precip-bulk-precip-since.md
- name: precip-create-and-retrieve-alert-rule
  slug: precip-create-and-retrieve-alert-rule
  url: https://artifacts.apis.io/precip/skills/precip-create-and-retrieve-alert-rule.md
- name: precip-rainfall-lookup
  slug: precip-rainfall-lookup
  url: https://artifacts.apis.io/precip/skills/precip-rainfall-lookup.md
- name: precip-retrieve-precipitation-since
  slug: precip-retrieve-precipitation-since
  url: https://artifacts.apis.io/precip/skills/precip-retrieve-precipitation-since.md
- name: precip-threshold-alerts
  slug: precip-threshold-alerts
  url: https://artifacts.apis.io/precip/skills/precip-threshold-alerts.md
- name: precip-x402-pay-per-use
  slug: precip-x402-pay-per-use
  url: https://artifacts.apis.io/precip/skills/precip-x402-pay-per-use.md
slug: precip
tags:
- Company
- Weather
- Precipitation
- Climate
- Agriculture
- Geospatial
- Soil Moisture
- MCP
- x402
- Webhook
website: https://precip.ai
---
