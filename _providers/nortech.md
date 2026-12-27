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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    pagination_ratio: paginated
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
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Nortech Agentic Access
  operation_count: 50
  slug: nortech-agentic-access
  summary_line: 50 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: This API includes endpoints that allow you to interact with `Assets` metadata.
  name: Nortech Asset API
  slug: nortech-asset-api
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: This API includes endpoints that allow you to create and manage `Derivers`.
  name: Nortech Deriver API
  slug: nortech-deriver-api
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: This API includes endpoints that allow you to interact with `Divisions` metadata.
  name: Nortech Division API
  slug: nortech-division-api
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: The Health API from Nortech — 1 operation(s) for health.
  name: Nortech Health API
  slug: nortech-health-api
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: This API includes endpoints that allow you to retrieve raw `Signal` Data for a specified period. The data requested is compiled into a file that you can download posteriorly.
  name: Nortech Historical Data API
  slug: nortech-historical-data-api
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: This API includes endpoints that allow you to import signal data.
  name: Nortech Import Data API
  slug: nortech-import-data-api
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: This API includes endpoints that allow you to retrieve live data.
  name: Nortech Live Data API
  slug: nortech-live-data-api
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: The Me API from Nortech — 1 operation(s) for me.
  name: Nortech Me API
  slug: nortech-me-api
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: This API provides endpoints to configure the Nortech AI Live API by selecting signals to be exported as MQTT messages. Data can then be consumed from `mqtts://live.data.apps.nor.tech` at topics with s
  name: Nortech MQTT Live Data API
  slug: nortech-mqtt-live-data-api
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: This API includes endpoints that allow you to interact with `Signals` metadata.
  name: Nortech Signal API
  slug: nortech-signal-api
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: This API includes endpoints that allow you to interact with `Units` metadata.
  name: Nortech Unit API
  slug: nortech-unit-api
- baseURL: https://api.apps.nor.tech
  baseurl_source: declared
  description: This API includes endpoints that allow you to interact with `Workspaces` metadata.
  name: Nortech Workspace API
  slug: nortech-workspace-api
artifact_total: 32
asyncapis:
- description: Real-time signal data streamed over MQTT-over-TLS. Subscribe to per-signal topics after creating a Data Connection through the HTTP API.
  name: Nortech Live Data (MQTT)
  slug: nortech-live-data-asyncapi
collections:
- collection_type: open
  name: Nortech Asset API
  slug: open-nortech-asset-api
- collection_type: open
  name: Nortech Asset Deriver API
  slug: open-nortech-deriver-api
- collection_type: open
  name: Nortech Asset Division API
  slug: open-nortech-division-api
- collection_type: open
  name: Nortech Asset Health API
  slug: open-nortech-health-api
- collection_type: open
  name: Nortech Asset Historical Data API
  slug: open-nortech-historical-data-api
- collection_type: open
  name: Nortech Asset Import Data API
  slug: open-nortech-import-data-api
- collection_type: open
  name: Nortech Asset Live Data API
  slug: open-nortech-live-data-api
- collection_type: open
  name: Nortech Asset Me API
  slug: open-nortech-me-api
- collection_type: open
  name: Nortech Asset MQTT Live Data API
  slug: open-nortech-mqtt-live-data-api
- collection_type: open
  name: Nortech Asset Signal API
  slug: open-nortech-signal-api
- collection_type: open
  name: Nortech Asset Unit API
  slug: open-nortech-unit-api
- collection_type: open
  name: Nortech Asset Workspace API
  slug: open-nortech-workspace-api
common:
- group: other
  href: https://artifacts.apis.io/nortech/capabilities/nortech-capability-edges.yml
  title: Nortech Business Capability Map
  type: CapabilityMap
  url: capabilities/nortech-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://nortech.ai/articles/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.apps.nor.tech/intro
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apps.nor.tech/intro
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apps.nor.tech/cloud-apis-sdks-http-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apps.nor.tech/intro-get-started-data-extraction
- group: company
  title: ''
  type: Website
  url: https://nortech.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nortech-ai
- group: operate
  title: ''
  type: Support
  url: https://nortech.ai/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nortech.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nortech.ai/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://nortech.ai/security/
- group: docs
  href: https://artifacts.apis.io/nortech/openapi/_original/nortech-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/nortech-openapi-original.json
- group: build
  href: https://artifacts.apis.io/nortech/packages/nortech-packages.yml
  title: ''
  type: Packages
  url: packages/nortech-packages.yml
- group: build
  href: https://artifacts.apis.io/nortech/packages/nortech-packages.yml
  title: ''
  type: SDKs
  url: packages/nortech-packages.yml
- group: auth
  href: https://artifacts.apis.io/nortech/authentication/nortech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nortech-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nortech/agentic-access/nortech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nortech-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nortech/security/nortech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nortech-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nortech/mcp/nortech-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nortech-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nortech/llms/nortech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nortech-llms.txt
- group: agent
  href: https://artifacts.apis.io/nortech/well-known/nortech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nortech-well-known.yml
- group: other
  href: https://artifacts.apis.io/nortech/overlays/nortech-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nortech-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/nortech/conformance/nortech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nortech-conformance.yml
- group: design
  href: https://artifacts.apis.io/nortech/errors/nortech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nortech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nortech/lifecycle/nortech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nortech-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nortech/conventions/nortech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nortech-conventions.yml
- group: design
  href: https://artifacts.apis.io/nortech/data-model/nortech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nortech-data-model.yml
- group: docs
  href: https://artifacts.apis.io/nortech/asyncapi/nortech-live-data-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/nortech-live-data-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/nortech/asyncapi/nortech-live-data-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/nortech-live-data-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/nortech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/nortech/terms/nortech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nortech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nortech/privacy/nortech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nortech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nortech/compliance/nortech-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nortech-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/nortech/data-license/nortech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nortech-data-license.yml
created: '2026-07-17'
description: Nortech AI is an industrial IoT and operational-data infrastructure company (Bergen, Norway and Lisbon, Portugal) serving the maritime market and other asset-heavy industries. Its edge-plus-cloud platform extracts high-frequency data directly from industrial machinery, equipment and control systems — across vendors, protocols and equipment age — and structures it into trustworthy, contextualized signals for data-driven decision-making. The Nortech Cloud API exposes a Metadata API (workspaces, assets, divisions, units, signals), a Signal Data API (historical, live and import) and a Deriver API for computed virtual signals, plus an MQTT live-data stream.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nortech.png
layout: provider
modified: '2026-10-06'
name: Nortech
nav: Providers
network: true
overview: 'Nortech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Asset API, Deriver API, Division API, and 9 more. Tagged areas include Company, Industrial IoT, Maritime, Operational Data, and Time Series.


  The Nortech catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nortech''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, and 28 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Nortech API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 2
  slug: nortech-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.61
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 72.0
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nortech/nortech-2026-08-07T185521.png
security:
- kind: authentication
  name: Nortech Authentication
  slug: nortech-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nortech Domain Security
  slug: nortech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Query historical signal data
  slug: nortech-query-historical-data
  url: https://artifacts.apis.io/nortech/skills/nortech-query-historical-data.md
- name: Read the latest value of an industrial signal
  slug: nortech-read-latest-signal
  url: https://artifacts.apis.io/nortech/skills/nortech-read-latest-signal.md
- name: Stream live signal data over MQTT
  slug: nortech-stream-live-data
  url: https://artifacts.apis.io/nortech/skills/nortech-stream-live-data.md
slug: nortech
tags:
- Company
- Industrial IoT
- Maritime
- Operational Data
- Time Series
- Sensors
- Data Infrastructure
- Real-Time
website: https://nortech.ai
---
