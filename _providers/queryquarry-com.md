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
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for QueryQuarry talent marketplace, documented at the Docs page.
  name: QueryQuarry API
  slug: queryquarry-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/queryquarry-com/plans/queryquarry-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/queryquarry-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/queryquarry-com/llms/queryquarry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/queryquarry-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/queryquarry-com/mcp/queryquarry-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/queryquarry-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/queryquarry-com/well-known/queryquarry-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/queryquarry-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/queryquarry-com/hosts/queryquarry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/queryquarry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/queryquarry-com/vendors/queryquarry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/queryquarry-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://queryquarry.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://queryquarry.com/recruiter/onboarding
- group: auth
  href: https://artifacts.apis.io/queryquarry-com/security/queryquarry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/queryquarry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://queryquarry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://queryquarry.com/docs
- group: company
  title: ''
  type: Blog
  url: https://queryquarry.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://queryquarry.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://queryquarry.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QueryQuarry
coverage:
  checked: '2026-11-22'
  detail: Docs page provides HTML only, no OpenAPI/AsyncAPI/GraphQL spec discovered.
  evidence:
  - status: 200
    url: https://queryquarry.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: QueryQuarry is a consent‑based talent marketplace that connects job candidates with recruiters through AI‑driven matching. Candidates upload their resume once, set preferences, and allow recruiters’ AI agents to query a structured talent graph, eliminating traditional applications and ghosting. Recruiters gain direct access to qualified, consented profiles, enabling efficient, privacy‑first hiring. The platform emphasizes data ownership, transparency, and MCP accessibility, offering tools for both candidates and recruiters to manage interactions securely.
image: https://queryquarry.com/QueryQuarry_Logo_512.png
layout: provider
mcp_servers:
- description: Remote MCP server at queryquarry.com.
  name: QueryQuarry MCP Server
  slug: queryquarry-com-mcp-yml
modified: '2026-11-22'
name: QueryQuarry
nav: Providers
network: true
overview: 'QueryQuarry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Artificial Intelligence, Talent Marketplace, Consent Based, and MCP.


  QueryQuarry''s developer surface includes getting-started guide, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: QueryQuarry Plans Pricing
  plan_count: 4
  slug: queryquarry-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 22.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.68
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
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
  name: QueryQuarry Domain Security
  slug: queryquarry-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: queryquarry-com
tags:
- Recruiting
- Artificial Intelligence
- Talent Marketplace
- Consent Based
- MCP
website: https://queryquarry.com/
---
