---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Protocol Career platform, providing access to case interview preparation resources.
  name: Protocol Career API
  slug: protocol-career-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/protocol-club-com/plans/protocol-club-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/protocol-club-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/protocol-club-com/mcp/protocol-club-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/protocol-club-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/protocol-club-com/hosts/protocol-club-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/protocol-club-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/protocol-club-com/vendors/protocol-club-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/protocol-club-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://protocol-club.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://protocol-club.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://protocol-club.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.protocol-club.com/login
- group: company
  title: ''
  type: Blog
  url: https://protocol-club.com/blog
- group: auth
  href: https://artifacts.apis.io/protocol-club-com/security/protocol-club-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protocol-club-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://protocol-club.com/
coverage:
  checked: '2026-11-22'
  detail: Provider's documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://protocol-club.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Protocol Career is a case interview preparation platform that documents how consulting firms actually hire and scores practice answers for MBA candidates, undergraduates, and experienced hires moving into consulting. The team behind Protocol Career is published by PAP CONSULTING FZ LLE, a free zone company incorporated in the United Arab Emirates.
layout: provider
mcp_servers:
- description: Remote MCP server at app.protocol-club.com.
  name: Protocol Career MCP Server
  slug: protocol-club-com-mcp-yml
modified: '2026-11-22'
name: Protocol Career
nav: Providers
network: true
overview: 'Protocol Career is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Interview-Prep, Consulting, and Software-as-a-Service.


  Protocol Career''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Protocol Career Plans Pricing
  plan_count: 3
  slug: protocol-club-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Protocol Career Domain Security
  slug: protocol-club-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: protocol-club-com
tags:
- Company
- Education
- Interview-Prep
- Consulting
- Software-as-a-Service
website: https://protocol-club.com/
---
