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
  band: human-only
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer API for Opafex platform, providing access to AI agent building and management.
  name: Opafex Platform API
  slug: opafex-platform-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/opafex-com/plans/opafex-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opafex-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/opafex-com/llms/opafex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opafex-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/opafex-com/mcp/opafex-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opafex-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/opafex-com/hosts/opafex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opafex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/opafex-com/vendors/opafex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opafex-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://opafex.com/products/platform/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opafex.com/terms
- group: operate
  title: ''
  type: Support
  url: https://opafex.com/company/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opafex.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opafex
- group: start
  title: ''
  type: DeveloperPortal
  url: https://opafex.com/products/platform/developers
- group: company
  title: ''
  type: Blog
  url: https://opafex.com/blog
- group: auth
  href: https://artifacts.apis.io/opafex-com/security/opafex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opafex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opafex.com/
coverage:
  checked: '2026-11-20'
  detail: Developer portal pages are JavaScript‑rendered single‑page apps with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://opafex.com/products/platform/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Opafex Ltd is a UK‑based AI software consultancy and platform provider based in London. It offers off‑the‑shelf AI agents, chatbots and automation tools, as well as custom‑built solutions for enterprises. The company integrates with 59 provider services, handles data protection and compliance, and provides a metered billing platform. Opafex emphasizes transparency, data security, and UK/EU residency, offering audit trails and data‑processing agreements for its customers.
image: https://opafex.com/opengraph-image?a3afbfc2aff87c51
layout: provider
mcp_servers:
- description: Remote MCP server at opafex.com.
  name: Opafex MCP Server
  slug: opafex-com-mcp-yml
modified: '2026-11-19'
name: Opafex
nav: Providers
network: true
overview: 'Opafex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Consulting, and Platform.


  Opafex''s developer surface includes support, engineering blog, and 12 more developer resources.'
plans:
- name: Opafex Plans Pricing
  plan_count: 3
  slug: opafex-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.21
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opafex Domain Security
  slug: opafex-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: opafex-com
tags:
- Company
- Artificial Intelligence
- Automation
- Consulting
- Platform
- United Kingdom
website: https://opafex.com/
---
