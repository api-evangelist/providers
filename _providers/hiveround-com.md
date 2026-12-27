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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Marketplace Connectivity Platform API providing tools for listing, searching, and retrieving live raise projects.
  name: Hiveround MCP API
  slug: hiveround-mcp-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/hiveround-com/llms/hiveround-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hiveround-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hiveround-com/mcp/hiveround-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hiveround-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hiveround-com/well-known/hiveround-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hiveround-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hiveround-com/hosts/hiveround-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hiveround-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hiveround-com/vendors/hiveround-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hiveround-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hiveround.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hiveround.com/privacy
- group: start
  title: ''
  type: Login
  url: https://hiveround.com/login
- group: auth
  href: https://artifacts.apis.io/hiveround-com/security/hiveround-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiveround-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hiveround.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hiveround.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://hiveround.com/api/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://hiveround.com/mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hiveround.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hiveround.com/.well-known/skills/index.json
created: '2026-11-11'
description: Hiveround is a marketplace connecting builders and investors, enabling creators to showcase what they are shipping and raise capital through a public site and an MCP server. The platform provides structured tools for listing, searching, and retrieving live raise projects, with optional API key authentication for advanced actions. It also offers a comprehensive library of guides on venture fundraising, covering fundamentals, pitch creation, due diligence, and legal closing, organized into 17 pillars and over 70 articles. Hiveround aims to streamline the fundraising process for AI‑enabled agents and startups, fostering transparent communication between founders and investors.
image: https://hiveround.com/opengraph-image?f9d232be779131c5
layout: provider
mcp_servers:
- description: Remote MCP server at hiveround.com requiring an API key.
  name: Hiveround MCP Server
  slug: hiveround-com-mcp-yml
modified: '2026-11-11'
name: Hiveround
nav: Providers
network: true
overview: 'Hiveround is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Fundraising, AI Agents, Startups, and Investor.


  Hiveround''s developer surface includes documentation, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hiveround-com/hiveround-com-2026-12-08T214814.png
security:
- kind: domain-security
  name: Hiveround Domain Security
  slug: hiveround-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: hiveround-com
tags:
- Marketplace
- Fundraising
- AI Agents
- Startups
- Investor
website: https://hiveround.com/
---
