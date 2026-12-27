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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sofar Ocean Agentic Access
  operation_count: 8
  slug: sofar-ocean-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.sofarocean.com
  baseurl_source: declared
  description: Spotter device discovery
  name: Sofar Ocean Devices API
  phrasing_intents:
  - id: getDevices
    intent: List my Spotter buoys
    question: Which Spotter buoys are registered to my account?
  phrasing_ops: 1
  slug: sofar-ocean-devices-api
- baseURL: https://api.sofarocean.com
  baseurl_source: declared
  description: Data collected by Smart Mooring subsurface sensors
  name: Sofar Ocean Smart Mooring API
  phrasing_intents:
  - id: getSensorData
    intent: Get Smart Mooring sensor data
    question: How do I get wave and wind data from a Spotter's Smart Mooring sensors?
  - id: getSensorConfigurationHistory
    intent: Get Smart Mooring sensor configuration history
    question: What sensor configurations has a Spotter had over a time window?
  phrasing_ops: 2
  slug: sofar-ocean-smart-mooring-api
- baseURL: https://api.sofarocean.com
  baseurl_source: declared
  description: Data collected by onboard Spotter sensors
  name: Sofar Ocean Spotter Data API
  phrasing_intents:
  - id: getLatestData
    intent: Get a Spotter's latest data
    question: What did my Spotter buoy report most recently?
  - id: getWaveData
    intent: Get historical wave and sensor data
    question: How do I pull wave and wind data from a Spotter over a date range?
  - id: searchData
    intent: Search Spotter data in an area
    question: Can I find all Spotter data within a circle or bounding box over a date range?
  phrasing_ops: 3
  slug: sofar-ocean-spotter-data-api
- baseURL: https://api.sofarocean.com
  baseurl_source: declared
  description: Sofar Operational WaveWatch III wave spectra forecast
  name: Sofar Ocean Wave Spectra API
  phrasing_intents:
  - id: listWaveSpectraLocations
    intent: List wave spectra forecast locations
    question: Which grid points can I request the operational wave spectra forecast for?
  - id: getWaveSpectra
    intent: Get wave spectra forecast for a grid point
    question: How do I download the wave spectra forecast for a single grid point?
  phrasing_ops: 2
  slug: sofar-ocean-wave-spectra-api
artifact_total: 16
asyncapis:
- description: ''
  name: Sofar Ocean Data Forwarding Webhooks
  slug: sofar-ocean-data-forwarding-webhooks
collections:
- collection_type: open
  name: Sofar Ocean Spotter & Smart Mooring Devices API
  slug: open-sofar-ocean-devices-api
- collection_type: open
  name: Sofar Ocean Spotter & Devices Smart Mooring API
  slug: open-sofar-ocean-smart-mooring-api
- collection_type: open
  name: Sofar Ocean Spotter & Smart Mooring Devices Spotter Data API
  slug: open-sofar-ocean-spotter-data-api
- collection_type: open
  name: Sofar Ocean Spotter & Smart Mooring Devices Wave Spectra API
  slug: open-sofar-ocean-wave-spectra-api
common:
- group: auth
  href: https://artifacts.apis.io/sofar-ocean/security/sofar-ocean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sofar-ocean-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sofarocean.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sofarocean.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sofarocean.com/spotter-and-smart-mooring
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sofarocean.com/spotter-and-smart-mooring/test-the-api
- group: auth
  href: https://artifacts.apis.io/sofar-ocean/authentication/sofar-ocean-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sofar-ocean-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sofar-ocean/agentic-access/sofar-ocean-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sofar-ocean-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/sofar-ocean/llms/sofar-ocean-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sofar-ocean-llms.txt
- group: build
  href: https://artifacts.apis.io/sofar-ocean/packages/sofar-ocean-packages.yml
  title: ''
  type: Packages
  url: packages/sofar-ocean-packages.yml
- group: build
  href: https://artifacts.apis.io/sofar-ocean/packages/sofar-ocean-packages.yml
  title: ''
  type: SDKs
  url: packages/sofar-ocean-packages.yml
- group: agent
  href: https://artifacts.apis.io/sofar-ocean/mcp/sofar-ocean-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sofar-ocean-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sofar-ocean/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sofar-ocean/conventions/sofar-ocean-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sofar-ocean-conventions.yml
- group: design
  href: https://artifacts.apis.io/sofar-ocean/errors/sofar-ocean-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sofar-ocean-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sofar-ocean/data-model/sofar-ocean-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sofar-ocean-data-model.yml
- group: design
  href: https://artifacts.apis.io/sofar-ocean/conformance/sofar-ocean-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sofar-ocean-conformance.yml
- group: other
  href: https://artifacts.apis.io/sofar-ocean/overlays/sofar-ocean-spotter-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sofar-ocean-spotter-overlay.yaml
- group: design
  href: https://artifacts.apis.io/sofar-ocean/asyncapi/sofar-ocean-data-forwarding-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sofar-ocean-data-forwarding-webhooks.yml
- group: start
  href: https://artifacts.apis.io/sofar-ocean/sandbox/sofar-ocean-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sofar-ocean-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sofar-ocean/lifecycle/sofar-ocean-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sofar-ocean-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://sofarocean.statuspage.io
- group: operate
  title: ''
  type: Support
  url: https://www.sofarocean.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.sofarocean.com/posts
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SofarOcean
- group: start
  title: ''
  type: Login
  url: https://spotter.sofarocean.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sofarocean.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sofarocean.com/legal/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.sofarocean.com
- group: commercial
  href: https://artifacts.apis.io/sofar-ocean/terms/sofar-ocean-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sofar-ocean-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sofar-ocean/privacy/sofar-ocean-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sofar-ocean-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sofar-ocean/eligibility/sofar-ocean-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sofar-ocean-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sofar-ocean/data-license/sofar-ocean-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sofar-ocean-data-license.yml
created: '2026-07-17'
description: Sofar Ocean operates one of the world's largest privately owned networks of real-time ocean weather sensors. Its Spotter buoys and Smart Mooring subsurface sensors stream wave, wind, sea-surface temperature, barometric pressure, and acoustic data via cellular and satellite telemetry, and the Wayfinder platform turns that data into maritime voyage optimization. The Sofar API (Spotter & Smart Mooring plus the Operational Wave Spectra forecast) gives developers token-authenticated access to device telemetry, historical and geospatial data queries, subsurface sensor readings, NetCDF wave-spectra forecasts, and outbound data-forwarding webhooks.
image: https://cdn.prod.website-files.com/64d14310c4accecbf82f0e9f/67eb3186e1334d183e9d2b0e_meta%20image%20sofar%20site-min.jpg
layout: provider
modified: '2026-07-21'
name: Sofar Ocean
nav: Providers
network: true
overview: 'Sofar Ocean publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Devices API, Smart Mooring API, Spotter Data API, and 1 more. Tagged areas include Company, Climate, Ocean Data, Weather, and Maritime.


  The Sofar Ocean catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sofar Ocean''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, support, engineering blog, and 25 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Sofar Ocean API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 4
  slug: sofar-ocean-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 49.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.17
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 59.2
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sofar-ocean/sofar-ocean-2026-08-17T081949.png
security:
- kind: authentication
  name: Sofar Ocean Authentication
  slug: sofar-ocean-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Sofar Ocean Domain Security
  slug: sofar-ocean-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Fetch latest Spotter data
  slug: sofar-ocean-fetch-spotter-data
  url: https://artifacts.apis.io/sofar-ocean/skills/sofar-ocean-fetch-spotter-data.md
- name: Query historical and area-based Spotter data
  slug: sofar-ocean-historical-and-area-search
  url: https://artifacts.apis.io/sofar-ocean/skills/sofar-ocean-historical-and-area-search.md
- name: Read Smart Mooring subsurface sensor data
  slug: sofar-ocean-smart-mooring-sensors
  url: https://artifacts.apis.io/sofar-ocean/skills/sofar-ocean-smart-mooring-sensors.md
slug: sofar-ocean
tags:
- Company
- Climate
- Ocean Data
- Weather
- Maritime
- Sensors
- IoT
- Environmental Data
- Wave Data
- Buoys
website: https://www.sofarocean.com
---
