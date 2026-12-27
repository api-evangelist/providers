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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Trades With AI Agentic Access
  operation_count: 6
  slug: tradeswithai-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://tradeswithai.com/api/v1
  baseurl_source: declared
  description: The Compare API from Trades With AI — 1 operation(s) for compare.
  name: Trades With AI Compare API
  slug: tradeswithai-com-compare-api
- baseURL: https://tradeswithai.com/api/v1
  baseurl_source: declared
  description: The Price Changes API from Trades With AI — 1 operation(s) for price changes.
  name: Trades With AI Price Changes API
  slug: tradeswithai-com-price-changes-api
- baseURL: https://tradeswithai.com/api/v1
  baseurl_source: declared
  description: The Trade Tools API from Trades With AI — 2 operation(s) for trade tools.
  name: Trades With AI Trade Tools API
  slug: tradeswithai-com-trade-tools-api
- baseURL: https://tradeswithai.com/api/v1
  baseurl_source: declared
  description: The Vendors API from Trades With AI — 2 operation(s) for vendors.
  name: Trades With AI Vendors API
  slug: tradeswithai-com-vendors-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/tradeswithai-com/agentic-access/tradeswithai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradeswithai-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tradeswithai-com/rules/tradeswithai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tradeswithai-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/tradeswithai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tradeswithai-com/errors/tradeswithai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradeswithai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradeswithai-com/conformance/tradeswithai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradeswithai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tradeswithai-com/llms/tradeswithai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradeswithai-com-llms.txt
- group: build
  href: https://artifacts.apis.io/tradeswithai-com/mcp/tradeswithai-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tradeswithai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tradeswithai-com/mcp/tradeswithai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tradeswithai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tradeswithai-com/well-known/tradeswithai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradeswithai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tradeswithai-com/hosts/tradeswithai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradeswithai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradeswithai-com/vendors/tradeswithai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradeswithai-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradeswithai.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://tradeswithai.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://tradeswithai.com/guides/skimmer-pricing/
- group: docs
  title: ''
  type: APIReference
  url: https://tradeswithai.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/tradeswithai-com/security/tradeswithai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradeswithai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradeswithai.com/
created: '2026-11-26'
description: Trades With AI provides a curated marketplace of AI-powered tools for trades businesses such as HVAC, plumbing, roofing, and more. The platform aggregates real pricing and integration details directly from vendor sites, offering transparent source links for each tool. This enables trade professionals to compare options, assess suitability, and make informed purchasing decisions backed by up-to-date data and vendor verification.
image: https://tradeswithai.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at tradeswithai.com.
  name: Trades With AI MCP Server
  slug: tradeswithai-com-mcp-yml
modified: '2026-11-26'
name: Trades With AI
nav: Providers
network: true
overview: 'Trades With AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Compare API, Price Changes API, Trade Tools API, and 1 more. Tagged areas include Company, Artificial Intelligence, Marketplace, Trade, and Tools.


  The Trades With AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Trades With AI''s developer surface includes documentation, getting-started guide, API reference, and 14 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Trades With AI API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: tradeswithai-com-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 32.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.03
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 51.9
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Trades With AI Domain Security
  slug: tradeswithai-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: search-trade-tools
  slug: tradeswithai-com-search-trade-tools
  url: https://artifacts.apis.io/tradeswithai-com/skills/tradeswithai-com-search-trade-tools.md
slug: tradeswithai-com
tags:
- Company
- Artificial Intelligence
- Marketplace
- Trade
- Tools
website: https://tradeswithai.com/
---
