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
  href: https://artifacts.apis.io/taskman-london/llms/taskman-london-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskman-london-llms.txt
- group: agent
  href: https://artifacts.apis.io/taskman-london/mcp/taskman-london-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/taskman-london-mcp.yml
- group: agent
  href: https://artifacts.apis.io/taskman-london/well-known/taskman-london-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taskman-london-well-known.yml
- group: other
  href: https://artifacts.apis.io/taskman-london/hosts/taskman-london-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskman-london-hosts.yml
- group: other
  href: https://artifacts.apis.io/taskman-london/vendors/taskman-london-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taskman-london-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taskman.london/terms
- group: company
  title: ''
  type: Blog
  url: https://taskman.london/blog/service-areas
- group: auth
  href: https://artifacts.apis.io/taskman-london/security/taskman-london-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskman-london-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taskman.london/
coverage:
  checked: '2026-11-25'
  detail: TaskMan of London offers handyman services and does not provide a public API.
  evidence:
  - status: 200
    url: https://taskman.london/
  reason: not-a-software-company
  state: none
created: '2026-11-25'
description: TaskMan of London provides on-demand handyman services across London, offering furniture assembly, TV mounting, curtain fitting, carpentry, painting, decorating, and basic electrical work. Customers can request quotes via WhatsApp or phone, receive DBS‑checked and insured professionals, and book half‑day or full‑day appointments. The service covers IKEA and other brand furniture, smart‑home installations, and minor plumbing, with transparent pricing and a focus on convenience and reliability.
image: https://taskman.london/og-image-2026-10.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at taskman.london.
  name: TaskMan of London MCP Server
  slug: taskman-london-mcp-yml
modified: '2026-11-25'
name: TaskMan of London
nav: Providers
network: true
overview: 'TaskMan of London is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Handyman, Home Services, London, Furniture Assembly, and Smart Home.


  TaskMan of London''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TaskMan of London Domain Security
  slug: taskman-london-domain-security
  summary_line: TLSv1.3
slug: taskman-london
tags:
- Handyman
- Home Services
- London
- Furniture Assembly
- Smart Home
website: https://taskman.london/
---
