---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Open access
  onboarding: open
  pricing: enterprise
  public: true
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
    cli: full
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Open-source Model Context Protocol server and CLI from Altronis, run locally over stdio (npx -y @altronis/altronis-mcp). Read-only tools over the public altronis.sg endpoints: ask the Lyra AI consulta'
  name: Altronis MCP Server
  slug: altronis-mcp
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/altronis-sg/cli/altronis-sg-cli.yml
  title: ''
  type: CLI
  url: cli/altronis-sg-cli.yml
- group: agent
  href: https://artifacts.apis.io/altronis-sg/mcp/altronis-sg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/altronis-sg-mcp.yml
- group: other
  href: https://artifacts.apis.io/altronis-sg/hosts/altronis-sg-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/altronis-sg-hosts.yml
- group: other
  href: https://artifacts.apis.io/altronis-sg/vendors/altronis-sg-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/altronis-sg-vendors.yml
- group: build
  href: https://artifacts.apis.io/altronis-sg/packages/altronis-sg-packages.yml
  title: ''
  type: SDKs
  url: packages/altronis-sg-packages.yml
- group: build
  href: https://artifacts.apis.io/altronis-sg/packages/altronis-sg-packages.yml
  title: ''
  type: Packages
  url: packages/altronis-sg-packages.yml
- group: auth
  href: https://artifacts.apis.io/altronis-sg/security/altronis-sg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altronis-sg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://altronis.sg/
- group: company
  title: ''
  type: Blog
  url: https://altronis.sg/blog
- group: company
  title: ''
  type: Newsroom
  url: https://altronis.sg/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://altronis.sg/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://altronis.sg/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://altronis.sg/privacy
created: '2026-12-24'
description: 'Altronis (Altronis Pte. Ltd.) is a Singapore AI consultancy specialising in private, on-premises AI: agentic AI design and deployment, AI governance, risk and compliance, private LLM infrastructure, AI product ownership, enterprise knowledge AI and AI rescue. For developers and agents it publishes the open-source Altronis MCP server and CLI (@altronis/altronis-mcp, stdio, no API key) that wrap read-only altronis.sg endpoints for its Lyra consultant, an AI cost estimator, and Singapore AI events, news and ecosystem data, plus a Singapore government open-data MCP server (@altronis/sgdata-mcp).'
image: https://altronis.sg/images/altronis-logo.jpg
layout: provider
mcp_servers:
- description: Ask the Altronis AI consultant, estimate AI cost (cloud vs own box), SG AI events, news. Read-only.
  name: Altronis MCP Server
  slug: io-github-sypherin-altronis-mcp
modified: '2026-12-24'
name: Altronis
nav: Providers
network: true
overview: 'Altronis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Consulting, MCP, and Singapore.


  Altronis'' developer surface includes CLI, engineering blog, and 11 more developer resources.'
plans:
- name: Altronis Plans Pricing
  plan_count: 0
  slug: altronis-sg-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 15.1
      score: 11.4
      weight: 0.15
    base: 16.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Altronis Domain Security
  slug: altronis-sg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: altronis-sg
tags:
- Company
- Artificial Intelligence
- Consulting
- MCP
- Singapore
- On-Premises AI
- LLM
website: https://altronis.sg/
---
