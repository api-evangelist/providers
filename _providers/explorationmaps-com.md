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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides map preview generation and related services as described on the Exploration Maps website.
  name: Exploration Maps API
  slug: exploration-maps-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/explorationmaps-com/llms/explorationmaps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/explorationmaps-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/explorationmaps-com/well-known/explorationmaps-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/explorationmaps-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/explorationmaps-com/hosts/explorationmaps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/explorationmaps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/explorationmaps-com/vendors/explorationmaps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/explorationmaps-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.explorationmaps.com/blog/
- group: auth
  href: https://artifacts.apis.io/explorationmaps-com/security/explorationmaps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/explorationmaps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.explorationmaps.com/
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known hosts and the MCP tools list.
  evidence:
  - status: 200
    url: https://www.explorationmaps.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Exploration Maps is a browser‑based mapping tool for junior mining and exploration companies that need professional maps without the GIS overhead. It lets users search public claim datasets, import drillhole and GIS files, style layers, and export clear project maps in PNG, SVG or PDF, all without requiring GIS experience. The service operates the application and publishes guides on its site, supporting exploration geologists, junior mining firms and communications teams.
image: https://www.explorationmaps.com/og-image.png
layout: provider
modified: '2026-11-07'
name: Exploration Maps
nav: Providers
network: true
overview: 'Exploration Maps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mining, GIS, Mapping, Exploration, and Junior Mining.


  Exploration Maps'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exploration Maps Domain Security
  slug: explorationmaps-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: explorationmaps-com
tags:
- Mining
- GIS
- Mapping
- Exploration
- Junior Mining
website: https://www.explorationmaps.com/
---
