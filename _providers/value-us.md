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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 9.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Verified retail intelligence (deals, policies, VUS score) for AI assistants.
  name: value-us API
  slug: value-us-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/value-us/llms/value-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/value-us-llms.txt
- group: agent
  href: https://artifacts.apis.io/value-us/mcp/value-us-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/value-us-mcp.yml
- group: agent
  href: https://artifacts.apis.io/value-us/well-known/value-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/value-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/value-us/hosts/value-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/value-us-hosts.yml
- group: other
  href: https://artifacts.apis.io/value-us/vendors/value-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/value-us-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://value.us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://value.us/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://value.us/whats-new
- group: auth
  href: https://artifacts.apis.io/value-us/security/value-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/value-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://value.us/
- group: auth
  href: https://artifacts.apis.io/value-us/security/value-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/value-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://value.us/
created: '2026-11-27'
description: 'value-us is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at value.us.
  name: value-us MCP Server
  slug: value-us-mcp-yml
modified: '2026-11-27'
name: value-us
nav: Providers
network: true
overview: 'value-us is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Deals, Retail Verification, and Discounts.


  value-us'' developer surface includes changelog and 11 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 56.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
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
  name: value-us Domain Security
  slug: value-us-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: value-us
tags:
- Deals
- Retail Verification
- Discounts
website: https://value.us/
---
