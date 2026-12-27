---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Whisper Security Agentic Access
  operation_count: 13
  slug: whisper-online-agentic-access
  summary_line: 13 operations · 1 acting
api_count: 1
apis:
- description: 'The documented front door for both halves of the platform: POST https://graph.whisper.online/api/query runs openCypher against WhisperGraph (41 node labels, 52 edge types; identify, assess, explain, w'
  name: WhisperGraph and Control Plane (Cypher API)
  slug: whispergraph-control-plane
- description: 'Hosted remote MCP server at https://mcp.whisper.security (Streamable HTTP, protocol revisions up to 2025-11-25) advertising seven read-only tools (query, explain_indicator, explain_schema, read_docs, '
  name: WhisperGraph MCP Server
  slug: whispergraph-mcp-server
- description: 'Agent2Agent surface: an A2A 1.0-shaped card at https://whisper.online/.well-known/agent-card.json (version 0.219.2, provider Whisper Security, JSONRPC binding, capabilities object, 37 skills — 15 keyl'
  name: Whisper A2A Agent
  slug: whisper-a2a-agent
- description: RFC 9083 Registration Data Access Protocol for agent identities (application/rdap+json, rdapConformance rdap_level_0) at https://rdap.whisper.online/ip/{address}, with /help, a per-agent /transparency
  name: Whisper RDAP and Identity Verification
  slug: whisper-rdap
- baseURL: https://graph.whisper.online
  baseurl_source: declared
  description: The A2a API from Whisper Security — 1 operation(s) for a2a.
  name: Whisper Security A2a API
  phrasing_intents:
  - id: a2aSendMessage
    intent: Send a message to an agent over A2A
    question: How do I send a JSON-RPC message to an agent over A2A?
  phrasing_ops: 1
  slug: whisper-online-a2a-api
- baseURL: https://graph.whisper.online
  baseurl_source: declared
  conformant_ops: 0
  description: The Checkpoint API from Whisper Security — 4 operation(s) for checkpoint.
  name: Whisper Security Checkpoint API
  phrasing_intents:
  - id: ledgerCheckpoint
    intent: Get a signed checkpoint of the ledger
    question: Is there a signed note of the identity transparency ledger?
  - id: ledgerCheckpointKey
    intent: Get the public key for verifying checkpoints
    question: Which public key signs the ledger checkpoints?
  - id: ledgerStatusList
    intent: Get revocation status of issued identities
    question: Which issued identities have been revoked?
  - id: ledgerOtsLatestConfirmed
    intent: Get the latest OpenTimestamps-confirmed checkpoint
    question: When was the ledger last anchored in an external timestamp?
  phrasing_ops: 4
  slug: whisper-online-checkpoint-api
- baseURL: https://graph.whisper.online
  baseurl_source: declared
  description: The Consistency API from Whisper Security — 1 operation(s) for consistency.
  name: Whisper Security Consistency API
  phrasing_intents:
  - id: ledgerConsistency
    intent: Prove the ledger is append-only
    question: Can I prove that an earlier ledger checkpoint is a prefix of a later one?
  phrasing_ops: 1
  slug: whisper-online-consistency-api
- baseURL: https://graph.whisper.online
  baseurl_source: declared
  conformant_ops: 0
  description: The Inclusion API from Whisper Security — 1 operation(s) for inclusion.
  name: Whisper Security Inclusion API
  phrasing_intents:
  - id: ledgerInclusion
    intent: Prove an identity statement is in a ledger
    question: Is a specific statement included in the ledger?
  phrasing_ops: 1
  slug: whisper-online-inclusion-api
- baseURL: https://graph.whisper.online
  baseurl_source: declared
  description: The Menu API from Whisper Security — 1 operation(s) for menu.
  name: Whisper Security Menu API
  phrasing_intents:
  - id: menu
    intent: List live services
    question: Which services are live right now?
  phrasing_ops: 1
  slug: whisper-online-menu-api
- baseURL: https://graph.whisper.online
  baseurl_source: declared
  description: The Query API from Whisper Security — 1 operation(s) for query.
  name: Whisper Security Query API
  phrasing_intents:
  - id: query
    intent: Run a graph read or control command
    question: How do I run a Cypher query against the graph without an API key?
  phrasing_ops: 1
  slug: whisper-online-query-api
- baseURL: https://graph.whisper.online
  baseurl_source: declared
  description: The Tile API from Whisper Security — 1 operation(s) for tile.
  name: Whisper Security Tile API
  phrasing_intents:
  - id: ledgerTile
    intent: Get a Merkle ledger tile
    question: Can I fetch a single Merkle tree tile from the ledger?
  phrasing_ops: 1
  slug: whisper-online-tile-api
- baseURL: https://graph.whisper.online
  baseurl_source: declared
  conformant_ops: 1
  description: The Verify Identity API from Whisper Security — 1 operation(s) for verify identity.
  name: Whisper Security Verify Identity API
  phrasing_intents:
  - id: verifyIdentity
    intent: Check whether an address is a real Whisper agent identity
    question: Is this address still a real Whisper agent identity?
  phrasing_ops: 1
  slug: whisper-online-verify-identity-api
- baseURL: https://graph.whisper.online
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Whisper Security — 2 operation(s) for .well known.
  name: Whisper Security .well Known API
  phrasing_intents:
  - id: agentCard
    intent: Get the agent card
    question: Which skills does my agent card list?
  - id: agentOnboarding
    intent: Get the agent onboarding manifest
    question: How do I turn an email into a routable agent identity?
  phrasing_ops: 2
  slug: whisper-online-well-known-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/whisper-online/capabilities/whisper-online-capability-edges.yml
  title: Whisper Security Business Capability Map
  type: CapabilityMap
  url: capabilities/whisper-online-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/whisper-online/overlays/whisper-online-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/whisper-online-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://whisper.online/
- group: docs
  title: ''
  type: Documentation
  url: https://whisper.online/docs
- group: docs
  title: ''
  type: APIReference
  url: https://whisper.online/docs/control-plane
- group: start
  title: ''
  type: GettingStarted
  url: https://whisper.online/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.whisper.security
- group: start
  title: ''
  type: SignUp
  url: https://console.whisper.security/sign-up
- group: start
  title: ''
  type: Login
  url: https://console.whisper.online
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whisper-sec
- group: company
  title: ''
  type: Blog
  url: https://www.whisper.security/resources/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.whisper.security/docs/reference/changelog
- group: operate
  href: https://artifacts.apis.io/whisper-online/changelog/whisper-online-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/whisper-online-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.whisper.security
- group: operate
  title: ''
  type: Support
  url: https://www.whisper.security/docs/reference/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whisper.online/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whisper.online/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/whispersecurity/
- group: other
  title: ''
  type: X
  url: https://x.com/WhisperSecTech
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Whisper-Security
- group: agent
  href: https://artifacts.apis.io/whisper-online/llms/whisper-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whisper-online-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://whisper.online/llms.txt
- group: other
  href: https://artifacts.apis.io/whisper-online/a2a/whisper-online-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/whisper-online-a2a.yml
- group: agent
  href: https://artifacts.apis.io/whisper-online/mcp/whisper-online-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whisper-online-mcp.yml
- group: build
  href: https://artifacts.apis.io/whisper-online/mcp/whisper-online-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/whisper-online-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/whisper-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: whisper-identity (provider-published SKILL.md)
  type: AgentSkill
  url: https://whisper.online/.well-known/skills/whisper-identity/SKILL.md
- group: agent
  href: https://artifacts.apis.io/whisper-online/well-known/whisper-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whisper-online-well-known.yml
- group: auth
  href: https://artifacts.apis.io/whisper-online/well-known/whisper-online-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/whisper-online-security.txt
- group: build
  href: https://artifacts.apis.io/whisper-online/packages/whisper-online-packages.yml
  title: ''
  type: Packages
  url: packages/whisper-online-packages.yml
- group: build
  href: https://artifacts.apis.io/whisper-online/packages/whisper-online-packages.yml
  title: ''
  type: SDKs
  url: packages/whisper-online-packages.yml
- group: build
  href: https://artifacts.apis.io/whisper-online/cli/whisper-online-cli.yml
  title: ''
  type: CLI
  url: cli/whisper-online-cli.yml
- group: design
  href: https://artifacts.apis.io/whisper-online/conformance/whisper-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whisper-online-conformance.yml
- group: design
  href: https://artifacts.apis.io/whisper-online/lifecycle/whisper-online-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/whisper-online-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/whisper-online/lifecycle/whisper-online-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/whisper-online-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/whisper-online/plans/whisper-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whisper-online-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whisper-online/rate-limits/whisper-online-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whisper-online-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/whisper-online/conventions/whisper-online-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whisper-online-conventions.yml
- group: start
  href: https://artifacts.apis.io/whisper-online/sandbox/whisper-online-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/whisper-online-sandbox.yml
- group: design
  href: https://artifacts.apis.io/whisper-online/data-model/whisper-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whisper-online-data-model.yml
- group: auth
  href: https://artifacts.apis.io/whisper-online/authentication/whisper-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whisper-online-authentication.yml
- group: auth
  href: https://artifacts.apis.io/whisper-online/scopes/whisper-online-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/whisper-online-scopes.yml
- group: design
  href: https://artifacts.apis.io/whisper-online/errors/whisper-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whisper-online-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/whisper-online/security/whisper-online-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/whisper-online-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/whisper-online/security/whisper-online-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/whisper-online-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/whisper-online/security/whisper-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whisper-online-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/whisper-online/agentic-access/whisper-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whisper-online-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/whisper-online/regulatory/whisper-online-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/whisper-online-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://whisper.online/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.whisper.security/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://whisper.online/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://whisper.online/privacy
- group: operate
  title: ''
  type: SupportLifetime
  url: https://www.whisper.security/docs/ai/mcp/deprecation
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.whisper.security/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/whisper-online/terms/whisper-online-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/whisper-online-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/whisper-online/privacy/whisper-online-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/whisper-online-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/whisper-online/deprecation/whisper-online-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/whisper-online-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/whisper-online/eligibility/whisper-online-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/whisper-online-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/whisper-online/data-license/whisper-online-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/whisper-online-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/whisper-sec/whisper-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/whisper-sec/whisper-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/whisper-sec/whisper-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/whisper-sec/whisper-adapters
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://whisper.online/.well-known/skills/index.json
created: '2026-09-19'
description: Whisper Security (viaGraph B.V., Amsterdam; AS219419) gives AI agents a real, routable IPv6 /128 address as their identity — allocated from its own 2a04:2a01::/32, published in reverse DNS, RDAP/WHOIS and an RFC 6962 transparency log, and DANE-pinned in DNSSEC-signed DNS so anyone can verify an agent with dig, whois and curl and no Whisper account. One Cypher endpoint (POST /api/query) carries both the keyless WhisperGraph — an internet-infrastructure and threat-intelligence graph answering who runs a host and whether it is safe, with the evidence chain — and the keyed control plane CALL whisper.agents (register, connect, policy, logs, revoke). The same surface is published as an OpenAPI 3.1 contract, an A2A 1.0 agent card with 37 skills, a hosted OAuth MCP server, a stdio MCP server inside the MIT whisper CLI, npm/PyPI SDKs, and llms.txt.
finops:
- has_sources: true
  method: derived
  name: Whisper Security Finops
  primary_unit: ''
  service_category: ''
  slug: whisper-online-finops
  template: true
image: https://whisper.online/logo.png
layout: provider
mcp_servers:
- description: Whisper Security ships two MCP surfaces over one graph. (1) A hosted remote server at https://mcp.whisper.security (Streamable HTTP, protocol revisions negotiated up to 2025-11-25) that advertises sev
  name: Whisper Security MCP Server
  slug: whisper-graph
modified: '2026-09-19'
name: Whisper Security
nav: Providers
network: true
overview: 'Whisper Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including A2a API, Checkpoint API, Consistency API, and 10 more. Tagged areas include Agent Identity, Agents, IPv6, DNS, and DNSSEC.


  The Whisper Security catalog on APIs.io includes 1 Spectral governance ruleset.


  Whisper Security''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, changelog, support, and 57 more developer resources.'
plans:
- name: Whisper Security Plans Pricing
  plan_count: 0
  slug: whisper-online-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Whisper Security Rate Limits
  slug: whisper-online-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Whisper Security API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: whisper-online-rules
scopes:
- name: Whisper Security Scopes
  scope_count: 4
  slug: whisper-online-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.42
      facet: regulatory
      mean: 15.1
      score: 64.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.09
  coverage:
    artifact_dirs: 44
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 62.2
    developer_ergonomics: 76.7
    discoverability: 91.7
    operational_transparency: 81.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 64.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whisper-online/whisper-online-2026-10-11T194341.png
security:
- kind: authentication
  name: Whisper Security Authentication
  slug: whisper-online-authentication
  summary_line: apiKey/http-bearer/oauth2/network-identity · 5 schemes
- kind: domain-security
  name: Whisper Security Domain Security
  slug: whisper-online-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Whisper Security Vulnerability Disclosure
  slug: whisper-online-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Assess a destination before connecting to it
  slug: whisper-online-assess-before-connect
  url: https://artifacts.apis.io/whisper-online/skills/whisper-online-assess-before-connect.md
- name: Verify an agent identity keylessly and check it against the ledger
  slug: whisper-online-verify-agent-identity
  url: https://artifacts.apis.io/whisper-online/skills/whisper-online-verify-agent-identity.md
- name: whisper-identity
  slug: whisper-online-whisper-identity
  url: https://artifacts.apis.io/whisper-online/skills/whisper-online-whisper-identity.md
slug: whisper-online
tags:
- Agent Identity
- Agents
- IPv6
- DNS
- DNSSEC
- Threat Intelligence
- Security
- Egress
- A2A
- MCP
- RDAP
- Transparency Log
- Graph Database
- Agent-Native
- Netherlands
website: https://whisper.online/
---
