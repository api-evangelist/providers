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
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Shotlingo API provides endpoints for managing projects, translations, and assets.
  name: Shotlingo API
  slug: shotlingo-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/shotlingo-com/plans/shotlingo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shotlingo-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/shotlingo-com/llms/shotlingo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shotlingo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shotlingo-com/mcp/shotlingo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shotlingo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shotlingo-com/well-known/shotlingo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shotlingo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shotlingo-com/hosts/shotlingo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shotlingo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shotlingo-com/vendors/shotlingo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shotlingo-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/shotlingo-com/packages/shotlingo-com-packages.yml
  title: ''
  type: SDKs
  url: packages/shotlingo-com-packages.yml
- group: build
  href: https://artifacts.apis.io/shotlingo-com/packages/shotlingo-com-packages.yml
  title: ''
  type: Packages
  url: packages/shotlingo-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shotlingo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://shotlingo.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shotlingo.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://shotlingo.com/login
- group: auth
  href: https://artifacts.apis.io/shotlingo-com/security/shotlingo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shotlingo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shotlingo.com/
- group: company
  title: ''
  type: Blog
  url: https://shotlingo.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://shotlingo.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://shotlingo.com/tools/
- group: operate
  title: ''
  type: Roadmap
  url: https://shotlingo.com/roadmap/
coverage:
  checked: '2026-11-24'
  detail: Documentation page exists but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://shotlingo.com/tools/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Shotlingo provides an online tool to design and localize App Store and Google Play screenshots. Users can create screenshot sets, translate captions into 41 languages, and export directly to App Store Connect. The service offers free and paid plans, targeting app developers who need fast, localized marketing assets.
image: https://shotlingo.com/og-image.png?v=744dc93d
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.shotlingo.com requiring OAuth.
  name: Shotlingo MCP Server
  slug: shotlingo-com-mcp-yml
modified: '2026-11-24'
name: Shotlingo
nav: Providers
network: true
overview: 'Shotlingo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile, Design, Localization, Marketing, and Software-as-a-Service.


  Shotlingo''s developer surface includes support, engineering blog, pricing, documentation, and 14 more developer resources.'
plans:
- name: Shotlingo Plans Pricing
  plan_count: 4
  slug: shotlingo-com-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 24.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.47
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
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
  previous_composite: 24.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shotlingo Domain Security
  slug: shotlingo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shotlingo-com
tags:
- Mobile
- Design
- Localization
- Marketing
- Software-as-a-Service
website: https://shotlingo.com/
---
