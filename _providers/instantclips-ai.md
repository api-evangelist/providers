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
- description: API for InstantClips video ad generation service
  name: InstantClips API
  slug: instantclips-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/instantclips-ai/plans/instantclips-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instantclips-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/instantclips-ai/changelog/instantclips-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/instantclips-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/instantclips-ai/llms/instantclips-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instantclips-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/instantclips-ai/mcp/instantclips-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/instantclips-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/instantclips-ai/well-known/instantclips-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instantclips-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/instantclips-ai/hosts/instantclips-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instantclips-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/instantclips-ai/vendors/instantclips-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instantclips-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://app.instantclips.ai/support
- group: company
  title: ''
  type: Newsroom
  url: https://instantclips.ai/press/
- group: start
  title: ''
  type: GettingStarted
  url: https://app.instantclips.ai/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://instantclips.ai/whats-new/
- group: auth
  href: https://artifacts.apis.io/instantclips-ai/security/instantclips-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instantclips-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instantclips.ai/
- group: company
  title: ''
  type: About
  url: https://instantclips.ai/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://instantclips.ai/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.instantclips.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.instantclips.ai/privacy
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://instantclips.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: InstantClips, a product of Instant Studio, provides AI‑generated video ads for online sellers and agencies. By turning product links and photos into branded video scripts, it lets users review and approve content before automatic production, supporting brands like Sun Life, Urban Revivo, and Inchcape. The service eliminates filming, editing, and prompt writing, offering a fast, scalable solution for e‑commerce marketing.
image: https://instantclips.ai/assets/og-image.jpg?v=9a106b246d
layout: provider
mcp_servers:
- description: Remote MCP server at app.instantclips.ai.
  name: Instant Studio MCP Server
  slug: instantclips-ai-mcp-yml
modified: '2026-11-12'
name: Instant Studio
nav: Providers
network: true
overview: 'Instant Studio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video Ads, E-Commerce, Marketing, and Automation.


  Instant Studio''s developer surface includes changelog, support, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: Instant Studio Plans Pricing
  plan_count: 4
  slug: instantclips-ai-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instantclips-ai/instantclips-ai-2026-12-08T220811.png
security:
- kind: domain-security
  name: Instant Studio Domain Security
  slug: instantclips-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instantclips-ai
tags:
- Artificial Intelligence
- Video Ads
- E-Commerce
- Marketing
- Automation
website: https://instantclips.ai/
---
