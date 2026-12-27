---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/routavo-com/llms/routavo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/routavo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/routavo-com/a2a/routavo-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/routavo-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/routavo-com/mcp/routavo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/routavo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/routavo-com/well-known/routavo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/routavo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/routavo-com/hosts/routavo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/routavo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/routavo-com/vendors/routavo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/routavo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/routavo-com/security/routavo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/routavo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://routavo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://routavo.com/llms.txt
coverage:
  checked: '2026-11-23'
  detail: No public developer program or API documentation was found; the only API reference URL returned 404.
  evidence:
  - status: 404
    url: https://routavo.com/api
  - status: no-response
    url: https://api.routavo.com/
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: Routavo provides a platform that enables AI agents to discover and integrate APIs into their workflows, helping product owners increase usage and revenue. By joining the waitlist, developers can gain early access to tools that improve API visibility across AI assistants, offering dynamic pricing and usage analytics. The service aims to boost API adoption by presenting clear documentation, error handling, and pricing models tailored for AI-driven interactions.
image: https://routavo.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at routavo.com.
  name: Routavo MCP Server
  slug: routavo-com-mcp-yml
modified: '2026-11-23'
name: Routavo
nav: Providers
network: true
overview: 'Routavo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, API Discovery, Revenue-Boost, and Waitlist.


  Routavo''s developer surface includes documentation and 8 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 7.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 6.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Routavo Domain Security
  slug: routavo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: routavo-com
tags:
- Artificial Intelligence
- Platform
- API Discovery
- Revenue-Boost
- Waitlist
website: https://routavo.com/
---
