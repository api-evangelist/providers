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
  type: Blog
  url: https://leoapp.com/blog/
- group: company
  title: ''
  type: Website
  url: https://leoapp.com
- group: auth
  href: https://artifacts.apis.io/mojilala/security/mojilala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mojilala-domain-security.yml
created: '2026-07-17'
description: MojiLala was a marketplace for stickers, GIFs, and emoji that offered a content API and mobile SDKs so developers could embed searchable sticker and animated-sticker packs into messaging and social apps. Backed by 500 Global, the team subsequently pivoted to LEO AR (leoapp.com), a consumer augmented reality application for creating, transforming, and sharing AR experiences. As of this profiling the original MojiLala developer surface at mojilala.com is offline (returns HTTP 403/530) and the active property, leoapp.com, is a single-page marketing/app site that publishes no public developer API, documentation, or well-known discovery endpoints. This profile is retained as a network lead; no live API artifacts were discoverable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mojilala.png
layout: provider
modified: '2026-10-06'
name: MojiLala
nav: Providers
network: true
overview: 'MojiLala is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stickers, GIFs, Emoji, and Content.


  MojiLala''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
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
screenshot: https://apis.io/screenshots/mojilala/mojilala-2026-08-07T184053.png
security:
- kind: domain-security
  name: MojiLala Domain Security
  slug: mojilala-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mojilala
tags:
- Company
- Stickers
- GIFs
- Emoji
- Content
- Augmented Reality
- Mobile
- Media
website: https://leoapp.com
---
