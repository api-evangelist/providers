---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/setlist-id/plans/setlist-id-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/setlist-id-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/setlist-id/llms/setlist-id-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/setlist-id-llms.txt
- group: other
  href: https://artifacts.apis.io/setlist-id/hosts/setlist-id-hosts.yml
  title: ''
  type: Hosts
  url: hosts/setlist-id-hosts.yml
- group: other
  href: https://artifacts.apis.io/setlist-id/vendors/setlist-id-vendors.yml
  title: ''
  type: Vendors
  url: vendors/setlist-id-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.setlist.id/login
- group: auth
  href: https://artifacts.apis.io/setlist-id/security/setlist-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/setlist-id-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://setlist.id/
- group: docs
  title: ''
  type: Documentation
  url: https://setlist.id/about
- group: docs
  title: ''
  type: APIReference
  url: https://setlist.id/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://setlist.id/pricing
- group: operate
  title: ''
  type: Support
  url: https://setlist.id/contact
- group: company
  title: ''
  type: Blog
  url: https://setlist.id/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://setlist.id/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://setlist.id/terms
coverage:
  checked: '2026-11-24'
  detail: The provider's documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://setlist.id/faq
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Setlist.ID is a platform that lets DJs and music enthusiasts upload a DJ mix and receive a detailed tracklist, including BPM, key, and links to the original songs across major streaming services. Built by a DJ to study other DJs’ sets, it supports YouTube, SoundCloud, Mixcloud, Instagram, TikTok and more, recognizing over 150 million songs. Users can explore track details, compare mixes, and integrate with their own playlists, making it a valuable tool for music discovery and set analysis.
image: https://setlist.id/og-image.png
layout: provider
modified: '2026-11-24'
name: Setlist.ID
nav: Providers
network: true
overview: 'Setlist.ID is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music, DJ, Audio Analysis, Tracklist, and Streaming.


  Setlist.ID''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 9 more developer resources.'
plans:
- name: Setlist.ID Plans Pricing
  plan_count: 3
  slug: setlist-id-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 23.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Setlist.ID Domain Security
  slug: setlist-id-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: setlist-id
tags:
- Music
- DJ
- Audio Analysis
- Tracklist
- Streaming
website: https://setlist.id/
---
