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
api_count: 1
apis:
- description: Read‑only API providing routes, destinations and related data for users' visa plans.
  name: Transita API
  slug: transita-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/transita-app/plans/transita-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transita-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/transita-app/llms/transita-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transita-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/transita-app/mcp/transita-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/transita-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/transita-app/well-known/transita-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transita-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/transita-app/hosts/transita-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transita-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/transita-app/vendors/transita-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transita-app-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://transita.app/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://transita.app/news
- group: start
  title: ''
  type: Login
  url: https://transita.app/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://transita.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://transita.app/quiz
- group: auth
  href: https://artifacts.apis.io/transita-app/security/transita-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transita-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transita.app/
- group: docs
  title: ''
  type: Documentation
  url: https://transita.app/developers
- group: company
  title: ''
  type: Blog
  url: https://transita.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transita.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transita.app/privacy
coverage:
  checked: '2026-11-27'
  detail: The developer portal provides HTML documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://transita.app/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Transita provides a workspace platform that helps individuals plan and execute moves abroad. Users can take a short quiz to discover suitable work, study, family or remote‑work visa routes across sixteen countries, track required documents, deadlines and costs, and manage the application process within a free workspace. The service also offers a paid plan with advanced checklists, cost estimates and personalized filing order suggestions, aiming to simplify international relocation for tech professionals and other travelers.
image: https://transita.app/opengraph-image?51f5d35e4eda558f
layout: provider
mcp_servers:
- description: Remote MCP server at transita.app.
  name: Transita MCP Server
  slug: transita-app-mcp-yml
modified: '2026-11-26'
name: Transita
nav: Providers
network: true
overview: 'Transita is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Visa, Relocation, Immigration, and Software-as-a-Service.


  Transita''s developer surface includes pricing, changelog, getting-started guide, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Transita Plans Pricing
  plan_count: 2
  slug: transita-app-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 24.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Transita Domain Security
  slug: transita-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transita-app
tags:
- Company
- Visa
- Relocation
- Immigration
- Software-as-a-Service
website: https://transita.app/
---
