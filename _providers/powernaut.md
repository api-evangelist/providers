---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Powernaut Agentic Access
  operation_count: 38
  slug: powernaut-agentic-access
  summary_line: 38 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: Authenticating with the Powernaut platform.
  name: Powernaut Authentication API
  slug: powernaut-authentication-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: 'With baselining, you indicate your normal consumption/production behaviour. This baseline is essential to provide flexibility, which is then defined as a deviation from this baseline. You can provide '
  name: Powernaut Baselining API
  slug: powernaut-baselining-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: A bid tells us how much flexibility is available in a certain time window.
  name: Powernaut Creating Bids API
  slug: powernaut-creating-bids-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: Events are EMS-initiated control actions that deviate from a resource's default behaviour (e.g. PV curtailment due to negative tariffs). Reporting these events helps us maintain clean training data fo
  name: Powernaut Events API
  slug: powernaut-events-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: 'You can retrieve forecasts to help plan your flexibility offerings and understand expected power consumption or production patterns. See the [guide](/guides/connect/forecasting/getting-forecasts) for '
  name: Powernaut Getting Forecasts API
  slug: powernaut-getting-forecasts-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: Upload historical meter data for your sites. Use these endpoints to import historical consumption and production data via CSV files.
  name: Powernaut Historical Data API
  slug: powernaut-historical-data-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: Manage your bids. You can update, cancel and receive notifications about bids. When a bid is accepted, you either get notified or you poll for status updates. Read more [here](/guides/connect/activati
  name: Powernaut Managing Bids API
  slug: powernaut-managing-bids-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: Markets are the electricity markets in which you can participate. Each market has a set of eligibility criteria, which you can query to see if you can participate in a certain market. Read our [guide]
  name: Powernaut Markets API
  slug: powernaut-markets-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: Metrics reported by resources and sites
  name: Powernaut Metrics API
  slug: powernaut-metrics-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: Register, modify or delete flexible resources. You can add flexible resources to each site, such as batteries, heat pumps, electric vehicles, ... They are the physical resource that can offer flexibil
  name: Powernaut Resources API
  slug: powernaut-resources-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: Read raw time series data from sensors attached to your sites, such as irradiance sensors on PV installations. Useful when you need measured conditions alongside metering data, for example to estimate
  name: Powernaut Sensor Data API
  slug: powernaut-sensor-data-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: Register, modify or delete sites. Sites are the start of everything, they are required to uniquely identify the end consumer's connection to the grid. They define the meter point(s) for which flexibil
  name: Powernaut Sites API
  slug: powernaut-sites-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: Sharing your forecasts helps us better understand your resources' expected behaviour, leading to improved flexibility opportunities and optimised market participation. See the [guide](/guides/connect/
  name: Powernaut Uploading Forecasts API
  slug: powernaut-uploading-forecasts-api
- baseURL: https://api.powernaut.io
  baseurl_source: declared
  description: The accepting_bids API from Powernaut — 0 operation(s) for accepting_bids.
  name: Powernaut Accepting Bids API
  slug: powernaut-accepting-bids-api
artifact_total: 34
asyncapis:
- description: ''
  name: Powernaut Webhooks
  slug: powernaut-webhooks
collections:
- collection_type: open
  name: Powernaut authentication API
  slug: open-powernaut-authentication-api
- collection_type: open
  name: Powernaut authentication baselining API
  slug: open-powernaut-baselining-api
- collection_type: open
  name: Powernaut authentication creating_bids API
  slug: open-powernaut-creating-bids-api
- collection_type: open
  name: Powernaut authentication events API
  slug: open-powernaut-events-api
- collection_type: open
  name: Powernaut authentication getting_forecasts API
  slug: open-powernaut-getting-forecasts-api
- collection_type: open
  name: Powernaut authentication historical_data API
  slug: open-powernaut-historical-data-api
- collection_type: open
  name: Powernaut authentication managing_bids API
  slug: open-powernaut-managing-bids-api
- collection_type: open
  name: Powernaut authentication markets API
  slug: open-powernaut-markets-api
- collection_type: open
  name: Powernaut authentication metrics API
  slug: open-powernaut-metrics-api
- collection_type: open
  name: Powernaut authentication resources API
  slug: open-powernaut-resources-api
- collection_type: open
  name: Powernaut authentication sensor_data API
  slug: open-powernaut-sensor-data-api
- collection_type: open
  name: Powernaut authentication sites API
  slug: open-powernaut-sites-api
- collection_type: open
  name: Powernaut authentication uploading_forecasts API
  slug: open-powernaut-uploading-forecasts-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://powernaut.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/powernaut/overlays/powernaut-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/powernaut-partner-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: http://powernaut.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.powernaut.io/partner-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.powernaut.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.powernaut.io/partner-api
- group: operate
  title: ''
  type: Support
  url: https://powernaut.io/contact-us
- group: company
  title: ''
  type: Blog
  url: https://powernaut.io/insights
- group: start
  title: ''
  type: Login
  url: https://portal.powernaut.io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.powernaut.io/
- group: auth
  href: https://artifacts.apis.io/powernaut/authentication/powernaut-authentication.yml
  title: ''
  type: Authentication
  url: authentication/powernaut-authentication.yml
- group: agent
  href: https://artifacts.apis.io/powernaut/agentic-access/powernaut-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/powernaut-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/powernaut/security/powernaut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powernaut-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/powernaut/mcp/powernaut-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/powernaut-mcp.yml
- group: agent
  href: https://artifacts.apis.io/powernaut/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/powernaut/conventions/powernaut-conventions.yml
  title: ''
  type: Conventions
  url: conventions/powernaut-conventions.yml
- group: design
  href: https://artifacts.apis.io/powernaut/errors/powernaut-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/powernaut-problem-types.yml
- group: design
  href: https://artifacts.apis.io/powernaut/data-model/powernaut-data-model.yml
  title: ''
  type: DataModel
  url: data-model/powernaut-data-model.yml
- group: design
  href: https://artifacts.apis.io/powernaut/conformance/powernaut-conformance.yml
  title: ''
  type: Conformance
  url: conformance/powernaut-conformance.yml
- group: design
  href: https://artifacts.apis.io/powernaut/lifecycle/powernaut-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/powernaut-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/powernaut/sandbox/powernaut-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/powernaut-sandbox.yml
- group: design
  href: https://artifacts.apis.io/powernaut/asyncapi/powernaut-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/powernaut-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/powernaut/llms/powernaut-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powernaut-llms.txt
created: '2026-07-17'
description: Powernaut is a Virtual Power Plant (VPP) and energy-flexibility platform for energy retailers and independent power producers. Its Energy Operations Workspace connects and aggregates distributed energy resources — solar, batteries, EVs and HVAC — then forecasts, optimizes and trades their flexibility across day-ahead, intraday, imbalance, congestion and ancillary-service markets. The Powernaut Partner API (OpenAPI 3.0) exposes site and resource connectivity, credential management, baselining, market bidding, forecasting, sensor readings and metrics. Powernaut BV is based in Gent, Belgium and is backed by Seedcamp.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/powernaut.png
layout: provider
modified: '2026-10-06'
name: Powernaut
nav: Providers
network: true
overview: 'Powernaut publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication API, Baselining API, Creating Bids API, and 11 more. Tagged areas include Company, Energy, Virtual Power Plant, Distributed Energy Resources, and Energy Trading.


  The Powernaut catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Powernaut''s developer surface includes documentation, API reference, support, engineering blog, authentication, sandbox, and 17 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Powernaut API Rules
  rule_count: 73
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 9
  slug: powernaut-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 13.2
      score: 12.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 35.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.95
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 64.5
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/powernaut/powernaut-2026-09-02T151845.png
security:
- kind: authentication
  name: Powernaut Authentication
  slug: powernaut-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Powernaut Domain Security
  slug: powernaut-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Bid resource flexibility and receive activation
  slug: powernaut-bid-flexibility-and-activate
  url: https://artifacts.apis.io/powernaut/skills/powernaut-bid-flexibility-and-activate.md
- name: Onboard a site and its flexible resources
  slug: powernaut-onboard-site-and-resources
  url: https://artifacts.apis.io/powernaut/skills/powernaut-onboard-site-and-resources.md
slug: powernaut
tags:
- Company
- Energy
- Virtual Power Plant
- Distributed Energy Resources
- Energy Trading
- Flexibility
- Forecasting
- Grid
website: http://powernaut.io
---
