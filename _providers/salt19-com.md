---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: SALT19 Agentic Access
  operation_count: 28
  slug: salt19-com-agentic-access
  summary_line: 28 operations · 26 acting
api_count: 1
apis:
- baseURL: https://api.salt19.com
  baseurl_source: declared
  description: The agent API from SALT19 — 1 operation(s) for agent.
  name: SALT19 Agent API
  slug: salt19-com-agent-api
- baseURL: https://api.salt19.com
  baseurl_source: declared
  description: The ai API from SALT19 — 1 operation(s) for ai.
  name: SALT19 AI API
  slug: salt19-com-ai-api
- baseURL: https://api.salt19.com
  baseurl_source: declared
  description: The developer-tools API from SALT19 — 3 operation(s) for developer-tools.
  name: SALT19 Developer Tools API
  slug: salt19-com-developer-tools-api
- baseURL: https://api.salt19.com
  baseurl_source: declared
  description: The discovery API from SALT19 — 2 operation(s) for discovery.
  name: SALT19 Discovery API
  slug: salt19-com-discovery-api
- baseURL: https://api.salt19.com
  baseurl_source: declared
  description: The fresh-state API from SALT19 — 12 operation(s) for fresh-state.
  name: SALT19 Fresh State API
  slug: salt19-com-fresh-state-api
- baseURL: https://api.salt19.com
  baseurl_source: declared
  description: The github API from SALT19 — 2 operation(s) for github.
  name: SALT19 GitHub API
  slug: salt19-com-github-api
- baseURL: https://api.salt19.com
  baseurl_source: declared
  description: The http API from SALT19 — 1 operation(s) for http.
  name: SALT19 HTTP API
  slug: salt19-com-http-api
- baseURL: https://api.salt19.com
  baseurl_source: declared
  description: The npm API from SALT19 — 3 operation(s) for npm.
  name: SALT19 Npm API
  slug: salt19-com-npm-api
- baseURL: https://api.salt19.com
  baseurl_source: declared
  description: The proof402 API from SALT19 — 3 operation(s) for proof402.
  name: SALT19 Proof402 API
  slug: salt19-com-proof402-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/salt19-com/capabilities/salt19-com-capability-edges.yml
  title: SALT19 Business Capability Map
  type: CapabilityMap
  url: capabilities/salt19-com-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/GabrielAllit1/salt19/security/policy
- group: agent
  href: https://artifacts.apis.io/salt19-com/agentic-access/salt19-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salt19-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/salt19-com/rules/salt19-com-rules.yml
  title: ''
  type: Spectral
  url: rules/salt19-com-rules.yml
- group: design
  href: https://artifacts.apis.io/salt19-com/vocabulary/salt19-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salt19-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/salt19-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/salt19-com/conventions/salt19-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/salt19-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/salt19-com/conventions/salt19-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salt19-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/salt19-com/errors/salt19-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salt19-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salt19-com/conformance/salt19-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salt19-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/salt19-com/llms/salt19-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salt19-com-llms.txt
- group: other
  href: https://artifacts.apis.io/salt19-com/a2a/salt19-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/salt19-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/salt19-com/mcp/salt19-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/salt19-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/salt19-com/well-known/salt19-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/salt19-com-security.txt
- group: agent
  href: https://artifacts.apis.io/salt19-com/well-known/salt19-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salt19-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/salt19-com/hosts/salt19-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salt19-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/salt19-com/vendors/salt19-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/salt19-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salt19.com/aeroclear/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://salt19.com/aeroclear/legal/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salt19.com/aeroclear/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://salt19.com/aeroclear/legal/plans
- group: auth
  href: https://artifacts.apis.io/salt19-com/security/salt19-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/salt19-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/salt19-com/security/salt19-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/salt19-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/salt19-com/security/salt19-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salt19-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salt19.com/
created: '2026-11-23'
description: SALT19 is an independent applied AI systems lab focused on governed, verifiable execution for autonomous systems, UAS, and geospatial cognition. It builds the EvoMind cognitive architecture, Agent Utility Grid for machine-native agents, AeroClear products, and the ARCS research community, emphasizing local‑first design, human‑gated control, and evidence‑bearing AI actions.
image: https://salt19.com/aeroclear/assets/aeroclear-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.salt19.com.
  name: SALT19 MCP Server
  slug: salt19-com-mcp-yml
modified: '2026-11-23'
name: SALT19
nav: Providers
network: true
overview: 'SALT19 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent API, AI API, Developer Tools API, and 6 more. Tagged areas include Artificial Intelligence, Autonomous Systems, Governance, Verification, and Research.


  The SALT19 catalog on APIs.io includes 1 Spectral governance ruleset.


  SALT19''s developer surface includes support, pricing, and 23 more developer resources.'
plans:
- name: SALT19 Plans Pricing
  plan_count: 0
  slug: salt19-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: SALT19 API Rules
  rule_count: 49
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 7
  slug: salt19-com-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.86
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 55.4
    developer_ergonomics: 6.4
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SALT19 Domain Security
  slug: salt19-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SALT19 Vulnerability Disclosure
  slug: salt19-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SALT19 Trust Center
  slug: salt19-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: salt19-com-discover-tool-pricing
  slug: salt19-com-discover-tool-pricing
  url: https://artifacts.apis.io/salt19-com/skills/salt19-com-discover-tool-pricing.md
slug: salt19-com
tags:
- Artificial Intelligence
- Autonomous Systems
- Governance
- Verification
- Research
website: https://salt19.com/
---
