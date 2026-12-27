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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Integration API for Mographr MCP server
  name: Mographr API
  slug: mographr-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mographr-com/plans/mographr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mographr-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mographr-com/llms/mographr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mographr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mographr-com/mcp/mographr-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mographr-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mographr-com/well-known/mographr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mographr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mographr-com/hosts/mographr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mographr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mographr-com/vendors/mographr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mographr-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mographr.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mographr.com/privacy
- group: auth
  href: https://artifacts.apis.io/mographr-com/security/mographr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mographr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mographr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mographr.com/mcp.md
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mographr.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://bff.mographr.com/tools
- group: operate
  title: ''
  type: Support
  url: https://www.mographr.com/contact
coverage:
  checked: '2026-11-19'
  detail: Mographr's API documentation is served as a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://app.mographr.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Mographr is an AI motion‑graphics studio that turns written descriptions into production‑ready animation. Users can generate lower‑thirds, title cards, chart reveals, and other kinetic typography graphics, exporting MP4, WebM with alpha, or ProRes 4444. The free desktop app runs locally, leveraging user‑provided AI models such as Claude, Codex, or Antigravity, and offers an MCP server for integration with chat assistants. Enterprise plans add premium support, NLE plugins, collaboration, cloud rendering, and SSO.
image: https://www.mographr.com/og-default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mographr.com.
  name: Mographr MCP Server
  slug: mographr-com-mcp-yml
modified: '2026-11-19'
name: Mographr
nav: Providers
network: true
overview: 'Mographr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Motion Graphics, Video Generation, Desktop App, and Creative Tools.


  Mographr''s developer surface includes documentation, pricing, API reference, support, and 10 more developer resources.'
plans:
- name: Mographr Plans Pricing
  plan_count: 2
  slug: mographr-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 19.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 18.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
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
  name: Mographr Domain Security
  slug: mographr-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mographr-com
tags:
- Artificial Intelligence
- Motion Graphics
- Video Generation
- Desktop App
- Creative Tools
website: https://www.mographr.com/
---
