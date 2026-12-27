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
    consent_identity: signal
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/openboss-lol/plans/openboss-lol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openboss-lol-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/openboss-lol/llms/openboss-lol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openboss-lol-llms.txt
- group: agent
  href: https://artifacts.apis.io/openboss-lol/mcp/openboss-lol-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openboss-lol-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openboss-lol/well-known/openboss-lol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openboss-lol-well-known.yml
- group: other
  href: https://artifacts.apis.io/openboss-lol/hosts/openboss-lol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openboss-lol-hosts.yml
- group: other
  href: https://artifacts.apis.io/openboss-lol/vendors/openboss-lol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openboss-lol-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openboss.lol/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openboss.lol/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://openboss.lol/pricing
- group: auth
  href: https://artifacts.apis.io/openboss-lol/security/openboss-lol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openboss-lol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openboss.lol/
coverage:
  checked: '2026-11-20'
  detail: MCP endpoint returned 405 Method Not Allowed, no OpenAPI/AsyncAPI/GraphQL spec found
  evidence:
  - status: 405
    url: https://api.openboss.lol/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: 'openboss-lol is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://openboss.lol/og/boss?seed=0x5aa0286f0f0454c4&tier=common&hp=1394&max=1500&name=Citlumbo&epithet=the+Star+They+Hung+Too+Low
layout: provider
mcp_servers:
- description: Remote MCP server at api.openboss.lol.
  name: openboss-lol MCP Server
  slug: openboss-lol-mcp-yml
modified: '2026-11-19'
name: openboss-lol
nav: Providers
network: true
overview: 'openboss-lol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  openboss-lol''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: openboss-lol Plans Pricing
  plan_count: 4
  slug: openboss-lol-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 29.0
    catalog_earned_first_party: 12.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: openboss-lol Domain Security
  slug: openboss-lol-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: openboss-lol
tags:
- Company
website: https://openboss.lol/
---
