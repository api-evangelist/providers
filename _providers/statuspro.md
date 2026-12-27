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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/statuspro/security/statuspro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statuspro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.status.pro
- group: company
  title: ''
  type: About
  url: https://www.status.pro/about
- group: company
  title: ''
  type: Blog
  url: https://www.status.pro/blog
- group: operate
  title: ''
  type: Support
  url: http://support.status.pro/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.status.pro/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.status.pro/pages/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meta.com/experiences/nfl-pro-era/4193975210678121/
created: '2026-07-17'
description: 'StatusPRO is a sports technology and gaming company founded by former professional athletes, building extended reality (XR) products that pair competitive training tools for elite athletes with immersive gaming experiences for consumers. Its flagship product, NFL PRO ERA, is an officially NFL- and NFLPA-licensed virtual reality football game for Meta Quest headsets, and its StatusPRO Visualizer powers immersive broadcast perspectives used by ESPN on NFL Live. The company operates a live-services consumer game rather than a developer platform: it publishes no public API, developer portal, or API documentation. This profile is maintained in the API Evangelist network as a company record; it carries no API surface at this time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/statuspro.png
layout: provider
modified: '2026-07-21'
name: StatusPRO
nav: Providers
network: true
overview: 'StatusPRO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Sports, Gaming, and Virtual Reality.


  StatusPRO''s developer surface includes engineering blog, support, pricing, and 5 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/statuspro/statuspro-2026-09-02T160859.png
security:
- kind: domain-security
  name: StatusPRO Domain Security
  slug: statuspro-domain-security
  summary_line: no transport/DNS hardening detected
slug: statuspro
tags:
- Company
- Consumer
- Sports
- Gaming
- Virtual Reality
- Extended Reality
- NFL
- Sports Technology
website: https://www.status.pro
---
