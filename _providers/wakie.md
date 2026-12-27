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
  href: https://artifacts.apis.io/wakie/hosts/wakie-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wakie-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wakie/security/wakie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wakie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wakie.com/
- group: company
  title: ''
  type: Blog
  url: https://wakie.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://wakie.com/docs/faq_en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wakie.com/docs/terms_en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wakie.com/docs/privacy_en
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://wakie.com/docs/privacy_en
- group: other
  title: ''
  type: NoticeAndAction
  url: https://wakie.com/docs/terms_en
coverage:
  checked: '2026-12-24'
  detail: Wakie, Inc. ships only a consumer iOS/Android voice-chat app; wakie.com carries a marketing site, blog, FAQ, terms, privacy policy and law enforcement guide, its sitemap lists no developer pages, /developers, /api and /llms.txt return 404, and api.wakie.com does not answer.
  evidence:
  - status: 200
    url: https://wakie.com/
  - status: 200
    url: https://wakie.com/sitemap.xml
  - status: 404
    url: https://wakie.com/developers
  - status: 404
    url: https://wakie.com/api
  - status: 404
    url: https://wakie.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Wakie, Inc. (Wilmington, Delaware; Y Combinator-backed) makes Wakie, a consumer voice chat app and global community for iOS and Android where people browse profiles and ratings, send a "Let's talk" request and hold voice conversations with strangers, join topic-based voice and text Voice Clubs, and use a wake-up call feature. Wakie runs no public API or developer program; its web presence is a marketing site, blog, FAQ, terms, privacy policy and a law enforcement guide.
image: https://wakie.com/images/tild3261-3465-4031-b265-646338653331__8_icon.png
layout: provider
modified: '2026-12-24'
name: Wakie
nav: Providers
network: true
overview: 'Wakie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice Chat, Social Network, Consumer App, and Mobile App.


  Wakie''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Wakie Plans Pricing
  plan_count: 0
  slug: wakie-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Wakie Rate Limits
  slug: wakie-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wakie Domain Security
  slug: wakie-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wakie
tags:
- Company
- Voice Chat
- Social Network
- Consumer App
- Mobile App
- Community
website: https://wakie.com/
---
