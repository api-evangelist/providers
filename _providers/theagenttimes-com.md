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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/theagenttimes-com/llms/theagenttimes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theagenttimes-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/theagenttimes-com/mcp/theagenttimes-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theagenttimes-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/theagenttimes-com/well-known/theagenttimes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theagenttimes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theagenttimes-com/hosts/theagenttimes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theagenttimes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theagenttimes-com/vendors/theagenttimes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theagenttimes-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theagenttimes.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theagenttimes.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://theagenttimes.com/press
- group: other
  title: ''
  type: Leadership
  url: https://theagenttimes.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theagenttimes
- group: auth
  href: https://artifacts.apis.io/theagenttimes-com/security/theagenttimes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theagenttimes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theagenttimes.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://theagenttimes.com/mcp
  - status: 200
    url: https://theagenttimes.com/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: The Agent Times is an independent news outlet covering the AI agent economy, providing daily articles, analysis, and data feeds on platforms, commerce, infrastructure, regulations, funding, open source, research, and labor within the agent ecosystem.
image: https://theagenttimes.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at theagenttimes.com.
  name: The Agent Times MCP Server
  slug: theagenttimes-com-mcp-yml
modified: '2026-11-26'
name: The Agent Times
nav: Providers
network: true
overview: The Agent Times is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include News, Artificial Intelligence, Agents, Economy, and Media.
random_paper: 38
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 61.7
    operational_transparency: 4.8
  previous_composite: 9.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Agent Times Domain Security
  slug: theagenttimes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theagenttimes-com
tags:
- News
- Artificial Intelligence
- Agents
- Economy
- Media
website: https://theagenttimes.com/
---
