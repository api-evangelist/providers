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
api_count: 1
apis:
- description: Oda Studio offers audiovisual production services and digital memory creation; see the Services page for details.
  name: Oda Studio API
  slug: oda-studio-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/oda-studio/hosts/oda-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oda-studio-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://odastudio.co/blog/
- group: auth
  href: https://artifacts.apis.io/oda-studio/security/oda-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oda-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odastudio.co/
- group: docs
  title: ''
  type: Documentation
  url: https://odastudio.co/servicios/
- group: operate
  title: ''
  type: Contact
  url: https://odastudio.co/contacto/
coverage:
  checked: '2026-12-17'
  detail: The provider's documentation pages are static HTML without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://odastudio.co/servicios/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Oda Studio is a Spanish audiovisual production studio offering digital memory creation services for projects. The company focuses on creating digital media, video production, and creative content for clients, positioning itself as a partner for audiovisual storytelling and digital project development.
layout: provider
modified: '2026-12-17'
name: Oda Studio
nav: Providers
network: true
overview: 'Oda Studio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Audio Visual, Production, Digital Media, Spain, and Creative.


  Oda Studio''s developer surface includes engineering blog, documentation, and 4 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 7.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.63
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oda Studio Domain Security
  slug: oda-studio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oda-studio
tags:
- Audio Visual
- Production
- Digital Media
- Spain
- Creative
website: https://odastudio.co/
---
