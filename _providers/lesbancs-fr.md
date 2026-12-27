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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: lesbancs-fr Agentic Access
  operation_count: 1
  slug: lesbancs-fr-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: API providing French school sector data by address and school identifiers.
  name: Les Bancs API
  slug: les-bancs-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/lesbancs-fr/agentic-access/lesbancs-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lesbancs-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lesbancs-fr/rules/lesbancs-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/lesbancs-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/lesbancs-fr/conformance/lesbancs-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lesbancs-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lesbancs-fr/llms/lesbancs-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lesbancs-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/lesbancs-fr/mcp/lesbancs-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lesbancs-fr-mcp.yml
- group: other
  href: https://artifacts.apis.io/lesbancs-fr/hosts/lesbancs-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lesbancs-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/lesbancs-fr/vendors/lesbancs-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lesbancs-fr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lesbancs.fr/mentions-legales
- group: auth
  href: https://artifacts.apis.io/lesbancs-fr/security/lesbancs-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lesbancs-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lesbancs.fr/
created: '2026-11-15'
description: 'lesbancs-fr is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://lesbancs.fr/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at lesbancs.fr.
  name: lesbancs-fr MCP Server
  slug: lesbancs-fr-mcp-yml
modified: '2026-11-15'
name: lesbancs-fr
nav: Providers
network: true
overview: 'lesbancs-fr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The lesbancs-fr catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: lesbancs-fr API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: lesbancs-fr-rules
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 9.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 14
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lesbancs-fr/lesbancs-fr-2026-12-08T224428.png
security:
- kind: domain-security
  name: lesbancs-fr Domain Security
  slug: lesbancs-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lesbancs-fr
tags:
- Company
website: https://lesbancs.fr/
---
