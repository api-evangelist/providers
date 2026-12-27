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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CA Justice Watch Agentic Access
  operation_count: 15
  slug: cajusticewatch-com-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://cajusticewatch.com
  baseurl_source: declared
  conformant_ops: 0
  description: California Justice Watch — public-data tools for AI agents researching California criminal-justice accountability.
  name: CA Justice Watch Cajusticewatch API
  slug: cajusticewatch-com-cajusticewatch-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/cajusticewatch-com/capabilities/cajusticewatch-com-capability-edges.yml
  title: CA Justice Watch Business Capability Map
  type: CapabilityMap
  url: capabilities/cajusticewatch-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cajusticewatch-com/agentic-access/cajusticewatch-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cajusticewatch-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cajusticewatch-com/rules/cajusticewatch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cajusticewatch-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cajusticewatch-com/vocabulary/cajusticewatch-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cajusticewatch-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cajusticewatch-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cajusticewatch-com/errors/cajusticewatch-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cajusticewatch-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cajusticewatch-com/conformance/cajusticewatch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cajusticewatch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cajusticewatch-com/llms/cajusticewatch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cajusticewatch-com-llms.txt
- group: build
  href: https://artifacts.apis.io/cajusticewatch-com/mcp/cajusticewatch-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cajusticewatch-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cajusticewatch-com/mcp/cajusticewatch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cajusticewatch-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cajusticewatch-com/well-known/cajusticewatch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cajusticewatch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cajusticewatch-com/hosts/cajusticewatch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cajusticewatch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cajusticewatch-com/vendors/cajusticewatch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cajusticewatch-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cajusticewatch
- group: auth
  href: https://artifacts.apis.io/cajusticewatch-com/security/cajusticewatch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cajusticewatch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cajusticewatch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cajusticewatch.com/about.html
- group: docs
  title: ''
  type: APIReference
  url: https://cajusticewatch.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://cajusticewatch.com/top100.html
created: '2026-11-03'
description: CA Justice Watch is a nonpartisan project that tracks prosecutorial injustice across all 58 California counties. It aggregates public‑record data on wrongful convictions, police misconduct, DA overcharging, and other systemic abuses, providing searchable databases and visualizations to promote accountability and reform.
image: https://cajusticewatch.com/owl-mascot.svg
layout: provider
mcp_servers:
- description: Remote MCP server at cajusticewatch.com.
  name: CA Justice Watch MCP Server
  slug: cajusticewatch-com-mcp-yml
modified: '2026-11-03'
name: CA Justice Watch
nav: Providers
network: true
overview: 'CA Justice Watch publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Cajusticewatch API. Tagged areas include Justice, Transparency, Data, California, and Public Records.


  The CA Justice Watch catalog on APIs.io includes 1 Spectral governance ruleset.


  CA Justice Watch''s developer surface includes documentation, API reference, getting-started guide, and 16 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: CA Justice Watch API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: cajusticewatch-com-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 30.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.7
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cajusticewatch-com/cajusticewatch-com-2026-12-08T195149.png
security:
- kind: domain-security
  name: CA Justice Watch Domain Security
  slug: cajusticewatch-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cajusticewatch-com
tags:
- Justice
- Transparency
- Data
- California
- Public Records
website: https://cajusticewatch.com/
---
