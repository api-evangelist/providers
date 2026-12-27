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
    error_semantics: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PropScorer provides a developer portal at https://www.propscorer.com/ with documentation of its API endpoints for accessing firm rankings, payout data, and tools. No public OpenAPI spec was found, and
  name: PropScorer API
  slug: propscorer-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/propscorer-com/llms/propscorer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propscorer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/propscorer-com/mcp/propscorer-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/propscorer-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/propscorer-com/well-known/propscorer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propscorer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/propscorer-com/hosts/propscorer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propscorer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/propscorer-com/vendors/propscorer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/propscorer-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.propscorer.com/tools/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.propscorer.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.propscorer.com/ai-agents
- group: auth
  href: https://artifacts.apis.io/propscorer-com/security/propscorer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propscorer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propscorer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.propscorer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.propscorer.com/
- group: company
  title: ''
  type: Blog
  url: https://www.propscorer.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.propscorer.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.propscorer.com/terms
- group: agent
  title: ''
  type: MCP
  url: https://mcp.propscorer.com
coverage:
  checked: '2026-11-22'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://www.propscorer.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: PropScorer is an independent comparison platform that aggregates and scores futures prop trading firms. It provides daily rankings, detailed firm profiles, payout data, rule analysis, and tools for traders to evaluate and compare prop firms. The site offers educational resources, AI‑driven Q&A, and transparent methodology, aiming to bring clarity to the futures prop industry for traders worldwide.
image: https://www.propscorer.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.propscorer.com.
  name: PropScorer MCP Server
  slug: propscorer-com-mcp-yml
modified: '2026-11-22'
name: PropScorer
nav: Providers
network: true
overview: 'PropScorer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Trading, Futures, and Prop Trading.


  PropScorer''s developer surface includes pricing, getting-started guide, documentation, engineering blog, and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 18.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PropScorer Domain Security
  slug: propscorer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: propscorer-com
tags:
- Company
- Fintech
- Trading
- Futures
- Prop Trading
- Rankings
website: https://propscorer.com/
---
