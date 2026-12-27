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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: US Codex Agentic Access
  operation_count: 11
  slug: uscodex-org-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://uscodex.org
  baseurl_source: declared
  description: The Llms.txt API from US Codex — 1 operation(s) for llms.txt.
  name: US Codex Llms.txt API
  slug: uscodex-org-llms-txt-api
- baseURL: https://uscodex.org
  baseurl_source: declared
  description: The Mcp API from US Codex — 3 operation(s) for mcp.
  name: US Codex MCP API
  slug: uscodex-org-mcp-api
- baseURL: https://uscodex.org
  baseurl_source: declared
  description: The Search API from US Codex — 1 operation(s) for search.
  name: US Codex Search API
  slug: uscodex-org-search-api
- baseURL: https://uscodex.org
  baseurl_source: declared
  description: The Up API from US Codex — 1 operation(s) for up.
  name: US Codex Up API
  slug: uscodex-org-up-api
- baseURL: https://uscodex.org
  baseurl_source: declared
  description: The Usc API from US Codex — 3 operation(s) for usc.
  name: US Codex Usc API
  slug: uscodex-org-usc-api
- baseURL: https://uscodex.org
  baseurl_source: declared
  description: The .well Known API from US Codex — 1 operation(s) for .well known.
  name: US Codex .well Known API
  slug: uscodex-org-well-known-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/uscodex-org/capabilities/uscodex-org-capability-edges.yml
  title: US Codex Business Capability Map
  type: CapabilityMap
  url: capabilities/uscodex-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uscodex-org/agentic-access/uscodex-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uscodex-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/uscodex-org/rules/uscodex-org-rules.yml
  title: ''
  type: Spectral
  url: rules/uscodex-org-rules.yml
- group: design
  href: https://artifacts.apis.io/uscodex-org/errors/uscodex-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uscodex-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uscodex-org/conformance/uscodex-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uscodex-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uscodex-org/llms/uscodex-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uscodex-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/uscodex-org/mcp/uscodex-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uscodex-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uscodex-org/well-known/uscodex-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uscodex-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/uscodex-org/hosts/uscodex-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uscodex-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/uscodex-org/vendors/uscodex-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uscodex-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uscodex-org/security/uscodex-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uscodex-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uscodex.org/
- group: docs
  title: ''
  type: APIReference
  url: https://uscodex.org/openapi.json
created: '2026-11-27'
description: US Codex provides free public access to United States federal legal materials, including the United States Code, Code of Federal Regulations, public laws, congressional bills, and executive orders. The platform aggregates official government data, offering searchable, structured content for developers, researchers, and the public to integrate legal references into applications and analysis.
layout: provider
mcp_servers:
- description: Remote MCP server at uscodex.org.
  name: US Codex MCP Server
  slug: uscodex-org-mcp-yml
modified: '2026-11-27'
name: US Codex
nav: Providers
network: true
overview: 'US Codex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Llms.txt API, MCP API, Search API, and 3 more. Tagged areas include Legal, Data, Government, and Open Data.


  The US Codex catalog on APIs.io includes 1 Spectral governance ruleset.


  US Codex''s developer surface includes API reference and 12 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: US Codex API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: uscodex-org-rules
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.5
  coverage:
    artifact_dirs: 16
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 49.0
    developer_ergonomics: 7.0
    discoverability: 73.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: US Codex Domain Security
  slug: uscodex-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uscodex-org
tags:
- Legal
- Data
- Government
- Open Data
website: https://uscodex.org/
---
