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
    agentic_access: false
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
    mcp_registry_listing: na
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pay-per-call data & utility API for AI agents.
  name: WebberSites x402 Data API
  slug: webbersites-x402-data-api
- baseURL: https://api.webbersites.com
  baseurl_source: declared
  description: 'Pay-per-call data & utility API for AI agents. No API keys or accounts: every request is paid on the spot in USDC on Base via the x402 protocol. Call any endpoint normally; a 402 response returns mach'
  name: WebberSites x402 Data API API
  slug: webbersites-x402-data-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/webbersites-com/rules/webbersites-com-rules.yml
  title: ''
  type: Spectral
  url: rules/webbersites-com-rules.yml
- group: design
  href: https://artifacts.apis.io/webbersites-com/vocabulary/webbersites-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webbersites-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/webbersites-com/errors/webbersites-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webbersites-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webbersites-com/conformance/webbersites-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webbersites-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webbersites-com/llms/webbersites-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webbersites-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/webbersites-com/mcp/webbersites-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/webbersites-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/webbersites-com/hosts/webbersites-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webbersites-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/webbersites-com/vendors/webbersites-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webbersites-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://webbersites.com/blog/
- group: auth
  href: https://artifacts.apis.io/webbersites-com/security/webbersites-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webbersites-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webbersites.com/
created: '2026-11-28'
description: 'webbersites-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at api.webbersites.com.
  name: webbersites-com MCP Server
  slug: webbersites-com-mcp-yml
modified: '2026-11-28'
name: webbersites-com
nav: Providers
network: true
overview: 'webbersites-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including WebberSites x402 Data API API, and 1 more. Tagged areas include Company.


  The webbersites-com catalog on APIs.io includes 1 Spectral governance ruleset.


  webbersites-com''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: webbersites-com API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: webbersites-com-rules
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 15.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.25
  coverage:
    artifact_dirs: 14
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 1.2
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: webbersites-com Domain Security
  slug: webbersites-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: webbersites-com
tags:
- Company
website: https://webbersites.com/
---
