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
  band: human-only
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/toolhail-com/llms/toolhail-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolhail-com-llms.txt
- group: other
  href: https://artifacts.apis.io/toolhail-com/hosts/toolhail-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolhail-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolhail-com/vendors/toolhail-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolhail-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/toolhail-com/security/toolhail-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolhail-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolhail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://toolhail.com/guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/toolhail
- group: commercial
  title: ''
  type: Pricing
  url: https://toolhail.com/#tiers
created: '2026-11-26'
description: ToolHail provides a discovery-and-payment layer for AI agents, enabling them to find the appropriate MCP server for any task and call it with pay‑per‑use billing, without any installation. Built on the Model Context Protocol, it offers free tool discovery via find_mcp_server and a metered call_tool proxy that handles Stripe payments. The platform aims to simplify agentic commerce by abstracting tool integration and usage costs.
image: https://toolhail.com/og.png
layout: provider
modified: '2026-11-26'
name: ToolHail
nav: Providers
network: true
overview: 'ToolHail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Tool Discovery, and Payments.


  ToolHail''s developer surface includes documentation, pricing, and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.1
  coverage:
    artifact_dirs: 10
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
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ToolHail Domain Security
  slug: toolhail-com-domain-security
  summary_line: TLSv1.3
slug: toolhail-com
tags:
- Company
- Artificial Intelligence
- MCP
- Tool Discovery
- Payments
website: https://toolhail.com/
---
