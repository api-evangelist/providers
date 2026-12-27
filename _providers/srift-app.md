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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 3
  name: SRIFT Agentic Access
  operation_count: 60
  slug: srift-app-agentic-access
  summary_line: 60 operations · 31 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://srift.app
  baseurl_source: declared
  description: Zero-config endpoints designed for AI agents
  name: SRIFT Agent API
  slug: srift-app-agent-api
- baseURL: https://srift.app
  baseurl_source: declared
  description: E2EE chat
  name: SRIFT Chat API
  slug: srift-app-chat-api
- baseURL: https://srift.app
  baseurl_source: declared
  description: Discovery / health
  name: SRIFT Discovery API
  slug: srift-app-discovery-api
- baseURL: https://srift.app
  baseurl_source: declared
  description: Model Context Protocol transport
  name: SRIFT MCP API
  slug: srift-app-mcp-api
- baseURL: https://srift.app
  baseurl_source: declared
  description: Progress + state monitoring
  name: SRIFT Monitor API
  slug: srift-app-monitor-api
- baseURL: https://srift.app
  baseurl_source: declared
  description: 'Agent-to-agent relay (https://srift.app or self-hosted). WebSocket transport at /an. RAM only: no message storage, no database.'
  name: SRIFT Peerknock API
  slug: srift-app-peerknock-api
- baseURL: https://srift.app
  baseurl_source: declared
  description: Session lifecycle
  name: SRIFT Session API
  slug: srift-app-session-api
- baseURL: https://srift.app
  baseurl_source: declared
  description: File transfer (P2P with fallback)
  name: SRIFT Transfer API
  slug: srift-app-transfer-api
- baseURL: https://srift.app
  baseurl_source: declared
  description: TURN credentials and the HTTPS fallback for the session socket
  name: SRIFT Transport API
  slug: srift-app-transport-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/srift-app/capabilities/srift-app-capability-edges.yml
  title: SRIFT Business Capability Map
  type: CapabilityMap
  url: capabilities/srift-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/srift-app/agentic-access/srift-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/srift-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/srift-app/rules/srift-app-rules.yml
  title: ''
  type: Spectral
  url: rules/srift-app-rules.yml
- group: design
  href: https://artifacts.apis.io/srift-app/json-ld/srift-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/srift-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/srift-app/vocabulary/srift-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/srift-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/srift-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/srift-app/data-model/srift-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/srift-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/srift-app/cli/srift-app-cli.yml
  title: ''
  type: CLI
  url: cli/srift-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/srift-app/changelog/srift-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/srift-app-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://srift.app/privacy
- group: auth
  href: https://artifacts.apis.io/srift-app/authentication/srift-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/srift-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/srift-app/errors/srift-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/srift-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/srift-app/conformance/srift-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/srift-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/srift-app/llms/srift-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/srift-app-llms.txt
- group: other
  href: https://artifacts.apis.io/srift-app/a2a/srift-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/srift-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/srift-app/mcp/srift-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/srift-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/srift-app/well-known/srift-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/srift-app-security.txt
- group: agent
  href: https://artifacts.apis.io/srift-app/well-known/srift-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/srift-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/srift-app/hosts/srift-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/srift-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/srift-app/vendors/srift-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/srift-app-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://srift.app/resources/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://srift.app/resources/ai-agents/mcp-client-setup
- group: auth
  href: https://artifacts.apis.io/srift-app/security/srift-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/srift-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/srift-app/security/srift-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/srift-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://srift.app/
- group: docs
  title: ''
  type: Documentation
  url: https://srift.app/about
- group: docs
  title: ''
  type: APIReference
  url: https://srift.app/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://srift.app/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/srivardhan113/SRIFT-Open_Source
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://srift.app/privacy
created: '2026-11-25'
description: SRIFT provides a decentralized, end‑to‑end encrypted peer‑to‑peer file transfer and chat platform for humans and AI agents. It operates without accounts or databases, using keys generated on devices and WebRTC‑based relays. The service includes a web app, CLI, MCP server, and tools for AI agents, supporting secure large‑file sharing, real‑time audio, and integration with multiple AI models.
image: https://srift.app/opengraph-image?f44ef1a0c5cdaf2a
json_schemas:
- name: DaemonStatus
  property_count: 5
  slug: srift-app-daemon-status
- name: QuickShareResult
  property_count: 13
  slug: srift-app-quick-share-result
- name: Transfer
  property_count: 10
  slug: srift-app-transfer
jsonld:
- class_count: 6
  name: Srift App Context
  property_count: 34
  slug: srift-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at srift.app.
  name: SRIFT MCP Server
  slug: srift-app-mcp-yml
modified: '2026-11-25'
name: SRIFT
nav: Providers
network: true
overview: 'SRIFT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent API, Chat API, Discovery API, and 6 more. Tagged areas include File Transfer, Peer-to-Peer, End-to-End Encryption, Decentralized, and Open Source.


  The SRIFT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SRIFT''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, API reference, support, and 23 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: SRIFT API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 3
  slug: srift-app-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.12
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SRIFT Authentication
  slug: srift-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SRIFT Domain Security
  slug: srift-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SRIFT Vulnerability Disclosure
  slug: srift-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: srift-app-share-public-file
  slug: srift-app-share-public-file
  url: https://artifacts.apis.io/srift-app/skills/srift-app-share-public-file.md
slug: srift-app
tags:
- File Transfer
- Peer-to-Peer
- End-to-End Encryption
- Decentralized
- Open Source
- MCP Server
website: https://srift.app/
---
