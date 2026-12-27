---
access_model:
  confidence: high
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 3
  name: Mapsource Agentic Access
  operation_count: 92
  slug: mapsource-io-agentic-access
  summary_line: 92 operations · 27 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mapsource.io
  baseurl_source: declared
  description: The account API from Mapsource — 11 operation(s) for account.
  name: Mapsource Account API
  slug: mapsource-io-account-api
- baseURL: https://api.mapsource.io
  baseurl_source: declared
  description: The cartography API from Mapsource — 14 operation(s) for cartography.
  name: Mapsource Cartography API
  slug: mapsource-io-cartography-api
- baseURL: https://api.mapsource.io
  baseurl_source: declared
  description: The compute API from Mapsource — 3 operation(s) for compute.
  name: Mapsource Compute API
  slug: mapsource-io-compute-api
- baseURL: https://api.mapsource.io
  baseurl_source: declared
  description: The delivery API from Mapsource — 5 operation(s) for delivery.
  name: Mapsource Delivery API
  slug: mapsource-io-delivery-api
- baseURL: https://api.mapsource.io
  baseurl_source: declared
  description: The discovery API from Mapsource — 16 operation(s) for discovery.
  name: Mapsource Discovery API
  slug: mapsource-io-discovery-api
- baseURL: https://api.mapsource.io
  baseurl_source: declared
  description: The meta API from Mapsource — 3 operation(s) for meta.
  name: Mapsource Meta API
  slug: mapsource-io-meta-api
- baseURL: https://api.mapsource.io
  baseurl_source: declared
  description: The navigation API from Mapsource — 6 operation(s) for navigation.
  name: Mapsource Navigation API
  slug: mapsource-io-navigation-api
- baseURL: https://api.mapsource.io
  baseurl_source: declared
  description: The terrain API from Mapsource — 3 operation(s) for terrain.
  name: Mapsource Terrain API
  slug: mapsource-io-terrain-api
- baseURL: https://api.mapsource.io
  baseurl_source: declared
  description: The weather API from Mapsource — 23 operation(s) for weather.
  name: Mapsource Weather API
  slug: mapsource-io-weather-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/mapsource-io/capabilities/mapsource-io-capability-edges.yml
  title: Mapsource Business Capability Map
  type: CapabilityMap
  url: capabilities/mapsource-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mapsource-io/agentic-access/mapsource-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mapsource-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mapsource-io/rate-limits/mapsource-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mapsource-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mapsource-io/plans/mapsource-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mapsource-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mapsource-io/rules/mapsource-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mapsource-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mapsource-io/json-ld/mapsource-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mapsource-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mapsource-io/vocabulary/mapsource-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mapsource-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mapsource-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mapsource-io/data-model/mapsource-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mapsource-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/mapsource-io/cli/mapsource-io-cli.yml
  title: ''
  type: CLI
  url: cli/mapsource-io-cli.yml
- group: design
  href: https://artifacts.apis.io/mapsource-io/conventions/mapsource-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mapsource-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mapsource-io/conventions/mapsource-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mapsource-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mapsource-io/authentication/mapsource-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mapsource-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/mapsource-io/errors/mapsource-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mapsource-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mapsource-io/conformance/mapsource-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mapsource-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mapsource-io/llms/mapsource-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mapsource-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mapsource-io/mcp/mapsource-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mapsource-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mapsource-io/well-known/mapsource-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mapsource-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mapsource-io/hosts/mapsource-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mapsource-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mapsource-io/vendors/mapsource-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mapsource-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mapsource.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://mapsource.io/status
- group: auth
  title: ''
  type: Security
  url: https://mapsource.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mapsource.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mapsource.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://mapsource.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://mapsource.io/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.mapsource.io
- group: docs
  title: ''
  type: APIReference
  url: https://mapsource.io/docs/reference
- group: auth
  href: https://artifacts.apis.io/mapsource-io/security/mapsource-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapsource-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mapsource.io/
created: '2026-11-17'
description: Mapsource provides hosted OpenStreetMap and geospatial APIs, offering Overpass queries, raster and vector basemaps, routing, travel‑time matrices, isochrones, map‑matching, route optimization, address and business search, terrain/elevation, weather data, spatial analysis, compute pipelines, and static map rendering. Their Managed Cloud Platform (MCP) gives developers a single API key and subscription to access a full geospatial stack, with pricing plans for various usage levels.
jsonld:
- class_count: 1
  name: Mapsource Io Context
  property_count: 1
  slug: mapsource-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mapsource.io.
  name: Mapsource MCP Server
  slug: mapsource-io-mcp-yml
modified: '2026-11-17'
name: Mapsource
nav: Providers
network: true
overview: 'Mapsource publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Cartography API, Compute API, and 6 more. Tagged areas include Geospatial, OpenStreetMap, Mapping, and Cloud.


  The Mapsource catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mapsource''s developer surface includes CLI, authentication, pricing, documentation, getting-started guide, API reference, and 25 more developer resources.'
plans:
- name: Mapsource Plans Pricing
  plan_count: 4
  slug: mapsource-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: Mapsource Rate Limits
  slug: mapsource-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Mapsource API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 7
  slug: mapsource-io-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.39
  coverage:
    artifact_dirs: 25
    catalog_earned: 64.8
    catalog_earned_first_party: 24.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 59.4
    developer_ergonomics: 55.2
    discoverability: 63.3
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mapsource-io/mapsource-io-2026-12-08T230229.png
security:
- kind: authentication
  name: Mapsource Authentication
  slug: mapsource-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Mapsource Domain Security
  slug: mapsource-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: mapsource-io-create-cartographic-style
  slug: mapsource-io-create-cartographic-style
  url: https://artifacts.apis.io/mapsource-io/skills/mapsource-io-create-cartographic-style.md
- name: mapsource-io-create-project-and-issue-key
  slug: mapsource-io-create-project-and-issue-key
  url: https://artifacts.apis.io/mapsource-io/skills/mapsource-io-create-project-and-issue-key.md
- name: mapsource-io-discover-places
  slug: mapsource-io-discover-places
  url: https://artifacts.apis.io/mapsource-io/skills/mapsource-io-discover-places.md
slug: mapsource-io
tags:
- Geospatial
- OpenStreetMap
- Mapping
- Cloud
website: https://mapsource.io/
---
