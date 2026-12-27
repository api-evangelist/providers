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
  type: Website
  url: https://onefootball.com
- group: operate
  title: ''
  type: Support
  url: https://onefootballsupport.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://static.onefootball.com/legal/terms-of-use/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://static.onefootball.com/legal/app-privacy-policy/en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Onefootball
- group: auth
  href: https://artifacts.apis.io/onefootball/security/onefootball-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onefootball-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/onefootball/well-known/onefootball-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onefootball-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/onefootball/terms/onefootball-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onefootball-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onefootball/privacy/onefootball-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onefootball-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onefootball/eligibility/onefootball-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onefootball-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onefootball/ai-preferences/onefootball-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onefootball-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onefootball/data-license/onefootball-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onefootball-data-license.yml
created: '2026-07-17'
description: Onefootball is a Berlin-based digital football (soccer) media platform that aggregates news, live scores, match coverage, video highlights, and streaming (OneFootball TV) for a global audience across iOS, Android, and the web. Backed by Earlybird and Union Square Ventures, the company partners with clubs, leagues, and publishers to distribute content and operates an official merchandise store and a Web3/club ecosystem. Onefootball does not publish a public developer API or partner developer portal; content ingestion for partners is handled via WordPress REST and private editorial integrations rather than an open, documented API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onefootball.png
layout: provider
modified: '2026-07-20'
name: Onefootball
nav: Providers
network: true
overview: 'Onefootball is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Football, Soccer, and Sports.


  Onefootball''s developer surface includes support and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onefootball/onefootball-2026-08-07T190316.png
security:
- kind: domain-security
  name: Onefootball Domain Security
  slug: onefootball-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onefootball
tags:
- Company
- Consumer
- Football
- Soccer
- Sports
- Media
- News
- Streaming
- Mobile
website: https://onefootball.com
---
