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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public gRPC API for the StellarStation ground-station-as-a-service platform. Lets satellite operators list upcoming available passes, reserve and cancel plans, add and retrieve TLE orbital data, set p
  name: StellarStation API
  slug: stellarstation-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.infostellar.net/news/
- group: auth
  href: https://artifacts.apis.io/infostellar/security/infostellar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infostellar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infostellar.net
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/infostellarinc/stellarstation-api
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/infostellarinc/stellarstation-api#readme
- group: docs
  title: ''
  type: APIReference
  url: https://javadoc.io/doc/com.stellarstation.api/stellarstation-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infostellarinc
- group: other
  title: ''
  type: Product
  url: https://www.stellarstation.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/infostellarinc/stellarstation-api/releases
- group: operate
  href: https://artifacts.apis.io/infostellar/changelog/infostellar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infostellar-changelog.yml
- group: design
  href: https://artifacts.apis.io/infostellar/lifecycle/infostellar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infostellar-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/infostellar/grpc/infostellar-stellarstation.proto
  title: ''
  type: Protobuf
  url: grpc/infostellar-stellarstation.proto
- group: build
  href: https://artifacts.apis.io/infostellar/packages/infostellar-packages.yml
  title: ''
  type: Packages
  url: packages/infostellar-packages.yml
- group: build
  href: https://artifacts.apis.io/infostellar/packages/infostellar-packages.yml
  title: ''
  type: SDKs
  url: packages/infostellar-packages.yml
- group: auth
  href: https://artifacts.apis.io/infostellar/authentication/infostellar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infostellar-authentication.yml
- group: design
  href: https://artifacts.apis.io/infostellar/conformance/infostellar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infostellar-conformance.yml
- group: design
  href: https://artifacts.apis.io/infostellar/conventions/infostellar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infostellar-conventions.yml
- group: design
  href: https://artifacts.apis.io/infostellar/data-model/infostellar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infostellar-data-model.yml
- group: design
  href: https://artifacts.apis.io/infostellar/errors/infostellar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infostellar-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/infostellar/mcp/infostellar-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/infostellar-mcp.yml
- group: agent
  href: https://artifacts.apis.io/infostellar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/infostellar/llms/infostellar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infostellar-llms.txt
created: '2026-07-17'
description: Infostellar is a Tokyo-based space infrastructure company that operates StellarStation, a cloud ground-station-as-a-service (GSaaS) platform. It aggregates partner and operator antennas into a shared global network so satellite operators can discover and reserve upcoming passes, schedule and cancel plans, manage two-line element (TLE) orbital data, and stream live telemetry and commands to and from their spacecraft. StellarStation exposes a public gRPC API (defined with Protocol Buffers) at api.stellarstation.com, with precompiled client stubs published for Java, Python, Go, and Node.js and authentication handled via JWT bearer service-account credentials issued from the StellarStation Console. The API separates a satellite-operator service (StellarStationService) from a ground-station-operator service (GroundStationService), plus supporting definitions for antennas, radios, orbit, monitoring, and transport.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/infostellar.png
layout: provider
modified: '2026-10-06'
name: Infostellar
nav: Providers
network: true
overview: 'Infostellar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Satellite, Ground Station, and Aerospace.


  Infostellar''s developer surface includes engineering blog, documentation, API reference, changelog, authentication, and 17 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 27.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 26.4
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infostellar/infostellar-2026-07-25T222423.png
security:
- kind: authentication
  name: Infostellar Authentication
  slug: infostellar-authentication
  summary_line: jwt-bearer · 1 scheme
- kind: domain-security
  name: Infostellar Domain Security
  slug: infostellar-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 2
skills:
- name: Manage satellite TLE orbital data
  slug: infostellar-manage-tle-orbital-data
  url: https://artifacts.apis.io/infostellar/skills/infostellar-manage-tle-orbital-data.md
- name: Schedule and stream a satellite pass
  slug: infostellar-schedule-and-stream-pass
  url: https://artifacts.apis.io/infostellar/skills/infostellar-schedule-and-stream-pass.md
slug: infostellar
tags:
- Company
- Space
- Satellite
- Ground Station
- Aerospace
- Telemetry
- gRPC
- GSaaS
- Orbital
website: https://www.infostellar.net
---
