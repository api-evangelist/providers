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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/remodeleriq-com/llms/remodeleriq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remodeleriq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/remodeleriq-com/mcp/remodeleriq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/remodeleriq-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/remodeleriq-com/well-known/remodeleriq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remodeleriq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/remodeleriq-com/hosts/remodeleriq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remodeleriq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/remodeleriq-com/vendors/remodeleriq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remodeleriq-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/remodeleriq-com/security/remodeleriq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remodeleriq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remodeleriq.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://remodeleriq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remodeleriq.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://intelligence.remodeleriq.com/blog/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://remodeleriq.com/mcp
  - status: 200
    url: https://remodeleriq.com/
  reason: no-developer-program
  state: none
created: '2026-11-22'
description: RemodelerIQ provides a platform for homeowners to manage remodeling projects, set budgets, receive contractor bids, and visualize designs. Users can start for free, upload photos, get AI‑generated design suggestions, and compare bids against their budget, with tools for negotiation and cost tracking. The service integrates data from Zonda, Houzz, and BLS labor statistics to deliver accurate cost estimates and offers AI‑powered design renders and budgeting assistance.
image: https://remodeleriq.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at remodeleriq.com.
  name: RemodelerIQ MCP Server
  slug: remodeleriq-com-mcp-yml
modified: '2026-11-22'
name: RemodelerIQ
nav: Providers
network: true
overview: 'RemodelerIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Homeowner, Remodeling, Budgeting, Artificial Intelligence, and Design.


  RemodelerIQ''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 6.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.0
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 1.2
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RemodelerIQ Domain Security
  slug: remodeleriq-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: remodeleriq-com
tags:
- Homeowner
- Remodeling
- Budgeting
- Artificial Intelligence
- Design
website: https://remodeleriq.com/
---
