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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/level-frames/security/level-frames-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/level-frames-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/level-frames/llms/level-frames-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/level-frames-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.levelframes.com/
- group: company
  title: ''
  type: Blog
  url: https://www.levelframes.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.levelframes.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.levelframes.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.levelframes.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.levelframes.com/join
- group: start
  title: ''
  type: Login
  url: https://www.levelframes.com/magic_links/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.levelframes.com/placing-an-order/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.levelframes.com/level-accounts/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/level-frames/terms/level-frames-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/level-frames-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/level-frames/privacy/level-frames-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/level-frames-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/level-frames/eligibility/level-frames-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/level-frames-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/level-frames/ai-preferences/level-frames-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/level-frames-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/level-frames/data-license/level-frames-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/level-frames-data-license.yml
created: '2026-07-17'
description: Level Frames is a New York City based online custom framing company founded in 2014 by Josh Hubball and Damian Sowers and backed by Y Combinator (Winter 2015). The company lets customers design and order handcrafted, made-to-order picture frames from home, either by uploading a digital photo for printing and framing or by shipping in physical artwork, posters and prints. Its catalog covers custom frames, framed canvas prints, framed vinyl records, collage frames, gallery walls, personalized framed photos, and framed chalkboards, whiteboards and corkboards, alongside at-home and in-studio framing services. Level Frames operates a direct-to-consumer web storefront and publishes no public developer program, API, or SDK surface as of this profile.
image: https://d29mtkonxnc5fw.cloudfront.net/site_assets/level-twitter-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.levelframes.com over HTTP.
  name: Level Frames MCP Server
  slug: level-frames
modified: '2026-07-19'
name: Level Frames
nav: Providers
network: true
overview: 'Level Frames is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Custom Framing, Art, Photo Printing, and Home Decor.


  Level Frames'' developer surface includes engineering blog, support, pricing, signup flow, and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.63
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 16.6
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/level-frames/level-frames-2026-07-25T224943.png
security:
- kind: domain-security
  name: Level Frames Domain Security
  slug: level-frames-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: level-frames
tags:
- Company
- Custom Framing
- Art
- Photo Printing
- Home Decor
- E-Commerce
- Consumer
- Direct to Consumer
- Y Combinator
website: https://www.levelframes.com/
---
