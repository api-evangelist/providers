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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for SlopIt blog service, documented at https://slopit.io/docs
  name: SlopIt API
  slug: slopit-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/slopit-io/plans/slopit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slopit-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/slopit-io/llms/slopit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slopit-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/slopit-io/mcp/slopit-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slopit-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/slopit-io/well-known/slopit-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slopit-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/slopit-io/hosts/slopit-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slopit-io-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.slopit.io/
- group: auth
  href: https://artifacts.apis.io/slopit-io/security/slopit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slopit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slopit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://slopit.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://slopit.io/api/schema
- group: start
  title: ''
  type: GettingStarted
  url: https://slopit.io/pricing
created: '2026-11-24'
description: SlopIt provides a managed SEO and AEO blog service for small businesses, using AI agents to research, write, and fact‑check posts. Users supply notes or voice prompts, and SlopIt publishes the content on the user’s domain, handling SEO optimization, multilingual translation, and analytics. Plans start free with paid tiers offering up to 12 posts per month, custom branding, and detailed stats. The service integrates with Stripe for billing and offers refunds on the first month if unsatisfied.
image: https://slopit.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at slopit.io.
  name: SlopIt MCP Server
  slug: slopit-io-mcp-yml
modified: '2026-11-24'
name: SlopIt
nav: Providers
network: true
overview: 'SlopIt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Blogging, Small Business, and Managed Service.


  SlopIt''s developer surface includes engineering blog, documentation, API reference, getting-started guide, and 7 more developer resources.'
plans:
- name: SlopIt Plans Pricing
  plan_count: 3
  slug: slopit-io-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 17.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.48
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SlopIt Domain Security
  slug: slopit-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: slopit-io
tags:
- SEO
- Artificial Intelligence
- Blogging
- Small Business
- Managed Service
website: https://slopit.io/
---
