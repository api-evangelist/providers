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
  score: 7.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/wunel-com/plans/wunel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wunel-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wunel-com/llms/wunel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wunel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wunel-com/mcp/wunel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wunel-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wunel-com/well-known/wunel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wunel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wunel-com/hosts/wunel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wunel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wunel-com/vendors/wunel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wunel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wunel.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.wunel.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.wunel.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wunel.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wunel.com/pricing
- group: auth
  href: https://artifacts.apis.io/wunel-com/security/wunel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wunel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wunel.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://mcp.wunel.com/mcp
  - status: 200
    url: https://wunel.com/
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: Wunel provides a shared, governed workspace where humans and AI agents co‑edit markdown documents. Each block is attributed to its author, and AI edits await human review. The platform integrates with Claude, ChatGPT, and any MCP client via its MCP server at https://mcp.wunel.com/mcp. Hosted in the EU, it offers a free tier with unlimited collaboration.
image: https://www.wunel.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.wunel.com.
  name: Wunel MCP Server
  slug: wunel-com-mcp-yml
modified: '2026-11-28'
name: Wunel
nav: Providers
network: true
overview: 'Wunel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Artificial Intelligence, Workspace, Productivity, and OpenAI.


  Wunel''s developer surface includes support, pricing, and 11 more developer resources.'
plans:
- name: Wunel Plans Pricing
  plan_count: 2
  slug: wunel-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wunel Domain Security
  slug: wunel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wunel-com
tags:
- Collaboration
- Artificial Intelligence
- Workspace
- Productivity
- OpenAI
website: https://wunel.com/
---
