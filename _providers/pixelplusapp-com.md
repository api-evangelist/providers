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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Pixel+ AI-powered photo and video editing platform. Documentation is at https://pixelplusapp.com/en/. No public machine-readable contract discovered.
  name: Pixel+ API
  slug: pixel-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pixelplusapp-com/llms/pixelplusapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixelplusapp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pixelplusapp-com/well-known/pixelplusapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixelplusapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pixelplusapp-com/hosts/pixelplusapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixelplusapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixelplusapp-com/vendors/pixelplusapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixelplusapp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pixelplusapp-com/security/pixelplusapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixelplusapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixelplusapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pixelplusapp.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixelplusapp.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixelplusapp.com/en/terms
- group: company
  title: ''
  type: Blog
  url: https://pixelplusapp.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://pixelplusapp.com/en/support
coverage:
  checked: '2026-11-21'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found despite probing known endpoints.
  evidence:
  - status: 404
    url: https://api.pixelplusapp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pixel+ is an AI-powered photo and video editing platform offering tools such as AI video creation, photo enhancement, colorization, background removal, and more. It provides a web app and iOS app that let users transform images and videos with professional results in seconds, targeting creators, marketers, and everyday users seeking quick visual content improvements. The service emphasizes privacy, with no sign‑up required for many tools, and offers a range of free features alongside premium options.
image: https://pixelplusapp.com/images/og-image.png
layout: provider
modified: '2026-11-21'
name: Pixel+
nav: Providers
network: true
overview: 'Pixel+ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Photo Editing, Video Editing, Mobile App, and Creator Tools.


  Pixel+''s developer surface includes documentation, engineering blog, support, and 8 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 13.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pixel+ Domain Security
  slug: pixelplusapp-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pixelplusapp-com
tags:
- Artificial Intelligence
- Photo Editing
- Video Editing
- Mobile App
- Creator Tools
website: https://pixelplusapp.com/
---
