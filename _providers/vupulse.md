---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/vupulse/hosts/vupulse-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vupulse-hosts.yml
- group: other
  href: https://artifacts.apis.io/vupulse/vendors/vupulse-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vupulse-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vupulse/security/vupulse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vupulse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vupulse.com/
- group: company
  title: ''
  type: Blog
  url: https://vupulse.com/blog/
coverage:
  checked: '2026-12-24'
  detail: vupulse.com is a marketing site whose only links are its product pages (/intelligent-ads, /affiliate-marketing) and blog, with no API, developer or docs page; /api, /developers and /docs return 404, api.vupulse.com answers 404 at its root, and no OpenAPI, AsyncAPI, GraphQL, MCP or GitHub contract was found.
  evidence:
  - status: 200
    url: https://vupulse.com/
  - status: 404
    url: https://vupulse.com/api
  - status: 404
    url: https://vupulse.com/developers
  - status: 404
    url: https://vupulse.com/docs
  - status: 404
    url: https://api.vupulse.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: VuPulse is a marketing technology company that describes its platform as post-click optimization for marketing. It provides a single trackable ad URL that works across networks, social and search and routes each click through audience optimization, segmentation and customer-journey routing; an affiliate-commerce offering aimed at small websites; and VuPulse ImageGuard, an AI-driven service that scans the web for unauthorized use of influencers' images and supports takedown and legal escalation. It is listed on a secondary market for private company shares. No public developer API or documentation was found on its site.
image: https://vupulse.com/marketing-static/favicons/apple-touch-icon-180x180.png
layout: provider
modified: '2026-12-24'
name: VuPulse
nav: Providers
network: true
overview: 'VuPulse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Marketing Technology, Post-Click Optimization, and Affiliate Marketing.


  VuPulse''s developer surface includes engineering blog and 4 more developer resources.'
plans:
- name: VuPulse Plans Pricing
  plan_count: 0
  slug: vupulse-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: VuPulse Rate Limits
  slug: vupulse-rate-limits
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VuPulse Domain Security
  slug: vupulse-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vupulse
tags:
- Company
- Advertising
- Marketing Technology
- Post-Click Optimization
- Affiliate Marketing
- AdTech
- Image Protection
website: https://vupulse.com/
---
