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
- group: other
  href: https://artifacts.apis.io/omg-digital/hosts/omg-digital-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/omg-digital-hosts.yml
- group: other
  href: https://artifacts.apis.io/omg-digital/vendors/omg-digital-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/omg-digital-vendors.yml
- group: auth
  href: https://artifacts.apis.io/omg-digital/security/omg-digital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omg-digital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omgvoice.com/
- group: company
  title: ''
  type: About
  url: https://omgvoice.com/about/
- group: operate
  title: ''
  type: Support
  url: https://omgvoice.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omgvoice.com/privacy-policy/
- group: company
  title: ''
  type: BlogRSS
  url: https://omgvoice.com/feed/
coverage:
  checked: '2026-12-23'
  detail: 'OMG Digital is a content publisher: its OMGVoice site serves only the default WordPress REST index (wp/v2, Elementor, RankMath plugin namespaces) and an RSS feed, no developer docs or API of its own, and the corporate site omgdigitalinc.com answers Cloudflare 521.'
  evidence:
  - status: 521
    url: https://omgdigitalinc.com/
  - status: 200
    url: https://omgvoice.com/
  - status: 200
    url: https://omgvoice.com/about/
  - status: 200
    url: https://omgvoice.com/wp-json/
  - status: 404
    url: https://omgvoice.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: OMG Digital Inc. is a Ghana-based digital media company (Y Combinator Summer 2016) that publishes entertainment, lifestyle and social news for African millennials, chiefly through its OMGVoice brand covering Ghana, Kenya and Nigeria, and earns revenue from digital marketing and sponsored content. It runs no public developer program; its only machine surface is the stock WordPress REST discovery document and RSS feed of its publishing site, and the corporate domain omgdigitalinc.com returned a Cloudflare 521 (origin down) when checked.
layout: provider
modified: '2026-12-23'
name: OMG Digital
nav: Providers
network: true
overview: 'OMG Digital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Publishing, Content, and Africa.


  OMG Digital''s developer surface includes support and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 7.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.39
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OMG Digital Domain Security
  slug: omg-digital-domain-security
  summary_line: TLSv1.3
slug: omg-digital
tags:
- Company
- Media
- Publishing
- Content
- Africa
- Ghana
- News
website: https://omgvoice.com/
---
