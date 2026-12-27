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
  href: https://artifacts.apis.io/sidechat/security/sidechat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sidechat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sidechat.lol/
- group: operate
  title: ''
  type: Support
  url: https://yikyak.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sidechat.notion.site/Sidechat-Terms-of-Use-d2f718ddad2f403b85bba67078fbdf18
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sidechat.notion.site/Sidechat-Privacy-Policy-df1a4470e1984a74a38bc3dd7630245e
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/us/app/sidechat/id1591988276
created: '2026-07-17'
description: Sidechat is an anonymous, campus-based social networking app for college students, built by Flower Ave Inc in New York City and backed by Canaan Partners. Students verify with a school email to join their college's private, location- and campus-scoped community where they post text, images, and polls, vote, and chat anonymously in a Reddit-like feed. Sidechat launched in early 2022, acquired Yik Yak in 2023, and operates primarily as an iOS consumer app. It publishes no official public API, developer portal, SDK, or OpenAPI surface; this profile captures the company's public web presence and identity for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sidechat.png
layout: provider
modified: '2026-07-21'
name: Sidechat
nav: Providers
network: true
overview: 'Sidechat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Anonymous, Community, and Messaging.


  Sidechat''s developer surface includes support, signup flow, and 4 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.15
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sidechat/sidechat-2026-09-02T155404.png
security:
- kind: domain-security
  name: Sidechat Domain Security
  slug: sidechat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sidechat
tags:
- Company
- Social
- Anonymous
- Community
- Messaging
- Consumer
- Higher Education
- Mobile
website: https://sidechat.lol/
---
