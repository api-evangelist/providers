---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: company
  title: ''
  type: SuccessorWebsite
  url: https://legora.com
- group: other
  title: ''
  type: RebrandAnnouncement
  url: https://legora.com/newsroom/leya-is-now-legora
- group: operate
  title: ''
  type: PressRelease
  url: https://www.businesswire.com/news/home/20250219690496/en/Top-Legal-AI-Platform-Leya-Rebrands-as-Legora-Unveils-Agentic-Research-and-Product-Upgrades
- group: company
  title: ''
  type: Blog
  url: https://legora.com/blog
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/leya
- group: other
  title: ''
  type: ArtificialLawyer
  url: https://www.artificiallawyer.com/2025/02/19/legal-genai-pioneer-leya-rebrands-to-legora/
- group: other
  title: ''
  type: Law360Coverage
  url: https://www.law360.com/pulse/articles/2299883/swedish-legal-ai-co-leya-rebrands-to-legora
- group: other
  title: ''
  type: SuccessorProfile
  url: https://raw.githubusercontent.com/api-evangelist/legora/refs/heads/main/apis.yml
created: '2026-05-24'
description: Leya was a Stockholm-based legal AI startup founded in 2023 by Max Junestrand (CEO) and Sigge Labor, building an AI-powered workspace for law firms and legal professionals that automated repetitive document review, drafting, and legal research tasks across public sources and a firm's own private data. The company went through Y Combinator (Winter 2024 batch), partnered with leading Nordic firms such as Mannheimer Swartling beginning May 2023, raised a $10.5M seed (May 2024) and a $25M Series A (July 2024), and was named one of Stockholm's hottest startups by WIRED in 2024. Leya offered a collaborative legal AI workspace with tabular review (large-scale parallel document analysis) and was rolled out to 200+ law firms across 15+ countries under the Leya brand. On 19 February 2025 the company fully rebranded to Legora, retaining the same founders, Stockholm headquarters, and product, while expanding with agentic research tools and a Microsoft Word add-in. The Leya brand and product
  line have been entirely absorbed into Legora; there is no separate ongoing Leya product, no public developer API, no SDK, and no GitHub presence under the Leya name. This entry preserves the Leya identity for historical reference; see the legora entry for the ongoing company profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leya.png
layout: provider
modified: '2026-05-24'
name: Leya
nav: Providers
network: true
overview: 'Leya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal AI, Legal Tech, Law Firms, Document Review, and Legal Research.


  Leya''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.6
  coverage:
    artifact_dirs: 2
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leya/leya-2026-06-20T184446.png
slug: leya
tags:
- Legal AI
- Legal Tech
- Law Firms
- Document Review
- Legal Research
- Contract Analysis
- Generative AI
- AI Workspace
- Stockholm
- Y Combinator
- Rebranded
---
