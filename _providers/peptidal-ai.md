---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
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
- acting_count: 1
  human_in_the_loop: 0
  name: Peptidal Agentic Access
  operation_count: 3
  slug: peptidal-ai-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: A2A 0.3 JSON-RPC endpoint (message/send, tasks/get) described by a signed Agent Card; a DataPart naming a skill runs the gate chain then the corresponding tool.
  name: Peptidal A2A Agent
  slug: peptidal-a2a-agent
- baseURL: https://mcp.peptidal.ai
  baseurl_source: declared
  description: The Health.json API from Peptidal, for health.json.
  name: Peptidal Health.json API
  slug: peptidal-ai-health-json-api
- baseURL: https://mcp.peptidal.ai
  baseurl_source: declared
  description: The Mcp API from Peptidal, for mcp.
  name: Peptidal MCP API
  slug: peptidal-ai-mcp-api
- baseURL: https://mcp.peptidal.ai
  baseurl_source: declared
  description: The .well Known API from Peptidal, for .well known.
  name: Peptidal .well Known API
  slug: peptidal-ai-well-known-api
artifact_total: 13
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.peptidal.ai/mcp
- group: agent
  href: https://artifacts.apis.io/peptidal-ai/agentic-access/peptidal-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peptidal-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/peptidal-ai/rules/peptidal-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/peptidal-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/peptidal-ai/conventions/peptidal-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peptidal-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/peptidal-ai/authentication/peptidal-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peptidal-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peptidal-ai/scopes/peptidal-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/peptidal-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/peptidal-ai/lifecycle/peptidal-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/peptidal-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/peptidal-ai/errors/peptidal-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/peptidal-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/peptidal-ai/conformance/peptidal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peptidal-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peptidal-ai/llms/peptidal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peptidal-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/peptidal-ai/a2a/peptidal-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/peptidal-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/peptidal-ai/mcp/peptidal-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/peptidal-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/peptidal-ai/well-known/peptidal-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/peptidal-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/peptidal-ai/well-known/peptidal-ai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/peptidal-ai-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/peptidal-ai/well-known/peptidal-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peptidal-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/peptidal-ai/hosts/peptidal-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peptidal-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/peptidal-ai/vendors/peptidal-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peptidal-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://peptidal.ai/security
- group: auth
  href: https://artifacts.apis.io/peptidal-ai/security/peptidal-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peptidal-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peptidal-ai/security/peptidal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peptidal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peptidal.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://peptidal.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://peptidal.ai/setup
- group: operate
  title: ''
  type: Support
  url: https://peptidal.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peptidal.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peptidal.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://peptidal.ai/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dosidal
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Dosidal/A2A-Peptides
- group: auth
  title: ''
  type: Authentication
  url: https://peptidal.ai/auth.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://peptidal.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://peptidal.ai/privacy
created: '2026-12-24'
description: 'Peptidal (also published as A2A Peptides, operated by Peptidal AI Corp. of Richmond, BC, Canada) runs an agentic commerce hub for the licensed peptide trade: a remote Model Context Protocol server and an A2A agent that let authorized trading partners'' agents check whether a peptide medicine, cosmetic or supplement is cleared in a jurisdiction, resolve the actor and gate the transaction against regulator rule sets, find licensed suppliers, read price, availability and lot certificates, and create order intents that settle over x402 on Base.'
image: https://peptidal.ai/icon-512.png
layout: provider
mcp_servers:
- description: ''
  name: Peptidal MCP Server
  slug: mcp
modified: '2026-12-24'
name: Peptidal
nav: Providers
network: true
overview: 'Peptidal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health.json API, MCP API, .well Known API, and 1 more. Tagged areas include Company, Peptides, Pharmaceuticals, Regulatory Compliance, and MCP.


  The Peptidal catalog on APIs.io includes 1 Spectral governance ruleset.


  Peptidal''s developer surface includes authentication, documentation, getting-started guide, support, and 28 more developer resources.'
plans:
- name: Peptidal Plans Pricing
  plan_count: 0
  slug: peptidal-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Peptidal Rate Limits
  slug: peptidal-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Peptidal API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: peptidal-ai-rules
scopes:
- name: Peptidal Scopes
  scope_count: 2
  slug: peptidal-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.71
      facet: regulatory
      mean: 15.1
      score: 46.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.85
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 51.9
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Peptidal Authentication
  slug: peptidal-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Peptidal Domain Security
  slug: peptidal-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC
- kind: vulnerability-disclosure
  name: Peptidal Vulnerability Disclosure
  slug: peptidal-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: peptidal-ai
tags:
- Company
- Peptides
- Pharmaceuticals
- Regulatory Compliance
- MCP
- A2A
- Agentic Commerce
- x402
website: https://peptidal.ai/
---
