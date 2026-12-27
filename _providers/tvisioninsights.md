---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  href: https://artifacts.apis.io/tvisioninsights/hosts/tvisioninsights-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tvisioninsights-hosts.yml
- group: build
  href: https://artifacts.apis.io/tvisioninsights/integrations/tvisioninsights-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tvisioninsights-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tvisioninsights/vendors/tvisioninsights-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tvisioninsights-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.tvisioninsights.com/login
- group: auth
  href: https://artifacts.apis.io/tvisioninsights/security/tvisioninsights-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tvisioninsights-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tvisioninsights.com/
- group: company
  title: ''
  type: About
  url: https://www.tvisioninsights.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.tvisioninsights.com/tvision-blog
- group: operate
  title: ''
  type: Support
  url: https://www.tvisioninsights.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tvisioninsights.com/tvision-privacy-policy-overview
- group: company
  title: ''
  type: Careers
  url: https://www.tvisioninsights.com/careers
- group: company
  title: ''
  type: Newsroom
  url: https://www.tvisioninsights.com/newsroom
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TVisionInsights
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/TVision-Insights
- group: other
  title: ''
  type: Venue
  url: https://equityzen.com/company/tvisioninsights
created: '2026-12-24'
description: TVision Insights (TVision) is a New York-based TV measurement company that uses computer-vision technology and an opt-in household panel to gather second-by-second, person-level data on how people actually watch linear TV and connected TV (CTV), including viewer attention, co-viewing and in-room presence. It offers attention analytics, an Ad Scoreboard, CTV campaign measurement and performance reports, audience activation, calibration data and data licensing for brands, agencies, networks and streaming services. In April 2026 TVision announced a definitive agreement to be acquired by Viant Technology Inc. (NASDAQ DSP). No public developer API is advertised on its site.
image: https://www.tvisioninsights.com/hs-fs/hubfs/TVision%20Brand%20Guidelines/TVision_logo_color_rgb_whiteText.png?width=1804&height=202&name=TVision_logo_color_rgb_whiteText.png
layout: provider
modified: '2026-12-24'
name: TVision Insights
nav: Providers
network: true
overview: 'TVision Insights is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, TV Measurement, Connected TV, Advertising, and Audience Analytics.


  TVision Insights'' developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: TVision Insights Plans Pricing
  plan_count: 0
  slug: tvisioninsights-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: TVision Insights Rate Limits
  slug: tvisioninsights-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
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
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TVision Insights Domain Security
  slug: tvisioninsights-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tvisioninsights
tags:
- Company
- TV Measurement
- Connected TV
- Advertising
- Audience Analytics
- Attention Metrics
- Computer Vision
- Media Data
website: https://www.tvisioninsights.com/
---
