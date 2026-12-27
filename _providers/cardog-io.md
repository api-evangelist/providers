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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Cardog Agentic Access
  operation_count: 89
  slug: cardog-io-agentic-access
  summary_line: 89 operations · 7 acting
api_count: 1
apis:
- description: Remote MCP server that gives AI agents (Claude, Cursor, VS Code and other MCP clients) Cardog vehicle data as tools; requires a Cardog API key (anonymous initialize returns 401 "API key required").
  name: Cardog MCP Server
  slug: cardog-mcp-server
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Sessions and conversation history for the Cardog agent, and the threads it works on for an organization.
  name: Cardog Agent API
  slug: cardog-io-agent-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: 'US motor carriers: find one by name, DOT number or VIN, then read its record and vehicles.'
  name: Cardog Carriers API
  slug: cardog-io-carriers-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: EV charging stations near a point, from Open Charge Map (ODbL).
  name: Cardog Charging API
  slug: cardog-io-charging-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Look up a Japanese chassis number, or read one from a photo of the vehicle's plate.
  name: Cardog Chassis API
  slug: cardog-io-chassis-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: What a diagnostic trouble code means, for every make we cover.
  name: Cardog Dtc API
  slug: cardog-io-dtc-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Refs are the IDs every endpoint takes, such as `make:toyota`. Browse them, look one up, or turn free text into refs.
  name: Cardog Entities API
  slug: cardog-io-entities-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Tell us when we got a vehicle wrong.
  name: Cardog Feedback API
  slug: cardog-io-feedback-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Datasets built nightly for your organization, downloaded with an organization API key.
  name: Cardog Feeds API
  slug: cardog-io-feeds-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Fuel stations with current prices, and daily prices by area, in Canada.
  name: Cardog Fuel API
  slug: cardog-io-fuel-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: 'What happened to a vehicle: one kind of event per endpoint, each item with its source.'
  name: Cardog History API
  slug: cardog-io-history-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: A priced market group (instrument) is all live listings of one model year or one exact configuration. Find one and read its prices and history.
  name: Cardog Instruments API
  slug: cardog-io-instruments-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Who insures a motor carrier, and the carriers each insurer covers, from federal insurance filings.
  name: Cardog Insurers API
  slug: cardog-io-insurers-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Search vehicles for sale, count them, and break them down by make, model, price and more.
  name: Cardog Listings API
  slug: cardog-io-listings-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Places near a point (fuel stations, EV chargers and dealers), one ref per place.
  name: Cardog Locations API
  slug: cardog-io-locations-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Manufacturer part numbers by model year, linked to the manufacturer's official parts store.
  name: Cardog Parts API
  slug: cardog-io-parts-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Prices, your usage, the changelog and this OpenAPI spec.
  name: Cardog Platform API
  slug: cardog-io-platform-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: 'What an OEM publishes for a new vehicle in Canada, by province: trims and prices, lease and finance rates, residuals and incentives.'
  name: Cardog Programs API
  slug: cardog-io-programs-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Current asking prices for one or more priced market groups (instruments).
  name: Cardog Quotes API
  slug: cardog-io-quotes-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Recalls by VIN, make, model or model year, from regulators in each market.
  name: Cardog Recalls API
  slug: cardog-io-recalls-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Crash test ratings and owner complaints by model year.
  name: Cardog Safety API
  slug: cardog-io-safety-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Spec sheets for a model year or a build code, and the list of every spec attribute.
  name: Cardog Specs API
  slug: cardog-io-specs-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: The newest asking prices as we see them, and daily price history.
  name: Cardog Tape API
  slug: cardog-io-tape-api
- baseURL: https://api.cardog.app
  baseurl_source: declared
  description: Decode a VIN, then follow it to recalls, market data, listings and the window sticker.
  name: Cardog Vin API
  slug: cardog-io-vin-api
artifact_total: 44
common:
- group: agent
  href: https://artifacts.apis.io/cardog-io/agentic-access/cardog-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cardog-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cardog-io/rate-limits/cardog-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cardog-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cardog-io/plans/cardog-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cardog-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cardog-io/rules/cardog-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cardog-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cardog-io/json-ld/cardog-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cardog-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cardog-io/vocabulary/cardog-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cardog-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cardog-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cardog-io/data-model/cardog-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cardog-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cardog-io/changelog/cardog-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cardog-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cardog-io/conventions/cardog-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cardog-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cardog-io/conventions/cardog-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cardog-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://cardog.app/trust
- group: operate
  href: https://artifacts.apis.io/cardog-io/lifecycle/cardog-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cardog-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cardog-io/lifecycle/cardog-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cardog-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cardog-io/errors/cardog-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cardog-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cardog-io/conformance/cardog-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardog-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/cardog-io/overlays/cardog-io-mcp-tools-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cardog-io-mcp-tools-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cardog-io/llms/cardog-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardog-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cardog-io/mcp/cardog-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cardog-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cardog-io/mcp/cardog-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cardog-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cardog-io/well-known/cardog-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cardog-io-security.txt
- group: agent
  href: https://artifacts.apis.io/cardog-io/well-known/cardog-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardog-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cardog-io/hosts/cardog-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cardog-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardog-io/vendors/cardog-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cardog-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cardog-io/packages/cardog-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cardog-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cardog-io/packages/cardog-io-packages.yml
  title: ''
  type: Packages
  url: packages/cardog-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/cardog-io/authentication/cardog-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardog-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cardog.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cardog.app/developers
- group: docs
  title: ''
  type: Documentation
  url: https://cardog.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cardog.app/docs/reference/vin
- group: start
  title: ''
  type: GettingStarted
  url: https://cardog.app/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://cardog.app/contact
- group: company
  title: ''
  type: Blog
  url: https://cardog.app/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://cardog.app/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://cardog.app/pricing
- group: start
  title: ''
  type: Login
  url: https://cardog.app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cardog.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardog.app/privacy
- group: auth
  href: https://artifacts.apis.io/cardog-io/security/cardog-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cardog-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cardog-io/security/cardog-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cardog-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cardog-io/security/cardog-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardog-io-domain-security.yml
created: '2026-12-24'
description: Cardog is a vehicle data and automation platform that keeps one sourced record per vehicle. It decodes VINs, resolves text or a VIN to a permanent typed entity ref, prices vehicles against the live market, checks recalls, safety ratings and history, and reports fuel prices and stations. It serves dealers, lenders, insurers, manufacturers and governments through a REST API (v2), SDKs and an MCP server built for agents. The legacy cardog.io domain redirects to cardog.app.
image: https://cardog.app/apple-touch-icon.png
json_schemas:
- name: Chassis
  property_count: 7
  slug: cardog-io-chassis
- name: InsurerRead
  property_count: 14
  slug: cardog-io-insurer-read
- name: ListingDetail
  property_count: 20
  slug: cardog-io-listing-detail
- name: ProgramOffering
  property_count: 17
  slug: cardog-io-program-offering
- name: Safety
  property_count: 4
  slug: cardog-io-safety
- name: VinCrashes
  property_count: 4
  slug: cardog-io-vin-crashes
jsonld:
- class_count: 100
  name: Cardog Io Context
  property_count: 314
  slug: cardog-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server from Cardog. Each tool does one job ("what is this VIN", "what is this car worth") rather than mirroring one endpoint; all tools are read-only. Only resolve_entity takes fre
  name: Cardog MCP Server
  slug: cardog-mcp-server
modified: '2026-12-24'
name: Cardog
nav: Providers
network: true
overview: 'Cardog publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Agent API, Carriers API, Charging API, and 21 more. Tagged areas include Company, Automotive, Vehicle Data, VIN Decoding, and Vehicle Pricing.


  The Cardog catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cardog''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 35 more developer resources.'
plans:
- name: Cardog Plans Pricing
  plan_count: 5
  slug: cardog-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: Cardog Rate Limits
  slug: cardog-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Cardog API Rules
  rule_count: 70
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 20
  slug: cardog-io-rules
score:
  band: exemplar
  composite: 68.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.52
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 76.5
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cardog Authentication
  slug: cardog-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cardog Domain Security
  slug: cardog-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cardog Vulnerability Disclosure
  slug: cardog-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cardog Trust Center
  slug: cardog-io-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: check-vehicle-recalls
  slug: cardog-io-check-vehicle-recalls
  url: https://artifacts.apis.io/cardog-io/skills/cardog-io-check-vehicle-recalls.md
- name: identify-a-vehicle-from-vin
  slug: cardog-io-identify-a-vehicle-from-vin
  url: https://artifacts.apis.io/cardog-io/skills/cardog-io-identify-a-vehicle-from-vin.md
- name: price-a-vehicle
  slug: cardog-io-price-a-vehicle
  url: https://artifacts.apis.io/cardog-io/skills/cardog-io-price-a-vehicle.md
- name: vehicle-history-report
  slug: cardog-io-vehicle-history-report
  url: https://artifacts.apis.io/cardog-io/skills/cardog-io-vehicle-history-report.md
slug: cardog-io
tags:
- Company
- Automotive
- Vehicle Data
- VIN Decoding
- Vehicle Pricing
- Recalls
- Fuel Prices
- MCP
website: https://cardog.app/
---
