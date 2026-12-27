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
    agent_skills: platform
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
    event_surface_described: false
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
    pagination_ratio: na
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
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Rainway Agentic Access
  operation_count: 2
  slug: rainway-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://hub-api.rainway.com/v0
  baseurl_source: declared
  description: Access active Rainway peers connected to the Rainway Network.
  name: Rainway Peers API
  slug: rainway-peers-api
artifact_total: 7
collections:
- collection_type: open
  name: Rainway Hub Peers API
  slug: open-rainway-peers-api
common:
- group: company
  title: ''
  type: Website
  url: https://docs.rainway.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rainway.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rainway.com/docs/what-is-rainway
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rainway.com/docs/api-getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rainway.com/reference/getpeers
- group: start
  title: ''
  type: SignUp
  url: https://hub.rainway.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RainwayApp
- group: operate
  title: ''
  type: StatusPage
  url: https://rainway.statuspage.io
- group: build
  href: https://artifacts.apis.io/rainway/packages/rainway-packages.yml
  title: ''
  type: Packages
  url: packages/rainway-packages.yml
- group: build
  href: https://artifacts.apis.io/rainway/packages/rainway-packages.yml
  title: ''
  type: SDKs
  url: packages/rainway-packages.yml
- group: auth
  href: https://artifacts.apis.io/rainway/authentication/rainway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rainway-authentication.yml
- group: design
  href: https://artifacts.apis.io/rainway/conventions/rainway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rainway-conventions.yml
- group: design
  href: https://artifacts.apis.io/rainway/errors/rainway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rainway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rainway/data-model/rainway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rainway-data-model.yml
- group: design
  href: https://artifacts.apis.io/rainway/lifecycle/rainway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rainway-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rainway/conformance/rainway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rainway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rainway/mcp/rainway-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rainway-mcp.yml
- group: other
  href: https://artifacts.apis.io/rainway/overlays/rainway-hub-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rainway-hub-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rainway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rainway/llms/rainway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rainway-llms.txt
- group: auth
  href: https://artifacts.apis.io/rainway/security/rainway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rainway-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rainway/agentic-access/rainway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rainway-agentic-access.yml
created: '2026-07-17'
description: Rainway is a developer platform for interactive application streaming, letting you embed and run native apps anywhere in a few lines of code. Its Stream SDK is built on WebRTC and ships runtimes for the Web, React, Node.js (native), .NET and C++, handling secure peer connections, low-latency media streaming, network adaptation and input. A small RESTful Hub API exposes the active peers connected to the Rainway Network, authenticated with an API key pair, for building multi-peer architectures. Rainway originated as a consumer game-streaming app (2017; consumer app wound down in 2022) and pivoted to the Stream SDK; the docs, Hub, and published packages remain live.
image: https://avatars.githubusercontent.com/u/25223986?v=4
layout: provider
modified: '2026-07-20'
name: Rainway
nav: Providers
network: true
overview: 'Rainway publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Peers API. Tagged areas include Company, Streaming, Application Streaming, WebRTC, and Game Streaming.


  The Rainway catalog on APIs.io includes 1 Spectral governance ruleset.


  Rainway''s developer surface includes documentation, getting-started guide, API reference, signup flow, authentication, and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Rainway API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: rainway-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 24.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.15
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 24.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rainway/rainway-2026-09-02T152822.png
security:
- kind: authentication
  name: Rainway Authentication
  slug: rainway-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rainway Domain Security
  slug: rainway-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: List Rainway network peers
  slug: rainway-list-network-peers
  url: https://artifacts.apis.io/rainway/skills/rainway-list-network-peers.md
slug: rainway
tags:
- Company
- Streaming
- Application Streaming
- WebRTC
- Game Streaming
- SDK
- Real-Time
- Developer Platform
website: https://docs.rainway.com
---
