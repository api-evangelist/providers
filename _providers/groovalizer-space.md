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
- group: agent
  href: https://artifacts.apis.io/groovalizer-space/llms/groovalizer-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groovalizer-space-llms.txt
- group: agent
  href: https://artifacts.apis.io/groovalizer-space/well-known/groovalizer-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groovalizer-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/groovalizer-space/hosts/groovalizer-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groovalizer-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/groovalizer-space/vendors/groovalizer-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groovalizer-space-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://groovalizer.space/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groovalizer.space/privacy
- group: auth
  href: https://artifacts.apis.io/groovalizer-space/security/groovalizer-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groovalizer-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groovalizer.space/
- group: commercial
  title: ''
  type: Pricing
  url: https://groovalizer.space/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://groovalizer.space/sign-up
- group: other
  title: ''
  type: SignIn
  url: https://groovalizer.space/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://groovalizer.space/studio
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after probing known hosts.
  evidence:
  - status: 404
    url: https://api.groovalizer.space/openapi.json
  - status: 404
    url: https://groovalizer.space/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Groovalizer provides an audio-reactive video generator that transforms any song into dynamic visual content for platforms like TikTok, YouTube, Instagram, and Shorts. Users can create videos in-browser with over 2,100 customizable looks, free to try without sign‑up, and export at 720p resolution. The service focuses on music visualisation, offering a quick, no‑code way to produce engaging video clips for social media sharing.
image: https://groovalizer.space/og-image.jpg
layout: provider
modified: '2026-11-10'
name: Groovalizer
nav: Providers
network: true
overview: 'Groovalizer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Video, Music, Visualizer, and Social Media.


  Groovalizer''s developer surface includes pricing, signup flow, getting-started guide, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groovalizer-space/groovalizer-space-2026-12-08T213357.png
security:
- kind: domain-security
  name: Groovalizer Domain Security
  slug: groovalizer-space-domain-security
  summary_line: TLSv1.3 · HSTS
slug: groovalizer-space
tags:
- Audio
- Video
- Music
- Visualizer
- Social Media
website: https://groovalizer.space/
---
