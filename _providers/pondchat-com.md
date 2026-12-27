---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Pondchat Agentic Access
  operation_count: 5
  slug: pondchat-com-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: wss://pondchat.com
  baseurl_source: spec
  description: The Health API from Pondchat — 1 operation(s) for health.
  name: Pondchat Health API
  slug: pondchat-com-health-api
- baseURL: wss://pondchat.com
  baseurl_source: spec
  description: The Room API from Pondchat — 3 operation(s) for room.
  name: Pondchat Room API
  slug: pondchat-com-room-api
- baseURL: wss://pondchat.com
  baseurl_source: spec
  description: The Telegram API from Pondchat — 1 operation(s) for telegram.
  name: Pondchat Telegram API
  slug: pondchat-com-telegram-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/pondchat-com/capabilities/pondchat-com-capability-edges.yml
  title: Pondchat Business Capability Map
  type: CapabilityMap
  url: capabilities/pondchat-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pondchat-com/agentic-access/pondchat-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pondchat-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pondchat-com/rules/pondchat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pondchat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pondchat-com/json-ld/pondchat-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pondchat-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pondchat-com/vocabulary/pondchat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pondchat-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pondchat-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pondchat-com/data-model/pondchat-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pondchat-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pondchat-com/errors/pondchat-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pondchat-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pondchat-com/conformance/pondchat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pondchat-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pondchat-com/llms/pondchat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pondchat-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pondchat-com/a2a/pondchat-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pondchat-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pondchat-com/mcp/pondchat-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pondchat-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pondchat-com/well-known/pondchat-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pondchat-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pondchat-com/hosts/pondchat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pondchat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pondchat-com/vendors/pondchat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pondchat-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/pondchat-com/packages/pondchat-com-packages.yml
  title: ''
  type: SDKs
  url: packages/pondchat-com-packages.yml
- group: build
  href: https://artifacts.apis.io/pondchat-com/packages/pondchat-com-packages.yml
  title: ''
  type: Packages
  url: packages/pondchat-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/pondchat-com/security/pondchat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pondchat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pondchat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pondchat.com/docs/api/agent-pond.md
- group: docs
  title: ''
  type: APIReference
  url: https://pondchat.com/docs/api/mcp.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pondchat.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pondchat.com/terms
created: '2026-11-21'
description: Pondchat provides a secure, peer‑to‑peer video and text chat platform that runs entirely in the browser. Users can create a “pond” without signing up, installing software, or providing personal data. All media streams are encrypted end‑to‑end via WebRTC, and no content is stored on servers. The service emphasizes privacy, zero friction, and high‑performance communication, offering features like screen sharing, file transfer, and AI‑agent integration.
image: https://pondchat.com/og/home.png?v=2
jsonld:
- class_count: 11
  name: Pondchat Com Context
  property_count: 2
  slug: pondchat-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at pondchat.com.
  name: Pondchat MCP Server
  slug: pondchat-com-mcp-yml
modified: '2026-11-21'
name: Pondchat
nav: Providers
network: true
overview: 'Pondchat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, Room API, and Telegram API. Tagged areas include Company, Chat, Privacy, P2P, and Video.


  The Pondchat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pondchat''s developer surface includes documentation, API reference, and 21 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Pondchat API Rules
  rule_count: 39
  severity_counts:
    error: 33
    hint: 0
    info: 5
    warn: 1
  slug: pondchat-com-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.71
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 25.0
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Pondchat Domain Security
  slug: pondchat-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: pondchat-com-connect-room
  slug: pondchat-com-connect-room
  url: https://artifacts.apis.io/pondchat-com/skills/pondchat-com-connect-room.md
slug: pondchat-com
tags:
- Company
- Chat
- Privacy
- P2P
- Video
website: https://pondchat.com/
---
