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
    agent_skills: verified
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
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: EasyGerber provides a manufacturing API accessed via MCP endpoint, but no public OpenAPI or other machine‑readable contract is available.
  name: EasyGerber API
  slug: easygerber-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/easygerber-com/plans/easygerber-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easygerber-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/easygerber-com/mcp/easygerber-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/easygerber-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/easygerber-com/well-known/easygerber-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easygerber-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/easygerber-com/hosts/easygerber-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/easygerber-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/easygerber-com/vendors/easygerber-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/easygerber-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.easygerber.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.easygerber.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.easygerber.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.easygerber.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EasyGerber
- group: auth
  href: https://artifacts.apis.io/easygerber-com/security/easygerber-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easygerber-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easygerber.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/easygerber/easygerber-agent-plugin
coverage:
  checked: '2026-11-06'
  detail: Pricing page https://www.easygerber.com/pricing returns HTML but no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts are published.
  evidence:
  - status: 200
    url: https://www.easygerber.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: 'easygerber-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at www.easygerber.com.
  name: EasyGerber MCP Server
  slug: easygerber-com-mcp-yml
modified: '2026-11-06'
name: EasyGerber
nav: Providers
network: true
overview: 'EasyGerber is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include PCB Design, AI Design, Parts Library, and Manufacturing files.


  EasyGerber''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: EasyGerber Plans Pricing
  plan_count: 2
  slug: easygerber-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 28.0
    catalog_earned_first_party: 8.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 40.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EasyGerber Domain Security
  slug: easygerber-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: easygerber-com
tags:
- PCB Design
- AI Design
- Parts Library
- Manufacturing files
website: https://easygerber.com/
---
