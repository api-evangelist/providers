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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API endpoint discovered at shop.ballislife.com, but ownership could not be verified as belonging to Ballislife.
  name: Ballislife API
  slug: ballislife-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://ballislife.com/feed/
- group: agent
  href: https://artifacts.apis.io/ballislife/llms/ballislife-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ballislife-llms.txt
- group: agent
  href: https://artifacts.apis.io/ballislife/well-known/ballislife-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ballislife-well-known.yml
- group: other
  href: https://artifacts.apis.io/ballislife/hosts/ballislife-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ballislife-hosts.yml
- group: other
  href: https://artifacts.apis.io/ballislife/vendors/ballislife-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ballislife-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ballislife.com/tos/
- group: start
  title: ''
  type: SignUp
  url: https://ballislife.com/betting/bonus/sign-up/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ballislife.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://ballislife.com/price-upsets-17-hs-team-in-the-country-sierra-canyon/
- group: company
  title: ''
  type: Newsroom
  url: https://ballislife.com/news/
- group: auth
  href: https://artifacts.apis.io/ballislife/security/ballislife-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ballislife-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ballislife.com/
- group: commercial
  href: https://artifacts.apis.io/ballislife/terms/ballislife-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ballislife-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ballislife/privacy/ballislife-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ballislife-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ballislife/eligibility/ballislife-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ballislife-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ballislife/data-license/ballislife-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ballislife-data-license.yml
created: '2026-09-27'
description: Ballislife.com is a basketball media platform offering news, highlights, player profiles, and community content for fans. It serves as a one‑stop shop for everything basketball, featuring articles, videos, and interactive features that engage the basketball community.
image: https://dsz7vodgjx60a.cloudfront.net/wp-content/uploads/2024/04/01095139/post-placeholder.jpg
layout: provider
modified: '2026-10-06'
name: Ballislife
nav: Providers
network: true
overview: 'Ballislife is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Media, Basketball, and Community.


  Ballislife''s developer surface includes signup flow, pricing, and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ballislife/ballislife-2026-10-11T101503.png
security:
- kind: domain-security
  name: Ballislife Domain Security
  slug: ballislife-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ballislife
tags:
- Company
- Sports
- Media
- Basketball
- Community
website: https://ballislife.com/
---
