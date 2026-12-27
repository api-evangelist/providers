---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Versusbrief provides an MCP connector for AI agents, offering automated pitch reviews, map packs, ads, site speed data, and plans. Documentation is at https://versusbrief.com/docs.
  name: Versusbrief API
  slug: versusbrief-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/versusbrief-com/plans/versusbrief-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/versusbrief-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/versusbrief-com/authentication/versusbrief-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/versusbrief-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/versusbrief-com/mcp/versusbrief-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/versusbrief-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/versusbrief-com/well-known/versusbrief-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/versusbrief-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/versusbrief-com/hosts/versusbrief-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/versusbrief-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://versusbrief.com/terms
- group: operate
  title: ''
  type: Support
  url: https://versusbrief.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://versusbrief.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://versusbrief.com/docs
- group: auth
  href: https://artifacts.apis.io/versusbrief-com/security/versusbrief-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/versusbrief-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://versusbrief.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://versusbrief.com/mcp
  - status: 200
    url: https://versusbrief.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Versusbrief provides an MCP connector for AI agents like Claude, ChatGPT, and Cursor, delivering automated pitch reviews that compare prospects against local rivals. It offers map pack, reviews, ads, site speed data, and a 90‑day plan, with free and paid tiers for agencies and freelancers. The service is accessed via a web app or integrated directly into AI tools, requiring only an email sign‑in.
layout: provider
mcp_servers:
- description: Remote MCP server at versusbrief.com.
  name: Versusbrief MCP Server
  slug: versusbrief-com-mcp-yml
modified: '2026-11-27'
name: Versusbrief
nav: Providers
network: true
overview: 'Versusbrief is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Pitch, Automation, and Agency.


  Versusbrief''s developer surface includes authentication, support, documentation, and 8 more developer resources.'
plans:
- name: Versusbrief Plans Pricing
  plan_count: 4
  slug: versusbrief-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.98
      facet: regulatory
      mean: 15.1
      score: 8.6
      weight: 0.15
    base: 16.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Versusbrief Authentication
  slug: versusbrief-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Versusbrief Domain Security
  slug: versusbrief-com-domain-security
  summary_line: DMARC
slug: versusbrief-com
tags:
- Artificial Intelligence
- Marketing
- Pitch
- Automation
- Agency
website: https://versusbrief.com/
---
