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
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: NullClear Agentic Access
  operation_count: 68
  slug: nullclear-dev-agentic-access
  summary_line: 68 operations · 36 acting
api_count: 1
apis:
- baseURL: https://api.nullclear.dev
  baseurl_source: declared
  description: The A2A API from NullClear — 1 operation(s) for a2a.
  name: NullClear A2A API
  slug: nullclear-dev-a2a-api
- baseURL: https://api.nullclear.dev
  baseurl_source: declared
  description: The Bazaar Oracles API from NullClear — 9 operation(s) for bazaar oracles.
  name: NullClear Bazaar Oracles API
  slug: nullclear-dev-bazaar-oracles-api
- baseURL: https://api.nullclear.dev
  baseurl_source: declared
  description: The Escrow Clearinghouse API from NullClear — 1 operation(s) for escrow clearinghouse.
  name: NullClear Escrow Clearinghouse API
  slug: nullclear-dev-escrow-clearinghouse-api
- baseURL: https://api.nullclear.dev
  baseurl_source: declared
  description: The Firewall Pro Suite API from NullClear — 5 operation(s) for firewall pro suite.
  name: NullClear Firewall Pro Suite API
  slug: nullclear-dev-firewall-pro-suite-api
- baseURL: https://api.nullclear.dev
  baseurl_source: declared
  description: The Forensics & Simulation API from NullClear — 1 operation(s) for forensics & simulation.
  name: NullClear Forensics & Simulation API
  slug: nullclear-dev-forensics-simulation-api
- baseURL: https://api.nullclear.dev
  baseurl_source: declared
  description: The Reputation & KYA API from NullClear — 4 operation(s) for reputation & kya.
  name: NullClear Reputation & KYA API
  slug: nullclear-dev-reputation-kya-api
- baseURL: https://api.nullclear.dev
  baseurl_source: declared
  description: The Sandbox API from NullClear — 1 operation(s) for sandbox.
  name: NullClear Sandbox API
  slug: nullclear-dev-sandbox-api
- baseURL: https://api.nullclear.dev
  baseurl_source: declared
  description: The Telemetry API from NullClear — 1 operation(s) for telemetry.
  name: NullClear Telemetry API
  slug: nullclear-dev-telemetry-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/nullclear-dev/capabilities/nullclear-dev-capability-edges.yml
  title: NullClear Business Capability Map
  type: CapabilityMap
  url: capabilities/nullclear-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nullclear-dev/agentic-access/nullclear-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nullclear-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nullclear-dev/rules/nullclear-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/nullclear-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/nullclear-dev/vocabulary/nullclear-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nullclear-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nullclear-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://nullclear.dev/terms
- group: design
  href: https://artifacts.apis.io/nullclear-dev/errors/nullclear-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nullclear-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nullclear-dev/conformance/nullclear-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nullclear-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nullclear-dev/llms/nullclear-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nullclear-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/nullclear-dev/a2a/nullclear-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nullclear-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/nullclear-dev/mcp/nullclear-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nullclear-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nullclear-dev/mcp/nullclear-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nullclear-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nullclear-dev/well-known/nullclear-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nullclear-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/nullclear-dev/well-known/nullclear-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nullclear-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/nullclear-dev/well-known/nullclear-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nullclear-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/nullclear-dev/hosts/nullclear-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nullclear-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/nullclear-dev/vendors/nullclear-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nullclear-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nullclear-dev/authentication/nullclear-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nullclear-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nullclear-dev/security/nullclear-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nullclear-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nullclear-dev/security/nullclear-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nullclear-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nullclear.dev/
created: '2026-11-19'
description: NullClear provides a non-custodial x402 payment clearinghouse, deep invariant and LLM-refusal firewall, and an ERC-8004 Sybil reputation oracle on Base Mainnet. It offers schema‑escrow clearing, automatic refusal verification, and pay‑only‑on‑valid‑data contracts, enabling API providers to protect against hallucinations and crashes. Users can prepend https://api.nullclear.dev/ to any endpoint and leverage free trial credits to enforce numeric bounds, regex patterns, timestamps, and other schema constraints.
layout: provider
mcp_servers:
- description: Remote MCP server at api.nullclear.dev.
  name: NullClear MCP Server
  slug: nullclear-dev-mcp-yml
modified: '2026-11-19'
name: NullClear
nav: Providers
network: true
overview: 'NullClear publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including A2A API, Bazaar Oracles API, Escrow Clearinghouse API, and 5 more. Tagged areas include Company, Payments, Blockchain, Security, and LLM.


  The NullClear catalog on APIs.io includes 1 Spectral governance ruleset.


  NullClear''s developer surface includes authentication and 20 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: NullClear API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: nullclear-dev-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.59
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 52.9
    developer_ergonomics: 13.4
    discoverability: 81.7
    operational_transparency: 4.8
  previous_composite: 26.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NullClear Authentication
  slug: nullclear-dev-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: NullClear Domain Security
  slug: nullclear-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: NullClear Vulnerability Disclosure
  slug: nullclear-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: nullclear-dev-a2a-execute
  slug: nullclear-dev-a2a-execute
  url: https://artifacts.apis.io/nullclear-dev/skills/nullclear-dev-a2a-execute.md
- name: nullclear-dev-clear-escrow
  slug: nullclear-dev-clear-escrow
  url: https://artifacts.apis.io/nullclear-dev/skills/nullclear-dev-clear-escrow.md
- name: nullclear-dev-forensic-guard
  slug: nullclear-dev-forensic-guard
  url: https://artifacts.apis.io/nullclear-dev/skills/nullclear-dev-forensic-guard.md
- name: nullclear-dev-market-oracle-attest
  slug: nullclear-dev-market-oracle-attest
  url: https://artifacts.apis.io/nullclear-dev/skills/nullclear-dev-market-oracle-attest.md
- name: nullclear-dev-reputation-kya-workflow
  slug: nullclear-dev-reputation-kya-workflow
  url: https://artifacts.apis.io/nullclear-dev/skills/nullclear-dev-reputation-kya-workflow.md
slug: nullclear-dev
tags:
- Company
- Payments
- Blockchain
- Security
- LLM
website: https://nullclear.dev/
---
