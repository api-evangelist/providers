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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 26.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Novoloop provides a sustainability platform but no public machine‑readable API contract was found.
  name: Novoloop API
  slug: novoloop-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/novoloop/llms/novoloop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novoloop-llms.txt
- group: agent
  href: https://artifacts.apis.io/novoloop/mcp/novoloop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/novoloop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/novoloop/well-known/novoloop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/novoloop-well-known.yml
- group: other
  href: https://artifacts.apis.io/novoloop/hosts/novoloop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novoloop-hosts.yml
- group: other
  href: https://artifacts.apis.io/novoloop/vendors/novoloop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/novoloop-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.novoloop.com/press
- group: auth
  href: https://artifacts.apis.io/novoloop/security/novoloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novoloop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.novoloop.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.novoloop.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.novoloop.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.novoloop.com/contact
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://www.novoloop.com/mcp
  - status: 200
    url: https://www.novoloop.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Novoloop is a sustainability‑focused company that transforms hard‑to‑recycle plastic waste into high‑performance, circular materials through its Lifecycling™ and Recycled+™ platforms. By chemically converting post‑consumer polyethylene into performance polymers such as TPU, Novoloop reduces carbon emissions and enables a waste‑free, circular economy. The venture‑backed firm partners with manufacturers to replace virgin plastics with recycled, low‑impact alternatives, advancing climate goals and material innovation.
image: https://static.wixstatic.com/media/ec0f98_b15b5e7e1bb04ea9af376c6da7b070df~mv2.jpg/v1/fill/w_864,h_589,al_c/ec0f98_b15b5e7e1bb04ea9af376c6da7b070df~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.novoloop.com.
  name: Novoloop MCP Server
  slug: novoloop-mcp-yml
modified: '2026-12-17'
name: Novoloop
nav: Providers
network: true
overview: 'Novoloop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sustainability, Circular Economy, Plastics Recycling, Climate Tech, and Materials Innovation.


  Novoloop''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 78.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novoloop Domain Security
  slug: novoloop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: novoloop
tags:
- Sustainability
- Circular Economy
- Plastics Recycling
- Climate Tech
- Materials Innovation
website: https://www.novoloop.com/
---
