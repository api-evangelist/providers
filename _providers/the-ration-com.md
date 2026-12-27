---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Ration Agentic Access
  operation_count: 4
  slug: the-ration-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://the-ration.com/api/v1
  baseurl_source: declared
  description: 'Free JSON for every number published on The Ration: leaderboard, ingredients and regions of the USDA feedstuffs board, with the latest readings, key statistics and full series history. No key; attribu'
  name: The Ration Data API
  slug: the-ration-data-api
- description: Remote MCP server exposing The Ration's public data as read-only tools (search, fetch, latest readings, series, stats) over Streamable HTTP with no key.
  name: The Ration Data MCP Server
  slug: the-ration-mcp
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/the-ration-com/agentic-access/the-ration-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-ration-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/the-ration-com/rate-limits/the-ration-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-ration-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-ration-com/plans/the-ration-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-ration-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/the-ration-com/rules/the-ration-com-rules.yml
  title: ''
  type: Spectral
  url: rules/the-ration-com-rules.yml
- group: design
  href: https://artifacts.apis.io/the-ration-com/conventions/the-ration-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-ration-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-ration-com/errors/the-ration-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-ration-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-ration-com/conformance/the-ration-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-ration-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-ration-com/llms/the-ration-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-ration-com-llms.txt
- group: build
  href: https://artifacts.apis.io/the-ration-com/mcp/the-ration-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/the-ration-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/the-ration-com/mcp/the-ration-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-ration-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/the-ration-com/hosts/the-ration-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the-ration-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-ration-com/vendors/the-ration-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/the-ration-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-ration-com/security/the-ration-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-ration-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://the-ration.com
- group: docs
  title: ''
  type: Documentation
  url: https://the-ration.com/api
- group: operate
  title: ''
  type: Contact
  url: https://the-ration.com/contact
- group: other
  title: ''
  type: Email
  url: mailto:hello@the-ration.com
created: '2026-12-16'
description: 'The Ration (the-ration.com) is the feedstuffs board: USDA feedstuff prices, DDGS to cottonseed meal, ranked by cost per pound of protein and energy against corn and soybean meal. It publishes a free, keyless, CORS-open JSON Data API described by OpenAPI 3.1, an llms.txt index with Markdown twins of every page, and a remote MCP server (Streamable HTTP, no key). It is one of seven sister data sites from the same publisher, each profiled as its own provider.'
image: https://the-ration.com/charts/leaderboard/cheapest-protein/chart.png
layout: provider
mcp_servers:
- description: Remote MCP server at the-ration.com over streamable HTTP; 5 tools listed.
  name: The Ration Data MCP
  slug: the-ration-com
modified: '2026-12-16'
name: The Ration
nav: Providers
network: true
overview: 'The Ration publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Data API, and 1 more. Tagged areas include Agriculture, Animal Feed, Commodity Prices, Open Data, and USDA.


  The The Ration catalog on APIs.io includes 1 Spectral governance ruleset.


  The Ration''s developer surface includes documentation and 16 more developer resources.'
plans:
- name: The Ration Plans Pricing
  plan_count: 1
  slug: the-ration-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: The Ration Rate Limits
  slug: the-ration-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: The Ration API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: the-ration-com-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 13.3
      score: 6.0
      weight: 0.15
    base: 31.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.39
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: The Ration Domain Security
  slug: the-ration-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-ration-com
tags:
- Agriculture
- Animal Feed
- Commodity Prices
- Open Data
- USDA
- MCP
website: https://the-ration.com
---
