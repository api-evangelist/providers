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
api_count: 1
apis:
- description: API for Raza Rizwan's Agentic AI platform, as described in the developer guide.
  name: Raza Rizwan API
  slug: raza-rizwan-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/razarizwan-com/llms/razarizwan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/razarizwan-com-llms.txt
- group: other
  href: https://artifacts.apis.io/razarizwan-com/hosts/razarizwan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/razarizwan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/razarizwan-com/vendors/razarizwan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/razarizwan-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rrizwan98
- group: docs
  title: ''
  type: Documentation
  url: https://razarizwan.com/guides/raza-developer.html
- group: auth
  href: https://artifacts.apis.io/razarizwan-com/security/razarizwan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/razarizwan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://razarizwan.com/
coverage:
  checked: '2026-11-22'
  detail: Developer guide pages contain no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://razarizwan.com/guides/raza-developer.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Raza Rizwan is an AI engineering consultancy offering Agentic AI Workers, forward deployed engineer services, and custom AI helpers for teams. Based in Karachi, Pakistan, the company builds repeatable workflows, integrates tools, and delivers AI-driven automation solutions worldwide. The platform provides a free tier for Claude users and a paid developer beta, focusing on practical AI applications for businesses.
image: https://razarizwan.com/assets/og-home.jpg
layout: provider
modified: '2026-11-22'
name: Raza Rizwan
nav: Providers
network: true
overview: 'Raza Rizwan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Automation, Result as a Service, Workflow Automation, AI Agents, and Developer Tools.


  Raza Rizwan''s developer surface includes documentation and 6 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.81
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
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - pakistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Raza Rizwan Domain Security
  slug: razarizwan-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: razarizwan-com
tags:
- AI Automation
- Result as a Service
- Workflow Automation
- AI Agents
- Developer Tools
- Consulting
website: https://razarizwan.com/
---
