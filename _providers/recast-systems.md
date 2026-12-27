---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Recast Systems Agentic Access
  operation_count: 63
  slug: recast-systems-agentic-access
  summary_line: 63 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://woof.recastsystems.com/api/v1
  baseurl_source: declared
  description: Runs delivered to your own storage bucket as they are written.
  name: Recast Systems Delivery API
  slug: recast-systems-delivery-api
- baseURL: https://woof.recastsystems.com/api/v1
  baseurl_source: declared
  description: Your API keys, from a signed-in browser session.
  name: Recast Systems Keys API
  slug: recast-systems-keys-api
- baseURL: https://woof.recastsystems.com/api/v1
  baseurl_source: declared
  description: 'Read-only public data: current forecasts, storms and follow targets.'
  name: Recast Systems Public API
  slug: recast-systems-public-api
- baseURL: https://woof.recastsystems.com/api/v1
  baseurl_source: declared
  description: 'Your runs: quote, launch, follow, cancel, download.'
  name: Recast Systems Runs API
  slug: recast-systems-runs-api
- baseURL: https://woof.recastsystems.com/api/v1
  baseurl_source: declared
  description: 'Live setups: what forecasters and models see coming, each with a recommended run.'
  name: Recast Systems Setups API
  slug: recast-systems-setups-api
artifact_total: 22
asyncapis:
- description: ''
  name: Recast Systems Webhooks
  slug: recast-systems-webhooks
common:
- group: build
  href: https://artifacts.apis.io/recast-systems/integrations/recast-systems-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/recast-systems-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/recast-systems/agentic-access/recast-systems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recast-systems-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/recast-systems/rate-limits/recast-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/recast-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/recast-systems/plans/recast-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recast-systems-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recast-systems/rules/recast-systems-rules.yml
  title: ''
  type: Spectral
  url: rules/recast-systems-rules.yml
- group: design
  href: https://artifacts.apis.io/recast-systems/json-ld/recast-systems-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recast-systems-context.jsonld
- group: design
  href: https://artifacts.apis.io/recast-systems/vocabulary/recast-systems-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recast-systems-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/recast-systems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/recast-systems/asyncapi/recast-systems-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/recast-systems-webhooks.yml
- group: design
  href: https://artifacts.apis.io/recast-systems/data-model/recast-systems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recast-systems-data-model.yml
- group: build
  href: https://artifacts.apis.io/recast-systems/cli/recast-systems-cli.yml
  title: ''
  type: CLI
  url: cli/recast-systems-cli.yml
- group: operate
  href: https://artifacts.apis.io/recast-systems/changelog/recast-systems-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/recast-systems-changelog.yml
- group: design
  href: https://artifacts.apis.io/recast-systems/conventions/recast-systems-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/recast-systems-conventions.yml
- group: design
  href: https://artifacts.apis.io/recast-systems/conventions/recast-systems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recast-systems-conventions.yml
- group: operate
  href: https://artifacts.apis.io/recast-systems/lifecycle/recast-systems-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/recast-systems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/recast-systems/lifecycle/recast-systems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/recast-systems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/recast-systems/errors/recast-systems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recast-systems-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recast-systems/conformance/recast-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recast-systems-conformance.yml
- group: other
  href: https://artifacts.apis.io/recast-systems/overlays/recast-systems-woof-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/recast-systems-woof-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/recast-systems/llms/recast-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recast-systems-llms.txt
- group: build
  href: https://artifacts.apis.io/recast-systems/mcp/recast-systems-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/recast-systems-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/recast-systems/mcp/recast-systems-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recast-systems-mcp.yml
- group: other
  href: https://artifacts.apis.io/recast-systems/hosts/recast-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/recast-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/recast-systems/vendors/recast-systems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/recast-systems-vendors.yml
- group: build
  href: https://artifacts.apis.io/recast-systems/packages/recast-systems-packages.yml
  title: ''
  type: SDKs
  url: packages/recast-systems-packages.yml
- group: build
  href: https://artifacts.apis.io/recast-systems/packages/recast-systems-packages.yml
  title: ''
  type: Packages
  url: packages/recast-systems-packages.yml
- group: auth
  href: https://artifacts.apis.io/recast-systems/authentication/recast-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recast-systems-authentication.yml
- group: auth
  href: https://artifacts.apis.io/recast-systems/security/recast-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recast-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.recastsystems.com
- group: docs
  title: ''
  type: Documentation
  url: https://woof.recastsystems.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://woof.recastsystems.com/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://woof.recastsystems.com/docs/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/recastsystems
- group: operate
  title: ''
  type: Support
  url: https://www.recastsystems.com/weather-app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.recastsystems.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.recastsystems.com/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.recastsystems.com/weather-app/support
- group: other
  title: ''
  type: NoticeAndAction
  url: https://www.recastsystems.com/weather-app/support
- group: company
  title: ''
  type: Careers
  url: https://www.recastsystems.com/careers
created: '2026-12-23'
description: 'Recast Systems measures, models, and modifies the weather: it flies cloud-seeding operations across Texas, New Mexico and Puerto Rico, breeds biological ice-nucleating seeding materials, builds atmospheric sensors, and develops GPU weather models. Its WOOF platform runs WRF-ARW- and MPAS-class simulations on GPUs, published as open-source Python packages (recast-woof, gpuwm) and as a hosted, pay-per-run WOOF API for quoting, launching and downloading weather simulations and reading public city forecasts. Recast also ships Recast Radar Tools and the Recast Weather iOS app.'
image: https://www.recastsystems.com/og/recast-globe-wordmark.png?v=2
json_schemas:
- name: CreateRunRequest
  property_count: 9
  slug: recast-systems-create-run-request
- name: EstimateResponse
  property_count: 14
  slug: recast-systems-estimate-response
- name: EstimateRunRequest
  property_count: 4
  slug: recast-systems-estimate-run-request
- name: FollowTargetsResponse
  property_count: 13
  slug: recast-systems-follow-targets-response
- name: Setup
  property_count: 32
  slug: recast-systems-setup
- name: UsageResponse
  property_count: 12
  slug: recast-systems-usage-response
jsonld:
- class_count: 55
  name: Recast Systems Context
  property_count: 252
  slug: recast-systems-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 18 tools listed.
  name: ArWen MCP server (arwen-mcp)
  slug: arwen-mcp-server-arwen-mcp
modified: '2026-12-23'
name: Recast Systems
nav: Providers
network: true
overview: 'Recast Systems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Delivery API, Keys API, Public API, and 2 more. Tagged areas include Company, Weather, Weather Modification, Cloud Seeding, and Numerical Weather Prediction.


  The Recast Systems catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Recast Systems'' developer surface includes CLI, changelog, authentication, documentation, API reference, pricing, support, and 32 more developer resources.'
plans:
- name: Recast Systems Plans Pricing
  plan_count: 1
  slug: recast-systems-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 10
  name: Recast Systems Rate Limits
  slug: recast-systems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Recast Systems API Rules
  rule_count: 55
  severity_counts:
    error: 40
    hint: 0
    info: 6
    warn: 9
  slug: recast-systems-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.76
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 50.6
    discoverability: 71.7
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Recast Systems Authentication
  slug: recast-systems-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Recast Systems Domain Security
  slug: recast-systems-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: recast-systems-public-forecasts
  slug: recast-systems-public-forecasts
  url: https://artifacts.apis.io/recast-systems/skills/recast-systems-public-forecasts.md
- name: recast-systems-run-weather-simulation
  slug: recast-systems-run-weather-simulation
  url: https://artifacts.apis.io/recast-systems/skills/recast-systems-run-weather-simulation.md
slug: recast-systems
tags:
- Company
- Weather
- Weather Modification
- Cloud Seeding
- Numerical Weather Prediction
- GPU
- Forecasting
- Open Source
website: https://www.recastsystems.com
---
