---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 1
  name: TunnelMind Agentic Access
  operation_count: 117
  slug: tunnelmind-ai-agentic-access
  summary_line: 117 operations · 29 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: 'Cross-lens internet verification API: look up domains, entities, IPs and ad-supply paths across the Scry, Sigil, Tracker and GhostRoute lenses, get per-lens coverage and a fused verdict, run pre-actio'
  name: TunnelMind Data API
  slug: tunnelmind-data-api
- description: 'Free IPv4 lookups against a distributed attacker-observation corpus: per-IP risk, ASN and country rollups, campaign membership, top-actor lists, recent observations and tool or operator attribution. S'
  name: Scry
  slug: scry
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: The Agents API from TunnelMind, for agents.
  name: TunnelMind Agents API
  slug: tunnelmind-ai-agents-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: Signed, hash-chained audit log — tamper-evident record of all API calls
  name: TunnelMind Audit API
  slug: tunnelmind-ai-audit-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: BGP routing-anomaly observation — RIPEstat-sourced hijack/RPKI events against a watchlist (witnessability)
  name: TunnelMind BGP API
  slug: tunnelmind-ai-bgp-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: The Compliance API from TunnelMind, for compliance.
  name: TunnelMind Compliance API
  slug: tunnelmind-ai-compliance-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: The Cross-Lens API from TunnelMind, for cross-lens.
  name: TunnelMind Cross Lens API
  slug: tunnelmind-ai-cross-lens-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: Live edge probes for HTTP headers, stack, robots.txt, and agent surface
  name: TunnelMind Domain Intelligence API
  slug: tunnelmind-ai-domain-intelligence-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: The GhostRoute API from TunnelMind, for ghostroute.
  name: TunnelMind Ghost Route API
  slug: tunnelmind-ai-ghostroute-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: Self-serve API key inspection and revocation
  name: TunnelMind Key Management API
  slug: tunnelmind-ai-key-management-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: The Keys API from TunnelMind, for keys.
  name: TunnelMind Keys API
  slug: tunnelmind-ai-keys-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: The Meta API from TunnelMind, for meta.
  name: TunnelMind Meta API
  slug: tunnelmind-ai-meta-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: The Receipts API from TunnelMind, for receipts.
  name: TunnelMind Receipts API
  slug: tunnelmind-ai-receipts-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: Agentic supply-chain verification — ads.txt authorization checks for ad-buying agents
  name: TunnelMind Sigil API
  slug: tunnelmind-ai-sigil-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: API health and connectivity
  name: TunnelMind Status API
  slug: tunnelmind-ai-status-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: Async task lifecycle — poll or stream results of background intel probes
  name: TunnelMind Tasks API
  slug: tunnelmind-ai-tasks-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: Normalized surveillance tracker database (domains and entities)
  name: TunnelMind Tracker Data API
  slug: tunnelmind-ai-tracker-data-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: Public tamper-detection for signed TunnelMind / ATAP receipts
  name: TunnelMind Verification API
  slug: tunnelmind-ai-verification-api
- baseURL: https://data.tunnelmind.ai
  baseurl_source: declared
  description: The Verify API from TunnelMind, for verify.
  name: TunnelMind Verify API
  slug: tunnelmind-ai-verify-api
artifact_total: 39
common:
- group: auth
  title: ''
  type: Security
  url: https://data.tunnelmind.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/tunnelmind-ai/security/tunnelmind-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tunnelmind-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/tunnelmind-ai/agentic-access/tunnelmind-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tunnelmind-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tunnelmind-ai/rate-limits/tunnelmind-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tunnelmind-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tunnelmind-ai/plans/tunnelmind-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tunnelmind-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tunnelmind-ai/rules/tunnelmind-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tunnelmind-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tunnelmind-ai/json-ld/tunnelmind-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tunnelmind-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/tunnelmind-ai/vocabulary/tunnelmind-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tunnelmind-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tunnelmind-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tunnelmind-ai/data-model/tunnelmind-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tunnelmind-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/tunnelmind-ai/conventions/tunnelmind-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tunnelmind-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tunnelmind-ai/lifecycle/tunnelmind-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tunnelmind-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tunnelmind-ai/lifecycle/tunnelmind-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tunnelmind-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tunnelmind-ai/errors/tunnelmind-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tunnelmind-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tunnelmind-ai/conformance/tunnelmind-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tunnelmind-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/tunnelmind-ai/a2a/tunnelmind-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tunnelmind-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/tunnelmind-ai/mcp/tunnelmind-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tunnelmind-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/tunnelmind-ai/well-known/tunnelmind-ai-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tunnelmind-ai-data-security.txt
- group: agent
  href: https://artifacts.apis.io/tunnelmind-ai/well-known/tunnelmind-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tunnelmind-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tunnelmind-ai/hosts/tunnelmind-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tunnelmind-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tunnelmind-ai/vendors/tunnelmind-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tunnelmind-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/tunnelmind-ai/packages/tunnelmind-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/tunnelmind-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/tunnelmind-ai/packages/tunnelmind-ai-packages.yml
  title: ''
  type: Packages
  url: packages/tunnelmind-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/tunnelmind-ai/authentication/tunnelmind-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tunnelmind-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tunnelmind-ai/security/tunnelmind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tunnelmind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tunnelmind.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TunnelMind
- group: commercial
  title: ''
  type: Pricing
  url: https://data.tunnelmind.ai/v1/pricing
created: '2026-12-24'
description: 'TunnelMind is an internet research house that publishes signed, offline-verifiable observations rather than verdicts. Its Data API joins four lenses over one observation graph: Scry (attacker and threat intelligence by IP, ASN and campaign), Sigil (programmatic ad-supply trust: ads.txt, sellers.json, OpenRTB SupplyChain), Tracker (the surveillance economy: tracker domains, entity ownership, IAB TCF purposes) and GhostRoute (routing and certificate integrity), into cross-lens verdicts with Ed25519-signed receipts. Both the Data API and the free Scry lookup service are exposed as remote MCP servers, and paid machine calls settle with x402 in USDC.'
json_schemas:
- name: AgentIssuerRecord
  property_count: 15
  slug: tunnelmind-ai-agent-issuer-record
- name: AuditEntry
  property_count: 11
  slug: tunnelmind-ai-audit-entry
- name: DomainRecord
  property_count: 27
  slug: tunnelmind-ai-domain-record
- name: EntityRecord
  property_count: 10
  slug: tunnelmind-ai-entity-record
- name: Timing
  property_count: 7
  slug: tunnelmind-ai-timing
- name: TollboothAgentRecord
  property_count: 20
  slug: tunnelmind-ai-tollbooth-agent-record
jsonld:
- class_count: 27
  name: Tunnelmind Ai Context
  property_count: 152
  slug: tunnelmind-ai-context
layout: provider
mcp_servers:
- description: ''
  name: TunnelMind Data MCP (remote)
  slug: tunnelmind-data-mcp-remote
- description: ''
  name: Scry MCP (remote)
  slug: scry-mcp-remote
modified: '2026-12-24'
name: TunnelMind
nav: Providers
network: true
overview: 'TunnelMind publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Data API, Agents API, Audit API, and 16 more. Tagged areas include Company, Threat Intelligence, AdTech, Privacy, and MCP.


  The TunnelMind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TunnelMind''s developer surface includes authentication, pricing, and 26 more developer resources.'
plans:
- name: TunnelMind Plans Pricing
  plan_count: 4
  slug: tunnelmind-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 8
  name: TunnelMind Rate Limits
  slug: tunnelmind-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: TunnelMind API Rules
  rule_count: 68
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 13
  slug: tunnelmind-ai-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.21
  coverage:
    artifact_dirs: 26
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 81.3
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TunnelMind Authentication
  slug: tunnelmind-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TunnelMind Domain Security
  slug: tunnelmind-ai-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: TunnelMind Vulnerability Disclosure
  slug: tunnelmind-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: ad-supply-verification
  slug: tunnelmind-ai-ad-supply-verification
  url: https://artifacts.apis.io/tunnelmind-ai/skills/tunnelmind-ai-ad-supply-verification.md
- name: agent-preflight
  slug: tunnelmind-ai-agent-preflight
  url: https://artifacts.apis.io/tunnelmind-ai/skills/tunnelmind-ai-agent-preflight.md
- name: cross-lens-verify
  slug: tunnelmind-ai-cross-lens-verify
  url: https://artifacts.apis.io/tunnelmind-ai/skills/tunnelmind-ai-cross-lens-verify.md
- name: tracker-domain-lookup
  slug: tunnelmind-ai-tracker-domain-lookup
  url: https://artifacts.apis.io/tunnelmind-ai/skills/tunnelmind-ai-tracker-domain-lookup.md
slug: tunnelmind-ai
tags:
- Company
- Threat Intelligence
- AdTech
- Privacy
- MCP
- x402
- Agent Trust
- Data API
website: https://tunnelmind.ai/
---
