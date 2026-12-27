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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: pagewire-dev Agentic Access
  operation_count: 4
  slug: pagewire-dev-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://pagewire.dev
  baseurl_source: declared
  description: The X402 API from pagewire-dev — 4 operation(s) for x402.
  name: pagewire-dev X402 API
  slug: pagewire-dev-x402-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/pagewire-dev/capabilities/pagewire-dev-capability-edges.yml
  title: pagewire-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/pagewire-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pagewire-dev/agentic-access/pagewire-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pagewire-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pagewire-dev/rules/pagewire-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pagewire-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pagewire-dev/errors/pagewire-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pagewire-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pagewire-dev/conformance/pagewire-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagewire-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagewire-dev/llms/pagewire-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagewire-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/pagewire-dev/mcp/pagewire-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pagewire-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/pagewire-dev/hosts/pagewire-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagewire-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagewire-dev/vendors/pagewire-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagewire-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pagewire-dev/security/pagewire-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagewire-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagewire.dev/
created: '2026-11-20'
description: 'pagewire-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at pagewire.dev.
  name: pagewire-dev MCP Server
  slug: pagewire-dev-mcp-yml
modified: '2026-11-20'
name: pagewire-dev
nav: Providers
network: true
overview: 'pagewire-dev publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: X402 API. Tagged areas include Pay-per-call and AI Agents.


  The pagewire-dev catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: pagewire-dev API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: pagewire-dev-rules
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 21.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 29.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: pagewire-dev Domain Security
  slug: pagewire-dev-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: web-page-reader
  slug: pagewire-dev-web-page-reader
  url: https://artifacts.apis.io/pagewire-dev/skills/pagewire-dev-web-page-reader.md
slug: pagewire-dev
tags:
- Pay-per-call
- AI Agents
website: https://pagewire.dev/
---
