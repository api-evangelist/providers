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
  href: https://artifacts.apis.io/world-golf-tour/security/world-golf-tour-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/world-golf-tour-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/world-golf-tour/llms/world-golf-tour-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/world-golf-tour-llms.txt
- group: company
  title: Website
  type: Website
  url: https://www.wgt.com/
- group: company
  title: About
  type: About
  url: https://www.wgt.com/about/
- group: operate
  title: Support
  type: Support
  url: https://www.wgt.com/help/
- group: company
  title: Blog
  type: Blog
  url: https://www.wgt.com/news/
- group: company
  title: Careers
  type: Careers
  url: https://www.wgt.com/careers/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.wgt.com/terms/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.wgt.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/world-golf-tour/terms/world-golf-tour-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/world-golf-tour-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/world-golf-tour/privacy/world-golf-tour-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/world-golf-tour-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/world-golf-tour/eligibility/world-golf-tour-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/world-golf-tour-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/world-golf-tour/ai-preferences/world-golf-tour-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/world-golf-tour-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/world-golf-tour/data-license/world-golf-tour-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/world-golf-tour-data-license.yml
created: '2026-07-17'
description: World Golf Tour (WGT Golf), operated by World Golf Tour, LLC out of San Francisco, is a free-to-play online golf simulation launched in 2008 that recreates more than twenty real championship courses like Pebble Beach, St Andrews, and Bethpage Black using photorealistic imagery, played by over 15 million players on web, iOS, and Android, with virtual equipment from Callaway, Titleist, and TaylorMade and integrations with SkyTrak launch monitors. The company is a Battery Ventures portfolio company and publishes no public developer API surface.
image: https://securewgt-a.akamaihd.net/assets/community/images/wgt/wgt_logo_share.png
layout: provider
modified: '2026-07-21'
name: World Golf Tour
nav: Providers
network: true
overview: 'World Golf Tour is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Golf, Gaming, Sports, and Simulation.


  World Golf Tour''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/world-golf-tour/world-golf-tour-2026-09-02T170952.png
security:
- kind: domain-security
  name: World Golf Tour Domain Security
  slug: world-golf-tour-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: world-golf-tour
tags:
- Company
- Golf
- Gaming
- Sports
- Simulation
- Entertainment
- Mobile
website: https://www.wgt.com/
---
