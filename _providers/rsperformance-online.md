---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RS Performance Agentic Access
  operation_count: 3
  slug: rsperformance-online-agentic-access
  summary_line: 3 operations
api_count: 2
apis:
- description: Public A2A agent for automotive intents — OBD DTC lookup, vehicle diagnostics, repair services, EV/hybrid and climate/HVAC knowledge, a 19-service catalog, ten Gdańsk district routes, booking and gate
  name: RS Performance A2A Agent
  slug: rs-performance-a2a-agent
- description: Remote Model Context Protocol server (FastMCP, protocol 2025-06-18, Streamable HTTP with a session header, legacy SSE at /mcp) at https://mcp.rs3d.pl/ — a host the provider's own /.well-known/mcp.json
  name: Diagnosta RS MCP Server
  slug: diagnosta-rs-mcp-server
- baseURL: https://ai.rsperformance.online
  baseurl_source: declared
  description: The Search API from RS Performance — 1 operation(s) for search.
  name: RS Performance Search API
  slug: rsperformance-online-search-api
- baseURL: https://ai.rsperformance.online
  baseurl_source: declared
  description: The .well Known API from RS Performance — 2 operation(s) for .well known.
  name: RS Performance .well Known API
  slug: rsperformance-online-well-known-api
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/rsperformance-online/security/rsperformance-online-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rsperformance-online-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rsperformance-online/security/rsperformance-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rsperformance-online-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rsperformance-online/agentic-access/rsperformance-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rsperformance-online-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://rsperformance.online/
- group: docs
  title: ''
  type: Documentation
  url: https://rsperformance.online/llms-full.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://ai.rsperformance.online/for-agents
- group: docs
  title: ''
  type: APIReference
  url: https://ai.rsperformance.online/.well-known/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://rsperformance.online/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://rsperformance.online/feed.xml
- group: operate
  title: ''
  type: Support
  url: https://rsperformance.online/#kontakt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rsperformance.online/polityka-prywatnosci
- group: company
  title: ''
  type: About
  url: https://rsperformance.online/o-nas
- group: operate
  title: ''
  type: FAQ
  url: https://rsperformance.online/faq
- group: other
  title: ''
  type: Sitemap
  url: https://rsperformance.online/sitemap.xml
- group: agent
  href: https://artifacts.apis.io/rsperformance-online/llms/rsperformance-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rsperformance-online-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://rsperformance.online/llms.txt
- group: other
  href: https://artifacts.apis.io/rsperformance-online/a2a/rsperformance-online-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rsperformance-online-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rsperformance-online/mcp/rsperformance-online-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rsperformance-online-mcp.yml
- group: build
  href: https://artifacts.apis.io/rsperformance-online/mcp/rsperformance-online-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rsperformance-online-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rsperformance-online/well-known/rsperformance-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rsperformance-online-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rsperformance-online/well-known/rsperformance-online-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rsperformance-online-security.txt
- group: auth
  title: ''
  type: Security
  url: https://rsperformance.online/.well-known/security.txt
- group: build
  href: https://artifacts.apis.io/rsperformance-online/well-known/rsperformance-online-ai-plugin.json
  title: ''
  type: AIPlugin
  url: well-known/rsperformance-online-ai-plugin.json
- group: design
  href: https://artifacts.apis.io/rsperformance-online/conformance/rsperformance-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rsperformance-online-conformance.yml
- group: design
  href: https://artifacts.apis.io/rsperformance-online/errors/rsperformance-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rsperformance-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rsperformance-online/lifecycle/rsperformance-online-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rsperformance-online-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/rsperformance-online/authentication/rsperformance-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rsperformance-online-authentication.yml
- group: design
  href: https://artifacts.apis.io/rsperformance-online/conventions/rsperformance-online-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rsperformance-online-conventions.yml
- group: other
  href: https://artifacts.apis.io/rsperformance-online/overlays/rsperformance-online-ai-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rsperformance-online-ai-gateway-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rsperformance-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/rsperformance-online/plans/rsperformance-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rsperformance-online-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rsperformance-online/rate-limits/rsperformance-online-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rsperformance-online-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/rsperformance-online/changelog/rsperformance-online-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rsperformance-online-changelog.yml
- group: operate
  title: Changes feed (JSON Feed 1.1, provider-hosted)
  type: ChangeLog
  url: https://rsperformance.online/feeds/changes.json
- group: build
  href: https://artifacts.apis.io/rsperformance-online/packages/rsperformance-online-packages.yml
  title: ''
  type: Packages
  url: packages/rsperformance-online-packages.yml
- group: other
  href: https://artifacts.apis.io/rsperformance-online/regulatory/rsperformance-online-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/rsperformance-online-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rsperformance.online/polityka-prywatnosci
- group: other
  title: ''
  type: Subprocessors
  url: https://rsperformance.online/polityka-prywatnosci
- group: other
  title: ''
  type: DataResidency
  url: https://rsperformance.online/polityka-prywatnosci
- group: other
  title: ''
  type: AITransparency
  url: https://rsperformance.online/
created: '2026-09-19'
description: 'RS Performance Sp. z o.o. is a single-location automotive diagnostics and repair workshop at Al. Grunwaldzka 303B in Gdańsk, Poland (the Premio Ring site, rebranded 2021-09-14), serving Gdańsk, Sopot, Gdynia and the Tricity with 19 workshop services from computer diagnostics, DPF/AdBlue, turbo and gearbox work to tyre storage and B2B fleet service. What makes it an API provider is the machine-readable layer it has built over its knowledge base: an anonymous A2A agent (nine skills, JSON-RPC 2.0 and HTTP+JSON on rsperformance.online, agent card at the canonical well-known path), a remote FastMCP server "Diagnosta RS" with 14 tools over a Qdrant vector store of services, FAQ, repair reports and 12,000+ OBD-II fault codes, and a three-operation OpenAPI 3.1 "AI Gateway" on ai.rsperformance.online for answer-first semantic search, freshness and answer routing — plus llms.txt, security.txt, an ai-plugin manifest, JSON/Atom change feeds and a DTC JSON feed. Every surface is free and
  unauthenticated under a fair-use, attribution-required policy.'
finops:
- has_sources: true
  method: derived
  name: RS Performance Finops
  primary_unit: ''
  service_category: ''
  slug: rsperformance-online-finops
  template: true
image: https://rsperformance.online/images/rs_logo_new.png
layout: provider
mcp_servers:
- description: RS Performance advertises two remote MCP servers on the host mcp.rs3d.pl through its own /.well-known/mcp.json. The first, "Diagnosta RS" at https://mcp.rs3d.pl/, is a live FastMCP Streamable HTTP ser
  name: RS Performance MCP Server
  slug: rsperformance-online-mcp-yml
modified: '2026-09-19'
name: RS Performance
nav: Providers
network: true
overview: 'RS Performance publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Search API, .well Known API, and 2 more. Tagged areas include Automotive, Auto Repair, Vehicle Diagnostics, OBD-II, and Fault Codes.


  The RS Performance catalog on APIs.io includes 1 Spectral governance ruleset.


  RS Performance''s developer surface includes documentation, getting-started guide, API reference, engineering blog, support, FAQ, authentication, and 33 more developer resources.'
plans:
- name: RS Performance Plans Pricing
  plan_count: 0
  slug: rsperformance-online-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: RS Performance Rate Limits
  slug: rsperformance-online-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: RS Performance API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: rsperformance-online-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 35.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.43
  coverage:
    artifact_dirs: 28
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 56.3
    developer_ergonomics: 29.7
    discoverability: 76.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 38.4
  provenance:
    agentic_access: first-party
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rsperformance-online/rsperformance-online-2026-10-11T125440.png
security:
- kind: authentication
  name: RS Performance Authentication
  slug: rsperformance-online-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: RS Performance Domain Security
  slug: rsperformance-online-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: RS Performance Vulnerability Disclosure
  slug: rsperformance-online-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Answer a vehicle fault-code question from RS Performance knowledge
  slug: rsperformance-online-answer-a-fault-code-question
  url: https://artifacts.apis.io/rsperformance-online/skills/rsperformance-online-answer-a-fault-code-question.md
- name: Route a driver's intent to the right RS Performance page
  slug: rsperformance-online-route-an-intent-to-a-canonical-page
  url: https://artifacts.apis.io/rsperformance-online/skills/rsperformance-online-route-an-intent-to-a-canonical-page.md
slug: rsperformance-online
tags:
- Automotive
- Auto Repair
- Vehicle Diagnostics
- OBD-II
- Fault Codes
- Knowledge Base
- Semantic Search
- A2A
- MCP
- Agent-Native
- Local Business
- Poland
website: https://rsperformance.online/
---
