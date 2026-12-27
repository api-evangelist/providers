---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Otonomo Agentic Access
  operation_count: 18
  slug: otonomo-agentic-access
  summary_line: 18 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.otonomo.io/v1/
  baseurl_source: declared
  description: The EU API from Otonomo — 15 operation(s) for eu.
  name: Otonomo EU API
  slug: otonomo-eu-api
- baseURL: https://api.otonomo.io/v1/
  baseurl_source: declared
  description: The US API from Otonomo — 2 operation(s) for us.
  name: Otonomo US API
  slug: otonomo-us-api
artifact_total: 14
asyncapis:
- description: ''
  name: Otonomo Events Webhooks
  slug: otonomo-events-webhooks
collections:
- collection_type: open
  name: Otonomo Fleet EU API
  slug: open-otonomo-eu-api
- collection_type: open
  name: Otonomo Fleet EU US API
  slug: open-otonomo-us-api
common:
- group: operate
  href: https://artifacts.apis.io/otonomo/rate-limits/otonomo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/otonomo-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/otonomo/capabilities/otonomo-capability-edges.yml
  title: Otonomo Business Capability Map
  type: CapabilityMap
  url: capabilities/otonomo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/otonomo/skills/otonomo-check-vehicle-connectivity.md
  title: ''
  type: AgentSkill
  url: skills/otonomo-check-vehicle-connectivity.md
- group: agent
  href: https://artifacts.apis.io/otonomo/mcp/otonomo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/otonomo-mcp.yml
- group: other
  href: https://artifacts.apis.io/otonomo/overlays/otonomo-fleet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/otonomo-fleet-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/otonomo/agentic-access/otonomo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/otonomo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/otonomo/scopes/otonomo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/otonomo-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://otonomo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.otonomo.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.otonomo.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.otonomo.io/docs/consumption-methods
- group: operate
  title: ''
  type: Support
  url: mailto:support@otonomo.io
- group: build
  title: ''
  type: Postman
  url: https://docs.otonomo.io/docs/postman-collection-get-car-status
- group: build
  href: https://artifacts.apis.io/otonomo/packages/otonomo-packages.yml
  title: ''
  type: Packages
  url: packages/otonomo-packages.yml
- group: auth
  href: https://artifacts.apis.io/otonomo/security/otonomo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otonomo-domain-security.yml
created: '2026-07-17'
description: Otonomo operates a connected-vehicle data platform that aggregates, normalizes and delivers telematics and mobility data from millions of connected cars to fleets, insurers, cities and mobility developers. Its Fleet ("Personal Data for Fleets") API exposes OAuth2-secured endpoints for vehicle onboarding (VIN upload / enablement / consent), near-real-time vehicle status, historical fleet points and trips reporting, connectivity checks, an attribute explorer, custom event rules with callbacks, and a streaming interface — across separate US and EU data regions. Otonomo was acquired by Urgently (Urgent.ly) in 2023; the connected-car Fleet data API remains operational and documented on ReadMe at docs.otonomo.io. Originally surfaced as a Bessemer Venture Partners portfolio company and enriched from its live developer surface.
image: https://otonomo.io/
layout: provider
modified: '2026-07-20'
name: Otonomo
nav: Providers
network: true
overview: 'Otonomo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: EU API and US API. Tagged areas include Company, Connected Vehicles, Automotive, Fleet Management, and Telematics.


  The Otonomo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Otonomo''s developer surface includes documentation, API reference, getting-started guide, support, and 11 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 0
  name: Otonomo Rate Limits
  slug: otonomo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Otonomo API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 1
  slug: otonomo-rules
scopes:
- name: Otonomo Scopes
  scope_count: 0
  slug: otonomo-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.72
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 58.2
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/otonomo/otonomo-2026-10-11T192059.png
security:
- kind: authentication
  name: Otonomo Authentication
  slug: otonomo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Otonomo Domain Security
  slug: otonomo-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Check a vehicle's connectivity before requesting data
  slug: otonomo-check-vehicle-connectivity
  url: https://artifacts.apis.io/otonomo/skills/otonomo-check-vehicle-connectivity.md
- name: Generate and download an asynchronous fleet trips report
  slug: otonomo-generate-fleet-report
  url: https://artifacts.apis.io/otonomo/skills/otonomo-generate-fleet-report.md
- name: Onboard fleet vehicles and read their status
  slug: otonomo-onboard-and-get-status
  url: https://artifacts.apis.io/otonomo/skills/otonomo-onboard-and-get-status.md
slug: otonomo
tags:
- Company
- Connected Vehicles
- Automotive
- Fleet Management
- Telematics
- Vehicle Data
- Mobility
- IoT
- Location
website: https://otonomo.io/
---
