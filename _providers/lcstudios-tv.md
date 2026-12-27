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
    agent_card: conformant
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lcstudios-tv/llms/lcstudios-tv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lcstudios-tv-llms.txt
- group: agent
  href: https://artifacts.apis.io/lcstudios-tv/well-known/lcstudios-tv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lcstudios-tv-well-known.yml
- group: other
  href: https://artifacts.apis.io/lcstudios-tv/hosts/lcstudios-tv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lcstudios-tv-hosts.yml
- group: other
  href: https://artifacts.apis.io/lcstudios-tv/vendors/lcstudios-tv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lcstudios-tv-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://lcstudios.tv/blog
- group: auth
  href: https://artifacts.apis.io/lcstudios-tv/security/lcstudios-tv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lcstudios-tv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lcstudios.tv
- group: docs
  title: ''
  type: Documentation
  url: https://lcstudios.tv/focus-gateway
- group: other
  title: ''
  type: AgentCard
  url: https://lcstudios.tv/.well-known/agent-card.json
- group: other
  title: ''
  type: A2A
  url: https://lcstudios.tv/a2a
- group: agent
  title: ''
  type: MCP
  url: https://lcstudios.tv/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lcstudios.tv/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lcstudios.tv/terms-of-use
coverage:
  checked: '2026-12-13'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://lcstudios.tv/focus-gateway
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: LC StudioS is a video production company based in Clermont, Florida, offering AI‑assisted video creation through its FOCUS Gateway. Founded in 2012, the firm serves government, universities, businesses, events and nonprofits, providing services such as promotional videos, documentaries, corporate videos, social media content, and PSA production. Starting prices begin at $2,500, with typical project timelines of 2–6 weeks and two rounds of revisions included. The company emphasizes in‑house planning, filming, editing, and a private client‑review portal for feedback.
image: https://lcstudios.tv/airo-assets/images/pages/home/lobby-reel-poster
layout: provider
modified: '2026-12-13'
name: LC StudioS
nav: Providers
network: true
overview: 'LC StudioS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video Production, Brand Films, Documentary Filmmaking, Corporate Video, and Event Coverage.


  LC StudioS''s developer surface includes engineering blog, documentation, and 11 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 18.4
      score: 10.2
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LC StudioS Domain Security
  slug: lcstudios-tv-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lcstudios-tv
tags:
- Video Production
- Brand Films
- Documentary Filmmaking
- Corporate Video
- Event Coverage
- Government
- Universities
website: https://lcstudios.tv
---
