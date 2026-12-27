---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, anonymous, read-only Model Context Protocol server over Streamable HTTP. Its tools read Bizdevo product facts, public capabilities and named public documents, plan a cold email test sample siz
  name: Bizdevo Public Information MCP Server
  slug: bizdevo-public-information-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/bizdevo-io/llms/bizdevo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bizdevo-io-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bizdevo-io/plans/bizdevo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bizdevo-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bizdevo-io/mcp/bizdevo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bizdevo-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/bizdevo-io/hosts/bizdevo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bizdevo-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/bizdevo-io/vendors/bizdevo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bizdevo-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bizdevo-io/security/bizdevo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bizdevo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bizdevo.io/
- group: company
  title: ''
  type: Blog
  url: https://bizdevo.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://bizdevo.io/blog/rss.xml
- group: start
  title: ''
  type: Login
  url: https://app.bizdevo.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://bizdevo.io/buyer-test/
- group: docs
  title: ''
  type: Documentation
  url: https://bizdevo.io/agents/
- group: operate
  title: ''
  type: Support
  url: https://bizdevo.io/contact/
- group: start
  title: ''
  type: GettingStarted
  url: https://bizdevo.io/free-trial/
created: '2026-12-24'
description: 'Bizdevo builds AI agents that help founders, owners, marketers and sales teams find customers for a B2B product: who to sell to, where to reach them and what to say first. It offers a free AI sales review of a company website and a paid 14-day buyer test, with early access to agents that review sales channels daily under owner-set spending limits and approvals. Bizdevo publishes an llms.txt, a machine-readable capabilities JSON and a public, anonymous, read-only remote MCP server for agents.'
image: https://bizdevo.io/blog/share.png
layout: provider
mcp_servers:
- description: Remote MCP server at bizdevo.io over streamable HTTP; 5 tools listed.
  name: Bizdevo MCP Server
  slug: bizdevo-public-information
modified: '2026-12-24'
name: Bizdevo
nav: Providers
network: true
overview: 'Bizdevo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Lead Generation, B2B, and AI Agents.


  Bizdevo''s developer surface includes engineering blog, pricing, documentation, support, getting-started guide, and 9 more developer resources.'
plans:
- name: Bizdevo Plans Pricing
  plan_count: 2
  slug: bizdevo-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Bizdevo Rate Limits
  slug: bizdevo-io-rate-limits
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 20.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.39
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bizdevo Domain Security
  slug: bizdevo-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bizdevo-io
tags:
- Company
- Sales
- Lead Generation
- B2B
- AI Agents
- Marketing
- MCP
website: https://bizdevo.io/
---
