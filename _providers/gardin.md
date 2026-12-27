---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Asynchronous bulk data API for downloading chlorophyll-fluorescence (ChF) and Gardin-indices data. Submit a query, poll its status, then download the result set as CSV. Supports control-area, device, '
  name: Gardin Query API
  slug: gardin-query-api
- description: Device registry and control API to list and find sensors, group devices, run and stop measurement / pick-poses jobs, enable or disable schedules, and check command job status.
  name: Gardin Sensor Management API
  slug: gardin-sensor-management-api
- description: Real-time plant-health alert delivery over webhooks and websockets. Emits PLANT_CRITICAL_ALERT, PLANT_STRESS_ALERT, PLANT_LIGHT_ALERT and PLANT_RECOVERY_ALERT events (RAISED / CLOSED) with an HMAC-SHA
  name: Gardin Notification API
  slug: gardin-notification-api
artifact_total: 7
asyncapis:
- description: ''
  name: Gardin Notification Webhooks
  slug: gardin-notification-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://gardin.ag/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.gardin.ag/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.gardin.ag/docs/dev-guide/getting-started/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developers.gardin.ag/docs/gardin-api/gardin-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.gardin.ag/docs/dev-guide/getting-started/welcome
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.gardin.ag/docs/dev-guide/changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gardin.ag/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gardinltd
- group: company
  title: ''
  type: Blog
  url: https://gardin.ag/news
- group: operate
  title: ''
  type: Support
  url: https://gardin.ag/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gardin.ag/documents/GardinPrivacyNotice.pdf
- group: auth
  href: https://artifacts.apis.io/gardin/authentication/gardin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gardin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gardin/scopes/gardin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gardin-scopes.yml
- group: design
  href: https://artifacts.apis.io/gardin/conventions/gardin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gardin-conventions.yml
- group: design
  href: https://artifacts.apis.io/gardin/errors/gardin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gardin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gardin/lifecycle/gardin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gardin-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gardin/changelog/gardin-changelog.yml
  title: Gardin API Changelog (artifact)
  type: ChangeLog
  url: changelog/gardin-changelog.yml
- group: design
  href: https://artifacts.apis.io/gardin/asyncapi/gardin-notification-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gardin-notification-webhooks.yml
- group: build
  href: https://artifacts.apis.io/gardin/packages/gardin-packages.yml
  title: ''
  type: Packages
  url: packages/gardin-packages.yml
- group: agent
  href: https://artifacts.apis.io/gardin/mcp/gardin-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gardin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gardin/llms/gardin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gardin-llms.txt
- group: agent
  href: https://artifacts.apis.io/gardin/well-known/gardin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gardin-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gardin/security/gardin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gardin-domain-security.yml
- group: design
  href: https://artifacts.apis.io/gardin/conformance/gardin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gardin-conformance.yml
- group: design
  href: https://artifacts.apis.io/gardin/data-model/gardin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gardin-data-model.yml
- group: other
  href: https://artifacts.apis.io/gardin/privacy/gardin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gardin-privacy-policy.yml
created: '2026-07-17'
description: Gardin is a UK-based agritech company (Abingdon, Oxfordshire) whose product, Gardin Pulse, is a real-time plant-level crop intelligence platform built on an optical sensor that measures chlorophyll fluorescence to assess photosynthetic efficiency. The sensors detect crop stress weeks before visible symptoms appear, letting growers optimise lighting, irrigation and climate control across glasshouses, polytunnels and indoor farms. Gardin exposes this plant-health data to growers and developers through the Gardin API — a set of OAuth2 client-credentials-secured HTTP services covering sensor/device management, an asynchronous bulk Query API for chlorophyll-fluorescence and Gardin-indices data, and a Notification API that delivers real-time plant alerts over webhooks and websockets. Gardin also integrates plant feedback into leading climate-control systems including Priva, Ridder and LetsGrow.
image: https://gardin.ag/_astro/get-started.BY5JeD8x.png
layout: provider
modified: '2026-07-19'
name: Gardin
nav: Providers
network: true
overview: 'Gardin is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Precision Agriculture, and Plant Health.


  The Gardin catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Gardin''s developer surface includes documentation, API reference, getting-started guide, changelog, engineering blog, support, authentication, and 19 more developer resources.'
random_paper: 29
scopes:
- name: Gardin Scopes
  scope_count: 11
  slug: gardin-scopes
  summary_line: 11 scopes
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 12.1
      score: 19.6
      weight: 0.15
    base: 38.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.59
  coverage:
    artifact_dirs: 22
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 78.6
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 39.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gardin/gardin-2026-07-25T215444.png
security:
- kind: authentication
  name: Gardin Authentication
  slug: gardin-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Gardin Domain Security
  slug: gardin-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gardin
tags:
- Company
- Agriculture
- AgTech
- Precision Agriculture
- Plant Health
- Photosynthesis
- IoT
- Sensors
- Greenhouse
- Crop Intelligence
- Sustainability
- Data
website: https://gardin.ag/
---
