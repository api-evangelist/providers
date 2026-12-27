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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fubo.tv/news/feed/
- group: company
  title: ''
  type: Website
  url: https://www.fubo.tv/
- group: start
  title: ''
  type: SignUp
  url: https://www.fubo.tv/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fubo.tv/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.fubo.tv/hc
- group: company
  title: ''
  type: Blog
  url: https://www.fubo.tv/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fubo.tv/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fubo.tv/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://legal.fubo.tv/
- group: company
  title: ''
  type: Careers
  url: https://careers.fubo.tv/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.fubo.tv/
- group: auth
  href: https://artifacts.apis.io/fubotv/security/fubotv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fubotv-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fubotv/terms/fubotv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fubotv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fubotv/eligibility/fubotv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fubotv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fubotv/ai-preferences/fubotv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fubotv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fubotv/data-license/fubotv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fubotv-data-license.yml
created: '2026-07-17'
description: Fubo (fuboTV) is a live TV streaming service focused on sports, offering more than 100 live channels covering the NFL, NBA, MLB, soccer, Formula 1, NASCAR and major broadcast networks (ABC, NBC, CBS, FOX), alongside news, entertainment and on-demand content. The service includes cloud DVR, multi-device streaming and no-commitment monthly plans. fuboTV was surfaced as a portfolio company of dcm-ventures and northzone and added to the API Evangelist network. It is a direct-to-consumer streaming brand and does not publish a public developer API program; this profile captures its public web, legal, security and identity surface.
image: https://assets-imgx.fubo.tv/favicons/favicon-32x32.png
layout: provider
modified: '2026-10-06'
name: fuboTV
nav: Providers
network: true
overview: 'fuboTV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Streaming, Live TV, and Sports.


  fuboTV''s developer surface includes signup flow, pricing, engineering blog, legal docs, and 12 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fubotv/fubotv-2026-07-25T215248.png
security:
- kind: domain-security
  name: fuboTV Domain Security
  slug: fubotv-domain-security
  summary_line: TLSv1.2 · DMARC
slug: fubotv
tags:
- Company
- Consumer
- Streaming
- Live TV
- Sports
- Media
- Entertainment
- OTT
- Video
website: https://www.fubo.tv/
---
