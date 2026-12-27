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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 2
  name: Axle Energy Agentic Access
  operation_count: 55
  slug: axle-energy-agentic-access
  summary_line: 55 operations · 29 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.axle.energy
  baseurl_source: declared
  description: Authenticate yourself with the Axle API
  name: Axle Energy 1. Authentication API
  slug: axle-energy-1-authentication-api
- baseURL: https://api.axle.energy
  baseurl_source: declared
  description: Find key info about your sites
  name: Axle Energy 2. Meters API
  slug: axle-energy-2-meters-api
- baseURL: https://api.axle.energy
  baseurl_source: declared
  description: Register your sites with Axle; configure market participation
  name: Axle Energy 3. Sites API
  slug: axle-energy-3-sites-api
- baseURL: https://api.axle.energy
  baseurl_source: declared
  description: Register your assets with Axle
  name: Axle Energy 4. Assets API
  slug: axle-energy-4-assets-api
- baseURL: https://api.axle.energy
  baseurl_source: declared
  description: Send asset metrics to Axle, for analysis and optimisation purposes
  name: Axle Energy 5. Data API
  slug: axle-energy-5-data-api
- baseURL: https://api.axle.energy
  baseurl_source: declared
  description: Determine how much your users have earned by participating with Axle; allow balance withdrawal
  name: Axle Energy 6. Rewards API
  slug: axle-energy-6-rewards-api
- baseURL: https://api.axle.energy
  baseurl_source: declared
  description: Validate structured data against Axle's rules
  name: Axle Energy 7. Validation API
  slug: axle-energy-7-validation-api
- baseURL: https://api.axle.energy
  baseurl_source: declared
  description: Get example data for testing
  name: Axle Energy 8. Examples API
  slug: axle-energy-8-examples-api
artifact_total: 23
asyncapis:
- description: ''
  name: Axle Energy Dispatch Webhooks
  slug: axle-energy-dispatch-webhooks
collections:
- collection_type: open
  name: Axle 1. Authentication API
  slug: open-axle-energy-1-authentication-api
- collection_type: open
  name: Axle 1. Authentication 2. Meters API
  slug: open-axle-energy-2-meters-api
- collection_type: open
  name: Axle 1. Authentication 3. Sites API
  slug: open-axle-energy-3-sites-api
- collection_type: open
  name: Axle 1. Authentication 4. Assets API
  slug: open-axle-energy-4-assets-api
- collection_type: open
  name: Axle 1. Authentication 5. Data API
  slug: open-axle-energy-5-data-api
- collection_type: open
  name: Axle 1. Authentication 6. Rewards API
  slug: open-axle-energy-6-rewards-api
- collection_type: open
  name: Axle 1. Authentication 7. Validation API
  slug: open-axle-energy-7-validation-api
- collection_type: open
  name: Axle 1. Authentication 8. Examples API
  slug: open-axle-energy-8-examples-api
common:
- group: other
  href: https://artifacts.apis.io/axle-energy/overlays/axle-energy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/axle-energy-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.axle.energy/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.axle.energy/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.axle.energy/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.axle.energy/components/getting-started/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.axle.energy/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/axle-energy
- group: operate
  title: ''
  type: Support
  url: mailto:support@axle.energy
- group: design
  href: https://artifacts.apis.io/axle-energy/conventions/axle-energy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/axle-energy-conventions.yml
- group: operate
  href: https://artifacts.apis.io/axle-energy/lifecycle/axle-energy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/axle-energy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/axle-energy/lifecycle/axle-energy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/axle-energy-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/axle-energy/packages/axle-energy-packages.yml
  title: ''
  type: Packages
  url: packages/axle-energy-packages.yml
- group: build
  href: https://artifacts.apis.io/axle-energy/packages/axle-energy-packages.yml
  title: ''
  type: SDKs
  url: packages/axle-energy-packages.yml
- group: design
  href: https://artifacts.apis.io/axle-energy/components/axle-energy-components.yml
  title: ''
  type: Components
  url: components/axle-energy-components.yml
- group: agent
  href: https://artifacts.apis.io/axle-energy/mcp/axle-energy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/axle-energy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/axle-energy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/axle-energy/llms/axle-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axle-energy-llms.txt
- group: agent
  href: https://artifacts.apis.io/axle-energy/well-known/axle-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axle-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/axle-energy/security/axle-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axle-energy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/axle-energy/agentic-access/axle-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/axle-energy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/axle-energy/authentication/axle-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/axle-energy-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.axle.energy/
created: '2026-07-17'
description: Axle Energy operates a virtual power plant (VPP) platform that connects distributed energy assets — electric vehicles, EV chargers, home batteries, and heat pumps — to electricity flexibility markets through a single unified API. Partners (carmakers, charger and battery OEMs, HVAC suppliers, and utilities) register sites and assets, prequalify and enrol them in flex propositions, stream telemetry and plug/charge events, and let end users monetise shiftable demand. The API covers authentication, meter lookup (MPAN), sites, assets, telemetry/readings, rewards/payouts, validation, and half-hourly price curves, with markets live across Great Britain, France, Germany, the Netherlands, Denmark and Sweden. React/hosted UI components and a documented outbound dispatch webhook round out the developer surface.
image: https://cdn.prod.website-files.com/6706a319ca966248529c44be/6a4dc6c17d68be5261e80f8d_OG.png
layout: provider
modified: '2026-07-18'
name: Axle Energy
nav: Providers
network: true
overview: 'Axle Energy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including 1. Authentication API, 2. Meters API, 3. Sites API, and 5 more. Tagged areas include Company, Energy, Flexibility, Virtual Power Plant, and Electric Vehicles.


  The Axle Energy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Axle Energy''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, and 16 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Axle Energy API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 9
  slug: axle-energy-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 13.2
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 39.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.21
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 61.9
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/axle-energy/axle-energy-2026-07-25T202055.png
security:
- kind: authentication
  name: Axle Energy Authentication
  slug: axle-energy-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Axle Energy Domain Security
  slug: axle-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Run EV smart-charging flexibility for an asset
  slug: axle-energy-ev-smart-charging
  url: https://artifacts.apis.io/axle-energy/skills/axle-energy-ev-smart-charging.md
- name: Onboard a site and enrol it in a flexibility market
  slug: axle-energy-onboard-and-enrol
  url: https://artifacts.apis.io/axle-energy/skills/axle-energy-onboard-and-enrol.md
slug: axle-energy
tags:
- Company
- Energy
- Flexibility
- Virtual Power Plant
- Electric Vehicles
- Smart Charging
- Batteries
- Demand Response
- Grid
- Sustainability
website: https://www.axle.energy/
---
