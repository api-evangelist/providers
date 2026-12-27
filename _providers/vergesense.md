---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.vergesense.com
  baseurl_source: declared
  description: The Buildings API from VergeSense — 3 operation(s) for buildings.
  name: VergeSense Buildings API
  phrasing_intents:
  - id: buildings-1
    intent: List buildings with data
    question: Which buildings does VergeSense have occupancy data for?
  - id: buildings-2
    intent: Get a building's sensor hierarchy
    question: How do I see the sensor hierarchy of a building?
  - id: buildingsbuilding_ref_idhistory
    intent: Get a building's occupancy history
    question: How has occupancy changed in a building over time?
  phrasing_ops: 3
  slug: vergesense-buildings-api
- baseURL: https://api.vergesense.com
  baseurl_source: declared
  description: The Hardware API from VergeSense — 2 operation(s) for hardware.
  name: VergeSense Hardware API
  phrasing_intents:
  - id: hardware_sensors
    intent: List hardware sensors
    question: Which sensors are installed in a building?
  - id: hardware_gateways
    intent: List hardware gateways
    question: Which gateways are deployed in a building?
  phrasing_ops: 2
  slug: vergesense-hardware-api
- baseURL: https://api.vergesense.com
  baseurl_source: declared
  description: The Metrics API from VergeSense — 13 operation(s) for metrics.
  name: VergeSense Metrics API
  phrasing_intents:
  - id: metrics_hourly_spaces
    intent: List hourly metrics for spaces
    question: What was the hourly headcount in each room last month?
  - id: metrics_hourly_floors
    intent: List hourly metrics for floors
    question: Which floors had the most hourly activity in a given week?
  - id: metrics_hourly_buildings
    intent: List hourly metrics for buildings
    question: What are the hourly aggregated metrics for entire buildings?
  - id: metrics-hourly-neighborhoods
    intent: List hourly metrics for neighborhoods
    question: Which neighborhoods had the highest hourly headcount?
  - id: get_metricsaggregatebuildings{building_id}
    intent: Get aggregated metrics for a building
    question: What are the aggregated metrics for one building over a date range?
  - id: get_metricsaggregatefloors
    intent: Get aggregated metrics for one floor
    question: What are a floor's aggregated metrics for a selected date range?
  - id: get_metricsaggregatespace
    intent: Get aggregated metrics for one space
    question: What are the aggregated metrics for a single conference room?
  - id: get_metricsaggregateneighborhoods
    intent: Get aggregated metrics for a neighborhood
    question: What are the aggregate metrics for a neighborhood over a date range?
  phrasing_ops: 13
  slug: vergesense-metrics-api
- baseURL: https://api.vergesense.com
  baseurl_source: declared
  description: The Predict API from VergeSense — 3 operation(s) for predict.
  name: VergeSense Predict API
  phrasing_intents:
  - id: post_predict-space-usage
    intent: Predict how many people will use given spaces
    question: How many people will occupy a set of spaces on a floor?
  - id: post_predict-space-shortage
    intent: Predict when people will be unable to find a space
    question: At what attendance level will people start being unable to find a desk?
  - id: post_predict-normalized-space-type-distribution
    intent: Get occupancy histograms by space type
    question: What does the normalized occupancy distribution look like for each space type?
  phrasing_ops: 3
  slug: vergesense-predict-api
- baseURL: https://api.vergesense.com
  baseurl_source: declared
  description: The Sensors API from VergeSense — 3 operation(s) for sensors.
  name: VergeSense Sensors API
  phrasing_intents:
  - id: sensors-1
    intent: List all sensors in the account
    question: Which sensors are in my account?
  - id: sensorsstate
    intent: Get the current state of sensors
    question: What is the current state of my sensors?
  - id: sensorshistory
    intent: Get sensor history over a date range
    question: What has each sensor been doing over a period?
  phrasing_ops: 3
  slug: vergesense-sensors-api
- baseURL: https://api.vergesense.com
  baseurl_source: declared
  description: The Spaces API from VergeSense — 4 operation(s) for spaces.
  name: VergeSense Spaces API
  phrasing_intents:
  - id: spaces-1
    intent: List spaces and their recent sensor reports
    question: Which spaces in a building sent recent sensor readings?
  - id: spaces_detections
    intent: List detections for spaces on a given day
    question: How many people were detected in a space on a particular day?
  - id: spaces_thresholds_crossings
    intent: List space sensor threshold crossings
    question: What threshold crossings happened in a building on a given day?
  - id: space_types
    intent: List space types
    question: What space types can I filter spaces by?
  phrasing_ops: 4
  slug: vergesense-spaces-api
- baseURL: https://api.vergesense.com
  baseurl_source: declared
  description: The Webhooks API from VergeSense — 6 operation(s) for webhooks.
  name: VergeSense Webhooks API
  phrasing_intents:
  - id: webhooks-1
    intent: Create a webhook
    question: How do I get sensor reports pushed to a URL when a space is occupied?
  - id: webhooks
    intent: List all webhooks
    question: Which webhooks are configured on my account?
  - id: webhooksidenable
    intent: Enable a webhook
    question: How do I turn on a webhook that was disabled?
  - id: webhooksiddisable
    intent: Disable a webhook
    question: How do I pause a webhook temporarily?
  - id: webhookssetup
    intent: List available webhook types
    question: What webhook types can I set up?
  - id: webhooksid
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: webhooksid-1
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: webhooksidlogs
    intent: View a webhook's delivery logs
    question: Did my webhook deliver its payload to my server?
  phrasing_ops: 8
  slug: vergesense-webhooks-api
artifact_total: 19
asyncapis:
- description: ''
  name: Vergesense Webhooks
  slug: vergesense-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vergesense/capabilities/vergesense-capability-edges.yml
  title: VergeSense Business Capability Map
  type: CapabilityMap
  url: capabilities/vergesense-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/vergesense/overlays/vergesense-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vergesense-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.vergesense.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vergesense.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://vergesense.readme.io/reference/reference-getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://vergesense.readme.io/reference/buildings-1
- group: start
  title: ''
  type: GettingStarted
  url: https://vergesense.readme.io/reference/reference-getting-started
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/6835591/2s9Y5Wx3QL
- group: operate
  title: ''
  type: ChangeLog
  url: https://headwayapp.co/vergesense-changelog/
- group: company
  title: ''
  type: Blog
  url: https://www.vergesense.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://support.vergesense.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://cloud.vergesense.com/
- group: start
  title: ''
  type: Login
  url: https://cloud.vergesense.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vergesense.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vergesense.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vergesense
- group: auth
  href: https://artifacts.apis.io/vergesense/authentication/vergesense-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vergesense-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vergesense/scopes/vergesense-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vergesense-scopes.yml
- group: operate
  href: https://artifacts.apis.io/vergesense/rate-limits/vergesense-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vergesense-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vergesense/errors/vergesense-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vergesense-problem-types.yml
- group: build
  href: https://artifacts.apis.io/vergesense/examples/vergesense-api-examples.json
  title: ''
  type: Examples
  url: examples/vergesense-api-examples.json
- group: design
  href: https://artifacts.apis.io/vergesense/conventions/vergesense-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vergesense-conventions.yml
- group: design
  href: https://artifacts.apis.io/vergesense/lifecycle/vergesense-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vergesense-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vergesense/lifecycle/vergesense-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vergesense-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vergesense/changelog/vergesense-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vergesense-changelog.yml
- group: design
  href: https://artifacts.apis.io/vergesense/conformance/vergesense-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vergesense-conformance.yml
- group: design
  href: https://artifacts.apis.io/vergesense/data-model/vergesense-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vergesense-data-model.yml
- group: design
  href: https://artifacts.apis.io/vergesense/asyncapi/vergesense-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vergesense-webhooks.yml
- group: build
  href: https://artifacts.apis.io/vergesense/packages/vergesense-packages.yml
  title: ''
  type: Packages
  url: packages/vergesense-packages.yml
- group: commercial
  href: https://artifacts.apis.io/vergesense/plans/vergesense-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vergesense-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vergesense/llms/vergesense-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vergesense-llms.txt
- group: agent
  href: https://artifacts.apis.io/vergesense/well-known/vergesense-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vergesense-well-known.yml
- group: agent
  href: https://artifacts.apis.io/vergesense/mcp/vergesense-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vergesense-mcp.yml
- group: build
  href: https://artifacts.apis.io/vergesense/mcp/vergesense-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/vergesense-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vergesense/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/vergesense/security/vergesense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vergesense-domain-security.yml
- group: other
  href: https://artifacts.apis.io/vergesense/privacy/vergesense-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vergesense-privacy-policy.yml
created: '2026-09-02'
description: VergeSense is the occupancy intelligence platform for corporate real estate and workplace teams. It combines first-party AI-powered area, entryway and infinity sensors with a cloud analytics platform (Meridian, including a Large Spatial Model) to measure how buildings, floors, neighborhoods and individual spaces are actually used. The public VergeSense API is a key-authenticated REST surface at api.vergesense.com covering buildings, floors, spaces, space types, detections, threshold crossings, hourly and aggregate occupancy metrics, hardware inventory (sensors and gateways), a Predict API built on the Large Spatial Model, and a fully managed webhook subscription surface that pushes space_report, space_availability and motion_detected events to customer endpoints. Collection responses follow the JSON:API specification, timestamps are ISO 8601, and the API is date-versioned (YYYY-MM-DD) via the vs-version request header. VergeSense also operates an OAuth-protected remote MCP server
  at mcp.vergesense.com for agent access.
examples:
- key_count: 3
  name: VergeSense Api Examples
  slug: vergesense-api-examples
finops:
- has_sources: true
  method: derived
  name: VergeSense Finops
  primary_unit: ''
  service_category: ''
  slug: vergesense-finops
  template: true
image: https://www.vergesense.com/hubfs/assets/logo/vergesense-logo--color.png
layout: provider
mcp_servers:
- description: 'VergeSense operates a first-party remote MCP server on its own dedicated subdomain. It is not a derived candidate: an anonymous JSON-RPC POST of tools/list returns HTTP 401 with an RFC 9728 WWW-Authen'
  name: VergeSense MCP Server
  slug: vergesense-mcp-server
modified: '2026-09-02'
name: VergeSense
nav: Providers
network: true
overview: 'VergeSense publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Buildings API, Hardware API, Metrics API, and 4 more. Tagged areas include Occupancy Intelligence, Workplace Analytics, Corporate Real Estate, PropTech, and IoT Sensors.


  The VergeSense catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  VergeSense''s developer surface includes documentation, API reference, getting-started guide, changelog, engineering blog, support, signup flow, and 30 more developer resources.'
plans:
- name: VergeSense Plans Pricing
  plan_count: 0
  slug: vergesense-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: VergeSense Rate Limits
  slug: vergesense-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: VergeSense API Rules
  rule_count: 44
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 8
  slug: vergesense-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.8
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 65.0
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 52.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vergesense/vergesense-2026-10-11T132850.png
security:
- kind: authentication
  name: VergeSense Authentication
  slug: vergesense-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: VergeSense Domain Security
  slug: vergesense-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: vergesense-manage-event-webhook
  slug: vergesense-manage-event-webhook
  url: https://artifacts.apis.io/vergesense/skills/vergesense-manage-event-webhook.md
- name: vergesense-portfolio-utilization-report
  slug: vergesense-portfolio-utilization-report
  url: https://artifacts.apis.io/vergesense/skills/vergesense-portfolio-utilization-report.md
- name: vergesense-predict-space-demand
  slug: vergesense-predict-space-demand
  url: https://artifacts.apis.io/vergesense/skills/vergesense-predict-space-demand.md
slug: vergesense
tags:
- Occupancy Intelligence
- Workplace Analytics
- Corporate Real Estate
- PropTech
- IoT Sensors
- Building Data
- Space Utilization
- Facilities Management
- Smart Buildings
- Webhook
- MCP
- JSON:API
website: https://www.vergesense.com/
---
