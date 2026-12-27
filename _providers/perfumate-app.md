---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/perfumate-app/plans/perfumate-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perfumate-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/perfumate-app/llms/perfumate-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perfumate-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/perfumate-app/mcp/perfumate-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/perfumate-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/perfumate-app/well-known/perfumate-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perfumate-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/perfumate-app/hosts/perfumate-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perfumate-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/perfumate-app/vendors/perfumate-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perfumate-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/perfumate-app/security/perfumate-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perfumate-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perfumate.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://perfumate.app/landing
- group: commercial
  title: ''
  type: Pricing
  url: https://perfumate.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perfumate.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perfumate.app/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/perfumate-app/workspace
created: '2026-11-20'
description: PerfuMate provides perfume formulation software for independent perfumers, offering a web and Android based editor with a catalog of over 2,200 materials, live IFRA compliance checks, scent profiling, batch scaling, and AI‑assisted formulation. The platform includes free starter access, paid plans, and integrates with ChatGPT and Claude for creative assistance.
image: https://perfumate.app/icons/Icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at perfumate.app.
  name: PerfuMate MCP Server
  slug: perfumate-app-mcp-yml
modified: '2026-11-20'
name: PerfuMate
nav: Providers
network: true
overview: 'PerfuMate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Perfume, Software, Formulation, and Artificial Intelligence.


  PerfuMate''s developer surface includes getting-started guide, pricing, and 11 more developer resources.'
plans:
- name: PerfuMate Plans Pricing
  plan_count: 4
  slug: perfumate-app-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PerfuMate Domain Security
  slug: perfumate-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perfumate-app
tags:
- Company
- Perfume
- Software
- Formulation
- Artificial Intelligence
website: https://perfumate.app/
---
