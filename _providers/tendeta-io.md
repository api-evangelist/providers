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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tendeta-io/plans/tendeta-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tendeta-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tendeta-io/llms/tendeta-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tendeta-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/tendeta-io/mcp/tendeta-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tendeta-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tendeta-io/well-known/tendeta-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tendeta-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tendeta-io/hosts/tendeta-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tendeta-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tendeta-io/vendors/tendeta-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tendeta-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tendeta.io/terms
- group: operate
  title: ''
  type: Support
  url: https://help.tendeta.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tendeta.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tendeta.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tendeta.io/pricing
- group: start
  title: ''
  type: Login
  url: https://tendeta.io/auth/login
- group: company
  title: ''
  type: Blog
  url: https://blog.tendeta.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.tendeta.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tendeta
- group: auth
  href: https://artifacts.apis.io/tendeta-io/security/tendeta-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tendeta-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tendeta.io/
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are HTML with no machine‑readable OpenAPI/AsyncAPI spec discovered.
  evidence:
  - status: 200
    url: https://dev.tendeta.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: tendeta provides a platform for creating online stores quickly and easily. Users can customize their storefronts, add products, and manage orders entirely from a mobile device without needing a laptop. The service supports multiple languages, offers various tools such as link‑in‑bio store grid generator, product catalog PDF generator, and integrations with Google Sheets and Airtable. It aims to simplify e‑commerce for small businesses and creators, offering a free starter plan and transparent pricing.
image: https://tendeta.io/og/landing/en.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tendeta.io.
  name: tendeta MCP Server
  slug: tendeta-io-mcp-yml
modified: '2026-11-26'
name: tendeta
nav: Providers
network: true
overview: 'tendeta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Storefront, Low-Code, Multi-language, and Mobile.


  tendeta''s developer surface includes support, pricing, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: tendeta Plans Pricing
  plan_count: 2
  slug: tendeta-io-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 19.0
  previous_composite: 22.1
  provenance:
    mcp: first-party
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
  name: tendeta Domain Security
  slug: tendeta-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tendeta-io
tags:
- E-Commerce
- Storefront
- Low-Code
- Multi-language
- Mobile
website: https://tendeta.io/
---
