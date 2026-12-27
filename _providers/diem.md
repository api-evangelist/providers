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
- group: auth
  href: https://artifacts.apis.io/diem/security/diem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askdiem.com/
- group: company
  title: ''
  type: Blog
  url: https://diemnewsletter.substack.com/
- group: operate
  title: ''
  type: Support
  url: https://www.askdiem.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.askdiem.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.askdiem.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/diem/terms/diem-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diem-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/diem/privacy/diem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/diem-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/diem/eligibility/diem-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/diem-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/diem/ai-preferences/diem-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/diem-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/diem/data-license/diem-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/diem-data-license.yml
created: '2026-07-17'
description: Diem is a consumer social search engine, delivered as an iOS and Android app, that surfaces community-driven answers to questions people are often reluctant to ask elsewhere - positioning itself as "a search engine that feels like you're asking questions in a girl's bathroom at 1am." The Diem experience centers on a women-focused community, a Gems rewards program redeemable for products and features, a weekly newsletter, a merch shop, and companion products such as the Twin Flame astrology-compatibility app. Diem is backed by a16z, Ribbit Capital, and Techstars. It is a consumer application with no public API, developer portal, SDKs, or documentation surface at this time; this profile captures its public web identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/diem.png
layout: provider
modified: '2026-07-18'
name: Diem
nav: Providers
network: true
overview: 'Diem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Search, Community, and Consumer.


  Diem''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 15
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
    artifact_dirs: 9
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
screenshot: https://apis.io/screenshots/diem/diem-2026-07-25T211948.png
security:
- kind: domain-security
  name: Diem Domain Security
  slug: diem-domain-security
  summary_line: TLSv1.3 · HSTS
slug: diem
tags:
- Company
- Social
- Search
- Community
- Consumer
- Mobile App
- Women
website: https://askdiem.com/
---
