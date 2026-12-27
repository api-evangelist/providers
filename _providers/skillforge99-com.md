---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Renders a screenshot or PDF of a URL or raw HTML, generates Open Graph images from supplied HTML, and extracts a URL into markdown or schema-structured JSON. Authenticated with a bearer API key drawin
  name: Skillforge Render API
  slug: skillforge-render-api
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/skillforge99-com/integrations/skillforge99-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skillforge99-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/skillforge99-com/rate-limits/skillforge99-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skillforge99-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skillforge99-com/plans/skillforge99-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skillforge99-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skillforge99-com/conventions/skillforge99-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skillforge99-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skillforge99-com/authentication/skillforge99-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillforge99-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/skillforge99-com/lifecycle/skillforge99-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skillforge99-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillforge99-com/errors/skillforge99-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/skillforge99-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/skillforge99-com/conformance/skillforge99-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillforge99-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skillforge99-com/mcp/skillforge99-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skillforge99-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/skillforge99-com/hosts/skillforge99-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillforge99-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skillforge99-com/vendors/skillforge99-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skillforge99-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skillforge99-com/security/skillforge99-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillforge99-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillforge99.com/
- group: company
  title: ''
  type: Blog
  url: https://skillforge99.com/
- group: other
  title: ''
  type: RSSFeed
  url: https://skillforge99.com/feed.xml
- group: docs
  title: ''
  type: Documentation
  url: https://skillforge99.com/render/
- group: commercial
  title: ''
  type: Pricing
  url: https://skillforge99.com/render/
created: '2026-11-30'
description: Skillforge (skillforge99.com) publishes practical field notes on shipping software and running a business with AI tools, covering Claude Code skills, CLAUDE.md, hooks, subagents, MCP and AI-assisted client workflows, and builds and sells the tools it writes about. Its product is the Skillforge Render API, which renders screenshots, PDFs and Open Graph images and extracts web pages into markdown or schema-structured JSON, over HTTP or as a remote MCP server, paid with prepaid credits via bearer API key or per call with x402 USDC.
examples:
- key_count: 3
  name: Skillforge Mcp Initialize
  slug: skillforge99-com-mcp-initialize
- key_count: 3
  name: Skillforge Mcp Tools List
  slug: skillforge99-com-mcp-tools-list
layout: provider
mcp_servers:
- description: Remote MCP server at render.skillforge99.com requiring an API key; 4 tools listed.
  name: Skillforge Render MCP Server
  slug: skillforge-render-mcp-server
modified: '2026-11-30'
name: Skillforge
nav: Providers
network: true
overview: 'Skillforge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Tools, Claude Code, MCP, and Screenshots.


  Skillforge''s developer surface includes authentication, engineering blog, documentation, pricing, and 13 more developer resources.'
plans:
- name: Skillforge Plans Pricing
  plan_count: 5
  slug: skillforge99-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Skillforge Rate Limits
  slug: skillforge99-com-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 20.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.86
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.0
    catalog_earned_first_party: 20.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 65.0
    operational_transparency: 19.0
  previous_composite: 19.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skillforge Authentication
  slug: skillforge99-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Skillforge Domain Security
  slug: skillforge99-com-domain-security
  summary_line: TLSv1.3
slug: skillforge99-com
tags:
- Company
- AI Tools
- Claude Code
- MCP
- Screenshots
- PDF Generation
- Open Graph Images
- Web Extraction
- x402
website: https://skillforge99.com/
---
