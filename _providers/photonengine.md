---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Photon Engine Agentic Access
  operation_count: 8
  slug: photonengine-agentic-access
  summary_line: 8 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: wss://ns.exitgames.com:443
  baseurl_source: declared
  description: 'The core Photon protocol - NOT a REST or JSON API. Clients connect through a Name Server to a Master Server (matchmaking/lobby) and then a Game Server (room gameplay), exchanging a proprietary binary '
  name: Photon Realtime Transport Protocol
  slug: photonengine-realtime-transport-api
- description: 'Photon Unity Networking 2, the original high-level Unity multiplayer SDK layered over the Photon Realtime transport protocol (same binary messages, same UDP/TCP/WebSocket transports). Still supported '
  name: Photon PUN (Photon Unity Networking) API
  slug: photonengine-pun-api
- description: Photon's current-generation, high-level networking framework for Unity, supporting Shared Mode, Client-Host, and dedicated Server Mode topologies with state-authoritative simulation. Runs its own tick
  name: Photon Fusion Networking API
  slug: photonengine-fusion-api
- description: Photon's deterministic, ECS-based simulation framework that ships player inputs (not state) across all clients in lockstep, re-simulating identically on every machine. Transport is the shared Photon R
  name: Photon Quantum Deterministic Simulation API
  slug: photonengine-quantum-api
- description: Cross-platform low-latency voice chat built directly on top of Photon Realtime - it inherits Realtime's matchmaking, rooms, and interest groups and streams Opus-encoded audio frames as Realtime events
  name: Photon Voice API
  slug: photonengine-voice-api
- description: A separately billed Photon Cloud service (its own AppId type) for text messaging, presence, and friend lists, dedicated Chat Servers speaking the same Photon Realtime-style binary protocol over UDP/TC
  name: Photon Chat API
  slug: photonengine-chat-api
- description: Legacy UDP-based Unity netcode product from Exit Games. No longer actively developed and not recommended for new projects - superseded by Photon Fusion. Documented here for completeness since it remai
  name: Photon Bolt (Legacy, Deprecated)
  slug: photonengine-bolt-api
- baseURL: wss://ns.exitgames.com:443
  baseurl_source: declared
  description: Endpoint Photon's server calls to validate a connecting client's credentials. You implement this; Photon is the caller.
  name: Photon Engine Custom Authentication API
  slug: photonengine-custom-authentication-api
- baseURL: wss://ns.exitgames.com:443
  baseurl_source: declared
  description: Endpoints Photon's Game Server calls (HTTP POST) at points in a room's lifecycle. You implement these; Photon is the caller.
  name: Photon Engine Room Lifecycle WebHooks API
  slug: photonengine-room-lifecycle-webhooks-api
artifact_total: 19
asyncapis:
- description: AsyncAPI 2.6 description of Photon's **WebSocket transport** for the Photon Realtime binary protocol. Photon Realtime (and everything built on it - PUN, Fusion, Quantum, Voice, Chat) is **not** a JSON
  name: Photon Realtime Transport Protocol over WebSocket
  slug: photonengine-asyncapi
collections:
- collection_type: open
  name: Photon WebHooks and Webservice Contract Custom Authentication API
  slug: open-photonengine-custom-authentication-api
- collection_type: open
  name: Photon WebHooks and Webservice Contract Custom Authentication Room Lifecycle WebHooks API
  slug: open-photonengine-room-lifecycle-webhooks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.photonengine.com/feed/
- group: agent
  href: https://artifacts.apis.io/photonengine/agentic-access/photonengine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/photonengine-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/photonengine/security/photonengine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/photonengine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/photonengine/security/photonengine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photonengine-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exitgames
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/photon-engine
- group: company
  title: ''
  type: Website
  url: https://www.photonengine.com
- group: docs
  title: ''
  type: Documentation
  url: https://doc.photonengine.com
- group: commercial
  href: https://artifacts.apis.io/photonengine/plans/photonengine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photonengine-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/photonengine/rate-limits/photonengine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/photonengine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/photonengine/finops/photonengine-finops.yml
  title: ''
  type: FinOps
  url: finops/photonengine-finops.yml
created: '2026-07-03'
description: Photon Engine (Exit Games) builds cross-platform multiplayer game networking backends - Photon Fusion, Photon Quantum, Photon Unity Networking (PUN), Photon Voice, Photon Chat, and the legacy Photon Bolt - all layered on the proprietary Photon Realtime transport protocol. Photon's core product is protocol-first and SDK-first, not REST-first - game clients exchange a custom binary message format (operation requests, operation responses, and events) with Name Server, Master Server, and Game Server roles, over UDP or TCP by default and, importantly, over WebSocket (ws:// unsecured, wss:// secured on port 443) as a first-class documented transport for WebGL and browser-hosted clients. Photon's own hosted surface exposes no general-purpose callable REST API for gameplay; the only genuinely HTTP surfaces are outbound - Room Lifecycle WebHooks (Photon POSTs room/join/leave/event/property/close notifications to a developer-hosted URL) and the Custom Authentication webservice contract
  (Photon calls out to a developer-hosted HTTP(S) endpoint to validate client tokens before allowing a connection). Pricing and account management are handled through the Photon Cloud Dashboard web UI, not a documented public REST API.
finops:
- has_sources: true
  method: generated
  name: Photon Engine Finops
  primary_unit: ''
  service_category: Gaming and Multiplayer Networking
  slug: photonengine-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/photonengine.png
layout: provider
modified: '2026-10-06'
name: Photon Engine
nav: Providers
network: true
overview: 'Photon Engine publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Photon Realtime Transport Protocol, Custom Authentication API, Room Lifecycle WebHooks API, and 6 more. Tagged areas include Gaming, Multiplayer, Real-Time, Netcode, and Game Networking.


  The Photon Engine catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Photon Engine''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: Photon Engine Plans Pricing
  plan_count: 6
  slug: photonengine-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Photon Engine Rate Limits
  slug: photonengine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Photon Engine — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: photonengine-asyncapi-spectral-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.39
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.8
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/photonengine/photonengine-2026-08-17T081233.png
security:
- kind: domain-security
  name: Photon Engine Domain Security
  slug: photonengine-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Photon Engine Vulnerability Disclosure
  slug: photonengine-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: photonengine
tags:
- Gaming
- Multiplayer
- Real-Time
- Netcode
- Game Networking
- WebSocket
- Binary Protocol
website: https://www.photonengine.com
---
