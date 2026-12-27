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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.merchbar.com/blog
- group: auth
  href: https://artifacts.apis.io/merchbar/security/merchbar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merchbar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.merchbar.com
- group: start
  title: ''
  type: SignUp
  url: https://www.merchbar.com/account
- group: operate
  title: Help Center
  type: Support
  url: https://help.merchbar.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.merchbar.com/hc/en-us/articles/360044115794-Terms-of-Service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.merchbar.com/hc/en-us/articles/360050247133-Privacy-Policy
- group: commercial
  href: https://artifacts.apis.io/merchbar/terms/merchbar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/merchbar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/merchbar/privacy/merchbar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/merchbar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/merchbar/eligibility/merchbar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/merchbar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/merchbar/ai-preferences/merchbar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/merchbar-ai-preferences.yml
created: '2026-07-17'
description: Merchbar, Inc. is the official merchandise retailer for top musicians, selling vinyl records, CDs, t-shirts, hoodies, posters, and other band merchandise across thousands of artist storefronts at merchbar.com. It runs a consumer shopping experience alongside a "Merchbar for Artists" program and official merchandise integrations with YouTube and Spotify. Merchbar is a portfolio company of Bullpen Capital. As of this enrichment pass Merchbar publishes no public API, developer program, SDKs, or technical documentation — no developer/api/docs subdomain resolves and there is no /.well-known/security.txt — so this profile captures only its public web presence and probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/merchbar.png
layout: provider
modified: '2026-10-06'
name: Merchbar
nav: Providers
network: true
overview: 'Merchbar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Merchandise, E-Commerce, and Retail.


  Merchbar''s developer surface includes engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.5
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
screenshot: https://apis.io/screenshots/merchbar/merchbar-2026-08-07T172553.png
security:
- kind: domain-security
  name: Merchbar Domain Security
  slug: merchbar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: merchbar
tags:
- Company
- Music
- Merchandise
- E-Commerce
- Retail
- Vinyl
- Consumer
website: https://www.merchbar.com
---
