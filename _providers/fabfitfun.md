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
    mcp_server: verified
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/fabfitfun/security/fabfitfun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabfitfun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fabfitfun.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.fabfitfun.com/#privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.fabfitfun.com/#terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.fabfitfun.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.fabfitfun.com/
- group: company
  title: ''
  type: Blog
  url: https://fabfitfun.com/magazine/
- group: commercial
  href: https://artifacts.apis.io/fabfitfun/terms/fabfitfun-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fabfitfun-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fabfitfun/privacy/fabfitfun-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fabfitfun-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fabfitfun/eligibility/fabfitfun-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fabfitfun-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fabfitfun/ai-preferences/fabfitfun-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fabfitfun-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fabfitfun/data-license/fabfitfun-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fabfitfun-data-license.yml
created: '2026-07-17'
description: FabFitFun is a members-only lifestyle subscription company that delivers curated seasonal boxes of full-size beauty, fashion, wellness, and home products from premium brands, plus a members' community, customization, and weekly flash-sale shopping. Founded in Los Angeles and backed by 500 Global, Bond Capital, and Kleiner Perkins, FabFitFun serves over one million members with seasonal boxes valued up to $350 for as low as $65 per season. The company operates a direct-to-consumer commerce website, a members' account and box-customization experience, a support/help center, and the FabFitFun Magazine content property. As of this profile FabFitFun publishes no public developer portal, API documentation, or API reference; this entry captures its public web and legal surface plus a probed domain-security posture, and remains a portfolio-sourced lead for further enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fabfitfun.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fabfitfun.com over HTTP.
  name: FabFitFun MCP Server
  slug: fabfitfun
modified: '2026-07-19'
name: FabFitFun
nav: Providers
network: true
overview: 'FabFitFun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Subscription, E-Commerce, Retail, and Consumer.


  FabFitFun''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 6.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fabfitfun/fabfitfun-2026-07-25T214105.png
security:
- kind: domain-security
  name: FabFitFun Domain Security
  slug: fabfitfun-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: fabfitfun
tags:
- Company
- Subscription
- E-Commerce
- Retail
- Consumer
- Beauty
- Lifestyle
- Direct to Consumer
website: https://fabfitfun.com
---
