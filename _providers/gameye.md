---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Gameye Agentic Access
  operation_count: 17
  slug: gameye-agentic-access
  summary_line: 17 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.production-gameye.gameye.net
  baseurl_source: declared
  description: The Artifacts API from Gameye — 1 operation(s) for artifacts.
  name: Gameye Artifacts API
  slug: gameye-artifacts-api
- baseURL: https://api.production-gameye.gameye.net
  baseurl_source: declared
  description: The Available Location API from Gameye — 1 operation(s) for available location.
  name: Gameye Available Location API
  slug: gameye-available-location-api
- baseURL: https://api.production-gameye.gameye.net
  baseurl_source: declared
  description: The Logs API from Gameye — 1 operation(s) for logs.
  name: Gameye Logs API
  slug: gameye-logs-api
- baseURL: https://api.production-gameye.gameye.net
  baseurl_source: declared
  description: The Session API from Gameye — 4 operation(s) for session.
  name: Gameye Session API
  slug: gameye-session-api
- baseURL: https://api.production-gameye.gameye.net
  baseurl_source: declared
  description: The Tag API from Gameye — 1 operation(s) for tag.
  name: Gameye Tag API
  slug: gameye-tag-api
- baseURL: https://api.production-gameye.gameye.net
  baseurl_source: declared
  description: The Application API from Gameye — 4 operation(s) for application.
  name: Gameye Application API
  slug: gameye-application-api
- baseURL: https://api.production-gameye.gameye.net
  baseurl_source: declared
  description: The Region API from Gameye — 1 operation(s) for region.
  name: Gameye Region API
  slug: gameye-region-api
- baseURL: https://api.production-gameye.gameye.net
  baseurl_source: declared
  description: The Token API from Gameye — 1 operation(s) for token.
  name: Gameye Token API
  slug: gameye-token-api
arazzos:
- description: Pick an available region for an image, start a session, and read its host/ports.
  name: Allocate a Gameye session and get its connection address
  slug: gameye-allocate-session
- description: Start a session, register players joining, then remove players leaving.
  name: Manage the player roster on a Gameye session
  slug: gameye-player-lifecycle
- description: Pull a session's logs, terminate it, then download a diagnostic artifact.
  name: Stream logs, stop a Gameye session, and download an artifact
  slug: gameye-session-teardown
artifact_total: 25
collections:
- collection_type: open
  name: Gameye Session Artifacts API
  slug: open-gameye-artifacts-api
- collection_type: open
  name: Gameye Session Artifacts Available Location API
  slug: open-gameye-available-location-api
- collection_type: open
  name: Gameye Session Artifacts Logs API
  slug: open-gameye-logs-api
- collection_type: open
  name: Gameye Artifacts Session API
  slug: open-gameye-session-api
- collection_type: open
  name: Gameye Session Artifacts Tag API
  slug: open-gameye-tag-api
common:
- group: commercial
  href: https://artifacts.apis.io/gameye/plans/gameye-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gameye-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/gameye/capabilities/gameye-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/gameye-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/gameye/overlays/gameye-session-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gameye-session-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://gameye.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gameye.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://gameye.com/docs/api-v2/
- group: docs
  title: ''
  type: APIReference
  url: https://gameye.com/docs/api-v2/
- group: start
  title: ''
  type: GettingStarted
  url: https://gameye.com/docs/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://gameye.com/docs/support/getting-support/
- group: company
  title: ''
  type: Blog
  url: https://gameye.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Gameye
- group: operate
  title: ''
  type: Roadmap
  url: https://gameye.com/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://gameye.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://trial.gameye.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gameye.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gameye.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://gameye.com/status/
- group: operate
  title: ''
  type: ChangeLog
  url: https://gameye.com/docs/changelogs/
- group: operate
  href: https://artifacts.apis.io/gameye/changelog/gameye-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gameye-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gameye/authentication/gameye-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gameye-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gameye/security/gameye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gameye-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gameye/agentic-access/gameye-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gameye-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/gameye/packages/gameye-packages.yml
  title: ''
  type: Packages
  url: packages/gameye-packages.yml
- group: build
  href: https://artifacts.apis.io/gameye/packages/gameye-packages.yml
  title: ''
  type: SDKs
  url: packages/gameye-packages.yml
- group: agent
  href: https://artifacts.apis.io/gameye/well-known/gameye-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gameye-well-known.yml
- group: other
  href: https://artifacts.apis.io/gameye/well-known/gameye-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/gameye-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/gameye/mcp/gameye-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gameye-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gameye/llms/gameye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gameye-llms.txt
- group: design
  href: https://artifacts.apis.io/gameye/conformance/gameye-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gameye-conformance.yml
- group: design
  href: https://artifacts.apis.io/gameye/errors/gameye-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gameye-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gameye/lifecycle/gameye-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gameye-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/gameye/sandbox/gameye-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gameye-sandbox.yml
- group: design
  href: https://artifacts.apis.io/gameye/conventions/gameye-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gameye-conventions.yml
- group: design
  href: https://artifacts.apis.io/gameye/data-model/gameye-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gameye-data-model.yml
- group: agent
  href: https://artifacts.apis.io/gameye/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gameye/arazzo/gameye-allocate-session.yml
  title: ''
  type: Arazzo
  url: arazzo/gameye-allocate-session.yml
- group: design
  href: https://artifacts.apis.io/gameye/arazzo/gameye-player-lifecycle.yml
  title: ''
  type: Arazzo
  url: arazzo/gameye-player-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gameye/arazzo/gameye-session-teardown.yml
  title: ''
  type: Arazzo
  url: arazzo/gameye-session-teardown.yml
- group: commercial
  href: https://artifacts.apis.io/gameye/terms/gameye-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gameye-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gameye/privacy/gameye-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gameye-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gameye/eligibility/gameye-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gameye-eligibility.yml
created: '2026-07-17'
description: Gameye is a managed game server orchestration platform for multiplayer game studios, founded in 2017 in Rotterdam (Gameye B.V.). It runs dedicated, containerized game servers across bare metal, cloud, and edge providers behind a single REST API — the Session API. Studios call POST /session with a region and a Docker image; Gameye selects the best available location, starts a container in about half a second, and returns the host IP and mapped ports players connect to. Capacity-based pricing carries no egress fees, and the platform is matchmaker-agnostic (Pragma Engine, Nakama, PlayFab, FlexMatch). Gameye has orchestrated 120M+ sessions with a 99.99% uptime SLA and serves studios including Torn Banner Studios (Chivalry 2) and Remedy Entertainment.
finops:
- has_sources: true
  method: derived
  name: Gameye Finops
  primary_unit: vcpu/hr
  service_category: ''
  slug: gameye-finops
  template: false
image: https://static.gameye.com/images/android-chrome-512x512.png
layout: provider
modified: '2026-07-19'
name: Gameye
nav: Providers
network: true
overview: 'Gameye publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Artifacts API, Available Location API, Logs API, and 5 more. Tagged areas include Company, Game Server Hosting, Game Server Orchestration, Multiplayer, and Containers.


  The Gameye catalog on APIs.io includes 1 Spectral governance ruleset.


  Gameye''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Gameye Plans Pricing
  plan_count: 5
  slug: gameye-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Gameye API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 8
  slug: gameye-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 58.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.54
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 53.9
    developer_ergonomics: 73.2
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 64.3
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/gameye/gameye-2026-07-25T215424.png
security:
- kind: authentication
  name: Gameye Authentication
  slug: gameye-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gameye Domain Security
  slug: gameye-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Allocate a game session and get a connection address
  slug: gameye-allocate-and-connect
- name: Track players joining and leaving a session
  slug: gameye-manage-players
- name: Tear down a session and collect its logs and artifacts
  slug: gameye-teardown-and-collect-logs
slug: gameye
tags:
- Company
- Game Server Hosting
- Game Server Orchestration
- Multiplayer
- Containers
- Infrastructure
- Gaming
- Edge Computing
- DevOps
website: https://gameye.com
---
