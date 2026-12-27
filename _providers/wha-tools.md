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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: WhaTools Agentic Access
  operation_count: 14
  slug: wha-tools-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 1
apis:
- baseURL: https://wha.tools
  baseurl_source: declared
  description: Model Context Protocol endpoint (see the MCP Server Card).
  name: WhaTools MCP API
  slug: wha-tools-mcp-api
- baseURL: https://wha.tools
  baseurl_source: declared
  description: CC BY 4.0 datasets (rates, limits, change ledger).
  name: WhaTools Open Data API
  slug: wha-tools-open-data-api
- baseURL: https://wha.tools
  baseurl_source: declared
  description: Liveness and version.
  name: WhaTools Status API
  slug: wha-tools-status-api
- baseURL: https://wha.tools
  baseurl_source: declared
  description: Utility endpoints backing the browser tools.
  name: WhaTools Tools API
  slug: wha-tools-tools-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/wha-tools/capabilities/wha-tools-capability-edges.yml
  title: WhaTools Business Capability Map
  type: CapabilityMap
  url: capabilities/wha-tools-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wha-tools/agentic-access/wha-tools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wha-tools-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wha-tools/rules/wha-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/wha-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/wha-tools/vocabulary/wha-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wha-tools-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wha-tools/errors/wha-tools-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wha-tools-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wha-tools/conformance/wha-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wha-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wha-tools/llms/wha-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wha-tools-llms.txt
- group: agent
  href: https://artifacts.apis.io/wha-tools/mcp/wha-tools-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wha-tools-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wha-tools/well-known/wha-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wha-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/wha-tools/hosts/wha-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wha-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/wha-tools/vendors/wha-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wha-tools-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wha.tools/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://wha.tools/blog
- group: auth
  href: https://artifacts.apis.io/wha-tools/security/wha-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wha-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wha.tools/
created: '2026-11-28'
description: WhaTools provides a free toolkit of WhatsApp utilities and plain-language guides, built by a collective of activists, organizers and developers. The site offers link preview debugging, link generation, QR code generation, share widgets, bulk sender helpers, phone number validation, and an API pricing calculator, all running in the browser without accounts. It also maintains up-to-date tables of WhatsApp limits, pricing history, and link format, plus a dataset of political parties on WhatsApp, all under CC BY 4.0.
image: https://wha.tools/og/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at wha.tools.
  name: WhaTools MCP Server
  slug: wha-tools-mcp-yml
modified: '2026-11-28'
name: WhaTools
nav: Providers
network: true
overview: 'WhaTools publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including MCP API, Open Data API, Status API, and 1 more. Tagged areas include Company, Tools, WhatsApp, Free, and Activism.


  The WhaTools catalog on APIs.io includes 1 Spectral governance ruleset.


  WhaTools'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: WhaTools API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: wha-tools-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 2.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: WhaTools Domain Security
  slug: wha-tools-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: wha-tools
tags:
- Company
- Tools
- WhatsApp
- Free
- Activism
website: https://wha.tools/
---
