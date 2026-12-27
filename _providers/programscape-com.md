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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programscape aggregates startup credit programs and resources.
  name: Programscape API
  slug: programscape-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/programscape-com/plans/programscape-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/programscape-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/programscape-com/llms/programscape-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/programscape-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/programscape-com/mcp/programscape-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/programscape-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/programscape-com/well-known/programscape-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/programscape-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/programscape-com/hosts/programscape-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/programscape-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/programscape-com/vendors/programscape-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/programscape-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://programscape.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://programscape.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://programscape.com/plans
- group: docs
  title: ''
  type: Documentation
  url: https://programscape.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://programscape.com/programs/apple-testflight-guide
- group: auth
  href: https://artifacts.apis.io/programscape-com/security/programscape-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/programscape-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://programscape.com/
coverage:
  checked: '2026-11-22'
  detail: Guides page is a JavaScript‑rendered Next.js site, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://programscape.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Programscape is a platform that aggregates startup credit programs, resources, and guidance from major cloud and service providers. Founded by Dave Siegfried, it helps founders discover and apply for credits, discounts, and support across providers such as AWS, GCP, Azure, OpenAI, and many more, streamlining the process to accelerate building and scaling their businesses.
image: https://programscape.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at programscape.com.
  name: Programscape MCP Server
  slug: programscape-com-mcp-yml
modified: '2026-11-21'
name: Programscape
nav: Providers
network: true
overview: 'Programscape is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Startups, Credit, Resources, Founders, and Platform.


  Programscape''s developer surface includes pricing, documentation, getting-started guide, and 10 more developer resources.'
plans:
- name: Programscape Plans Pricing
  plan_count: 3
  slug: programscape-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 21.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Programscape Domain Security
  slug: programscape-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: programscape-com
tags:
- Startups
- Credit
- Resources
- Founders
- Platform
website: https://programscape.com/
---
