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
- description: Provides SEO services and AI receptionist tools. Documentation is available at the pricing page.
  name: OKC SEO API
  slug: okc-seo-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/okcseo-media/plans/okcseo-media-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/okcseo-media-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/okcseo-media/mcp/okcseo-media-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/okcseo-media-mcp.yml
- group: other
  href: https://artifacts.apis.io/okcseo-media/hosts/okcseo-media-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okcseo-media-hosts.yml
- group: other
  href: https://artifacts.apis.io/okcseo-media/vendors/okcseo-media-vendors.yml
  title: ''
  type: Vendors
  url: vendors/okcseo-media-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okcseo.media/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://okcseo.media/pricing/
- group: auth
  href: https://artifacts.apis.io/okcseo-media/security/okcseo-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okcseo-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://okcseo.media/
coverage:
  checked: '2026-11-19'
  detail: Pricing page is HTML with no machine‑readable spec, and no OpenAPI/AsyncAPI/GraphQL contract was found.
  evidence:
  - status: 200
    url: https://okcseo.media/pricing/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OKC SEO provides local businesses with SEO services, AI-powered receptionist tools, and a transparent pricing model. They generate leads on their own site before offering services nationwide, offering tools like AI visibility scoreboards, research reports, and free audits. Their platform combines human accountability with AI automation to improve online presence and capture calls for clients.
layout: provider
mcp_servers:
- description: Remote MCP server at okcseo.media.
  name: OKC SEO MCP Server
  slug: okcseo-media-mcp-yml
modified: '2026-11-19'
name: OKC SEO
nav: Providers
network: true
overview: 'OKC SEO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Local Business, Marketing, and Services.


  OKC SEO''s developer surface includes pricing and 7 more developer resources.'
plans:
- name: OKC SEO Plans Pricing
  plan_count: 1
  slug: okcseo-media-plans-pricing
random_paper: 1
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 12.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OKC SEO Domain Security
  slug: okcseo-media-domain-security
  summary_line: TLSv1.3 · DMARC
slug: okcseo-media
tags:
- SEO
- Artificial Intelligence
- Local Business
- Marketing
- Services
website: https://okcseo.media/
---
