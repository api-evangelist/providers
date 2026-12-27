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
  type: Website
  url: https://8sec.games
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/8sec
- group: company
  title: ''
  type: Twitter
  url: https://x.com/8sec_games
- group: auth
  href: https://artifacts.apis.io/8sec/security/8sec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/8sec-domain-security.yml
coverage:
  checked: '2026-08-17'
  detail: 8SEC closed in October 2025 after ten years and roughly 90 mobile games, and its own site is gone with it — 8sec.games now resolves to an OVHcloud "Site not installed" 404 behind a certificate issued to cluster103.hosting.ovh.net, so a verifying client cannot even complete the TLS handshake; only a leftover Netlify deploy of the marketing site still serves 8SEC content, and it answers every path with the same HTML homepage.
  evidence:
  - status: 404
    url: https://8sec.games/
  - status: 404
    url: https://8sec.games/.well-known/security.txt
  - status: 404
    url: https://8sec.games/openapi.json
  - status: 404
    url: https://8sec.teamtailor.com/
  - status: 200
    url: https://mobilegamer.biz/french-hybridcasual-studio-8sec-is-closing/
  reason: defunct
  state: none
created: '2026-07-17'
description: 8SEC was a hybrid-casual and hyper-casual mobile game studio based in Lyon, France, founded in 2015 and later opening a second office in Paris. Over a ten-year run it published more than 90 free-to-play mobile games for iOS and Android — Jump Race!, Turbo Taxi, Trivia.io, Untie! and Human Puzzle among them — collectively driving roughly 50 million downloads, and positioned itself as a full-stack studio spanning game design, development and publishing. UK publisher Kwalee invested EUR 1.5 million in January 2024 and took over publishing duties across the entire 8SEC catalogue. THE STUDIO IS NOW CLOSED — the shutdown was reported in October 2025, with all seven staff, including cofounders Louis Croquet and Louis Giraud, seeking new roles. The company's own site at 8sec.games is no longer deployed — the domain resolves to OVHcloud shared hosting serving a "Site not installed" 404 behind a certificate that does not cover the hostname — and the Teamtailor careers page returns 404.
  8SEC was surfaced into the API Evangelist network as a 500 Global portfolio lead; it never published a public developer API, SDK, machine-readable specification or documentation surface, and it no longer exists to publish one.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/8sec.png
layout: provider
modified: '2026-08-17'
name: 8sec
nav: Providers
network: true
overview: 8sec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Mobile Games, Game Studio, and Hyper-Casual.
random_paper: 11
score:
  band: minimal
  composite: 0.0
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 8sec Domain Security
  slug: 8sec-domain-security
  summary_line: no transport/DNS hardening detected
slug: 8sec
tags:
- Company
- Games
- Mobile Games
- Game Studio
- Hyper-Casual
- Hybrid-Casual
- Free-to-Play
- Gaming
- France
- Defunct
website: https://8sec.games
---
