---
access_model:
  confidence: medium
  gated_conflict: 'x-api-posture: private but 25 published API entries'
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-20'
api_count: 1
apis:
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The Auth API from ev.energy — 1 operation(s) for auth.
  name: ev.energy Auth API
  slug: ev-energy-auth-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The Boundary Meters API from ev.energy — 8 operation(s) for boundary meters.
  name: ev.energy Boundary Meters API
  slug: ev-energy-boundary-meters-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with carbon intensity data.
  name: ev.energy Carbon API
  slug: ev-energy-carbon-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints related to records of charging. See [Understanding charging data](docs/understanding/charging_sessions.md) for how charging sessions (plug-in episodes), charging sub-sessions (per-mode segme
  name: ev.energy Charging Sessions API
  slug: ev-energy-charging-sessions-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The CT Clamps API from ev.energy — 4 operation(s) for ct clamps.
  name: ev.energy CT Clamps API
  slug: ev-energy-ct-clamps-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Endpoints for interacting with EVSEs.
  name: ev.energy EVS Es API
  slug: ev-energy-evses-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The Grid API from ev.energy — 3 operation(s) for grid.
  name: ev.energy Grid API
  slug: ev-energy-grid-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The HEM Systems API from ev.energy — 4 operation(s) for hem systems.
  name: ev.energy HEM Systems API
  slug: ev-energy-hem-systems-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with home batteries.
  name: ev.energy Home Batteries API
  slug: ev-energy-home-batteries-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for communicating notifications.
  name: ev.energy Notifications API
  slug: ev-energy-notifications-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints related to incentivised charging programs.
  name: ev.energy Programs API
  slug: ev-energy-programs-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with rebates.
  name: ev.energy Rebates API
  slug: ev-energy-rebates-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: The Reference Data API from ev.energy — 2 operation(s) for reference data.
  name: ev.energy Reference Data API
  slug: ev-energy-reference-data-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Geographic regions and region groups used for program eligibility and tariffs.
  name: ev.energy Regions API
  slug: ev-energy-regions-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The root endpoint which lists all the top-level collections.
  name: ev.energy Root API
  slug: ev-energy-root-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with sites containing multiple EVSEs.
  name: ev.energy Sites API
  slug: ev-energy-sites-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with solar arrays and inverters.
  name: ev.energy Solar API
  slug: ev-energy-solar-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with solar forecasts and their logs.
  name: ev.energy Solar Forecasts API
  slug: ev-energy-solar-forecasts-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with user subscriptions.
  name: ev.energy Subscriptions API
  slug: ev-energy-subscriptions-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with customer support tickets.
  name: ev.energy Support Tickets API
  slug: ev-energy-support-tickets-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints related to energy suppliers and their tariffs.
  name: ev.energy Tariffs API
  slug: ev-energy-tariffs-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with users.
  name: ev.energy Users API
  slug: ev-energy-users-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for interacting with vehicles.
  name: ev.energy Vehicles API
  slug: ev-energy-vehicles-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for virtual power plant - dispatch coordination and reporting.
  name: ev.energy VPP API
  slug: ev-energy-vpp-api
- baseURL: https://api.ev.energy/v2
  baseurl_source: declared
  description: Endpoints for configuring and managing webhooks.
  name: ev.energy Webhooks API
  slug: ev-energy-webhooks-api
artifact_total: 38
asyncapis:
- description: ''
  name: Ev Energy Webhooks
  slug: ev-energy-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/ev-energy/rate-limits/ev-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ev-energy-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/ev-energy/capabilities/ev-energy-capability-edges.yml
  title: ev.energy Business Capability Map
  type: CapabilityMap
  url: capabilities/ev-energy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ev-energy/overlays/ev-energy-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ev-energy-api-v2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.ev.energy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.ev.energy/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.ev.energy/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developers.ev.energy/ev.energy-api-v2
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.ev.energy/docs/intro
- group: operate
  title: ''
  type: Support
  url: https://support.ev.energy/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.ev.energy/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ev-energy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ev.energy/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ev.energy/privacy
- group: commercial
  href: https://artifacts.apis.io/ev-energy/plans/ev-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ev-energy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ev-energy/llms/ev-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ev-energy-llms.txt
- group: agent
  href: https://artifacts.apis.io/ev-energy/mcp/ev-energy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ev-energy-mcp.yml
- group: build
  href: https://artifacts.apis.io/ev-energy/mcp/ev-energy-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ev-energy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ev-energy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ev-energy/well-known/ev-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ev-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ev-energy/well-known/ev-energy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ev-energy-security.txt
- group: auth
  href: https://artifacts.apis.io/ev-energy/security/ev-energy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ev-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ev-energy/security/ev-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ev-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ev-energy/security/ev-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ev-energy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ev-energy/terms/ev-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ev-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ev-energy/privacy/ev-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ev-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ev-energy/eligibility/ev-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ev-energy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ev-energy/ai-preferences/ev-energy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ev-energy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ev-energy/data-license/ev-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ev-energy-data-license.yml
created: '2026-08-12'
description: ev.energy is a London- and Palo-Alto-based smart electric-vehicle charging platform. Its cloud software connects EV drivers, vehicles, EVSEs (chargers), home batteries, solar inverters and utility programs so charging can be shifted to cheaper, greener periods and aggregated as grid flexibility. The company operates a consumer driver app across the UK, EU, US and Canada, a white-label platform for utilities and e-mobility businesses, an EV Flex virtual power plant product, and the Smart Charge API — a public OpenAPI 3.1 REST contract at api.ev.energy covering vehicles, EVSEs, charging sessions, schedules, tariffs, solar, home batteries, VPP dispatch, rebates and utility program enrollment.
finops:
- has_sources: true
  method: derived
  name: ev.energy Finops
  primary_unit: ''
  service_category: ''
  slug: ev-energy-finops
  template: true
image: https://cdn.prod.website-files.com/6278ea1f9c10c9550411fdd7/627a9ce3111e36661da5018c_ev-logo-256px.png
layout: provider
mcp_servers:
- description: Remote MCP server at developers.ev.energy; 6 tools listed.
  name: ev.energy API Docs MCP Server
  slug: ev-energy-api-docs-mcp-server
modified: '2026-08-12'
name: ev.energy
nav: Providers
network: true
overview: 'ev.energy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Auth API, Boundary Meters API, Carbon API, and 22 more. Tagged areas include Company, Energy, Electric Vehicles, EV Charging, and Smart Charging.


  The ev.energy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ev.energy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 23 more developer resources.'
plans:
- name: ev.energy Plans Pricing
  plan_count: 0
  slug: ev-energy-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: ev.energy Rate Limits
  slug: ev-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: ev.energy API Rules
  rule_count: 76
  severity_counts:
    error: 53
    hint: 0
    info: 5
    warn: 18
  slug: ev-energy-rules
scopes:
- name: ev.energy Scopes
  scope_count: 35
  slug: ev-energy-scopes
  summary_line: 35 scopes
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 13.2
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.11
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.3
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 62.4
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 40.5
  previous_composite: 57.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 34.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/ev-energy/ev-energy-2026-08-17T080920.png
security:
- kind: authentication
  name: ev.energy Authentication
  slug: ev-energy-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ev.energy Domain Security
  slug: ev-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ev.energy Vulnerability Disclosure
  slug: ev-energy-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: ev-energy-dispatch-vpp-event
  slug: ev-energy-dispatch-vpp-event
- name: ev-energy-onboard-driver-vehicle
  slug: ev-energy-onboard-driver-vehicle
- name: ev-energy-read-charging-sessions
  slug: ev-energy-read-charging-sessions
slug: ev-energy
tags:
- Company
- Energy
- Electric Vehicles
- EV Charging
- Smart Charging
- Utilities
- Sustainability
- Virtual Power Plant
- Demand Response
- Solar
- Home Energy
- IoT
website: https://www.ev.energy/
---
