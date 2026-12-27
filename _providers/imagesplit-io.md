---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server with read-only planners for image splits, Instagram grids and carousels, TikTok banners and tiled posters. Callers supply image dimensions or finished print sizes, ne
  name: ImageSplit Layout Planner MCP
  slug: imagesplit-layout-planner-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/imagesplit-io/plans/imagesplit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imagesplit-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/imagesplit-io/changelog/imagesplit-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/imagesplit-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/imagesplit-io/conventions/imagesplit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/imagesplit-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/imagesplit-io/llms/imagesplit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imagesplit-io-llms.txt
- group: other
  href: https://artifacts.apis.io/imagesplit-io/hosts/imagesplit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/imagesplit-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/imagesplit-io/vendors/imagesplit-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/imagesplit-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/imagesplit-io/security/imagesplit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imagesplit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imagesplit.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imagesplit.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imagesplit.io/terms/
- group: commercial
  title: ''
  type: Pricing
  url: https://imagesplit.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://imagesplit.io/contact/
- group: company
  title: ''
  type: About
  url: https://imagesplit.io/about/
created: '2026-12-25'
description: ImageSplit (imagesplit.io) is a browser-based image tool that turns one image into equal or fixed-size tiles, separate Instagram grid or TikTok profile posts, Instagram carousel slides, or a multi-page printable PDF poster, processing the original on the user's device with no account. It publishes an anonymous remote MCP server, ImageSplit Layout Planner, whose read-only planners compute tile bounds, social crops, posting order and poster sheet counts from dimensions alone.
image: https://imagesplit.io/og-split.jpg?v=tide-4
layout: provider
mcp_servers:
- description: Official remote MCP server from ImageSplit. Five read-only planners compute image-split tile bounds, Instagram grid and carousel crops, TikTok banner crops and tiled poster sheet counts from dimension
  name: ImageSplit Layout Planner
  slug: io-imagesplit-poster-planner
modified: '2026-12-25'
name: ImageSplit
nav: Providers
network: true
overview: 'ImageSplit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Image, Image Processing, Social Media, and Printing.


  ImageSplit''s developer surface includes changelog, pricing, support, and 10 more developer resources.'
plans:
- name: ImageSplit Plans Pricing
  plan_count: 2
  slug: imagesplit-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: ImageSplit Rate Limits
  slug: imagesplit-io-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ImageSplit Domain Security
  slug: imagesplit-io-domain-security
  summary_line: TLSv1.3
slug: imagesplit-io
tags:
- Company
- Image
- Image Processing
- Social Media
- Printing
- MCP
- Design Tools
website: https://imagesplit.io/
---
