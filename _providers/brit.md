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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.brit.co/press/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.brit.co/feeds/feed.rss
- group: company
  title: ''
  type: Website
  url: https://brit.co
- group: company
  title: ''
  type: About
  url: https://www.brit.co/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brit.co/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brit.co/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.brit.co/contact/
- group: start
  title: ''
  type: SignUp
  url: https://www.brit.co/login/
- group: auth
  href: https://artifacts.apis.io/brit/security/brit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/brit/well-known/brit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brit-well-known.yml
- group: company
  title: ''
  type: Blog
  url: https://www.brit.co
- group: agent
  href: https://artifacts.apis.io/brit/llms/brit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brit-llms.txt
- group: commercial
  href: https://artifacts.apis.io/brit/terms/brit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brit/privacy/brit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brit/eligibility/brit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brit/ai-preferences/brit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brit/data-license/brit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brit-data-license.yml
created: '2026-07-17'
description: Brit + Co is a lifestyle and entertainment media platform founded by Brit Morin that publishes content and creative education for a primarily women audience. It covers self-care, food, home and DIY, travel, relationships, celebrity and entertainment news, horoscopes, shopping guides, and games, and operates a learning platform (learn.brit.co) offering more than one hundred creative online classes. The company was surfaced as a portfolio company of Slow Ventures. It is a consumer media and e-learning brand and does not currently publish a public developer API, developer portal, or machine-readable API artifacts; this profile captures its public web identity and domain-security posture.
image: https://www.brit.co/favicon.ico
layout: provider
modified: '2026-10-06'
name: Brit + Co
nav: Providers
network: true
overview: 'Brit + Co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Lifestyle, Entertainment, and Content.


  Brit + Co''s developer surface includes engineering blog, support, signup flow, and 14 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.6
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
screenshot: https://apis.io/screenshots/brit/brit-2026-10-11T183623.png
security:
- kind: domain-security
  name: Brit + Co Domain Security
  slug: brit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brit
tags:
- Company
- Media
- Lifestyle
- Entertainment
- Content
- E-Learning
- Online Classes
- DIY
- Consumer
website: https://brit.co
---
