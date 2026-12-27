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
- group: other
  href: https://artifacts.apis.io/innovafeed/hosts/innovafeed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/innovafeed-hosts.yml
- group: other
  href: https://artifacts.apis.io/innovafeed/vendors/innovafeed-vendors.yml
  title: ''
  type: Vendors
  url: vendors/innovafeed-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://innovafeed.com/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://innovafeed.com/politique-de-confidentialite/
- group: auth
  href: https://artifacts.apis.io/innovafeed/security/innovafeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innovafeed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://innovafeed.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://innovafeed.com
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Innovafeed is a French AgTech company that produces sustainable insect‑based proteins and oils for animal and plant nutrition. Founded by engineers at the Génopole research centre, it operates production sites in France and the United States, partnering with major agro‑industry groups such as ADM and Cargill. The company aims to build a circular, low‑impact food system by turning the black soldier fly into high‑value feed ingredients, supporting the transition to more sustainable agriculture worldwide.
image: https://innovafeed.com/wp-content/uploads/2022/12/Human-logo-with-Innovafeed-team-4_3-©Innovafeed-2-scaled-1.jpg
layout: provider
modified: '2026-12-13'
name: Innovafeed
nav: Providers
network: true
overview: Innovafeed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AgTech, Insect Protein, Sustainable Food, and Circular Economy.
random_paper: 15
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.49
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Innovafeed Domain Security
  slug: innovafeed-domain-security
  summary_line: TLSv1.3 · HSTS
slug: innovafeed
tags:
- Company
- AgTech
- Insect Protein
- Sustainable Food
- Circular Economy
website: https://innovafeed.com
---
