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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SongGPT provides AI-powered song generation bots accessible via a web interface. Users can select or build bots, edit lyrics, and hear songs sung.
  name: SongGPT API
  slug: songgpt-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/songgpt-net/plans/songgpt-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/songgpt-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/songgpt-net/llms/songgpt-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/songgpt-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/songgpt-net/well-known/songgpt-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/songgpt-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/songgpt-net/hosts/songgpt-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/songgpt-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/songgpt-net/vendors/songgpt-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/songgpt-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/songgpt-net/security/songgpt-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/songgpt-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://songgpt.net
- group: docs
  title: ''
  type: Documentation
  url: https://songgpt.net/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://songgpt.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://songgpt.net/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://songgpt.net/support
- group: commercial
  title: ''
  type: Pricing
  url: https://songgpt.net/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://songgpt.net/create
coverage:
  detail: No OpenAPI or other machine‑readable contract found; only HTML docs are available.
  evidence:
  - status: 404
    url: https://songgpt.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: SongGPT.net offers AI-powered song generation bots that turn a single line of text into a sung song in various styles and languages. Users can select from pre‑built house bots or create custom bots, edit lyrics for free, and hear the result sung using models like Gemini and ElevenLabs. The service provides multi‑language support, customizable genres, tempos, and vocal styles, with free usage limits and paid credits for extended features. It operates independently of OpenAI and includes tools for batch processing, sharing via private links, and a studio plan for collaborative use.
image: https://songgpt.net/og.jpg
layout: provider
modified: '2026-12-23'
name: songgpt.net
nav: Providers
network: true
overview: 'songgpt.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Music, Lyrics, and Generation.


  songgpt.net''s developer surface includes documentation, support, pricing, getting-started guide, and 9 more developer resources.'
plans:
- name: songgpt.net Plans Pricing
  plan_count: 6
  slug: songgpt-net-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: songgpt.net Domain Security
  slug: songgpt-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: songgpt-net
tags:
- Company
- Artificial Intelligence
- Music
- Lyrics
- Generation
website: https://songgpt.net
---
