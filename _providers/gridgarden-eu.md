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
api_count: 1
apis:
- description: Provides access to the GridGarden studio features, pricing and plant recommendation services as documented on the pricing page.
  name: GridGarden API
  slug: gridgarden-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gridgarden-eu/plans/gridgarden-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gridgarden-eu-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gridgarden-eu/llms/gridgarden-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gridgarden-eu-llms.txt
- group: other
  href: https://artifacts.apis.io/gridgarden-eu/hosts/gridgarden-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridgarden-eu-hosts.yml
- group: auth
  href: https://artifacts.apis.io/gridgarden-eu/security/gridgarden-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridgarden-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gridgarden.eu/
- group: company
  title: ''
  type: Blog
  url: https://gridgarden.eu/blogs/news
- group: commercial
  title: ''
  type: Pricing
  url: https://gridgarden.eu/studio/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gridgarden.eu/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gridgarden.eu/pages/terms-conditions
coverage:
  checked: '2026-11-10'
  detail: MCP endpoint returns 405 Method Not Allowed, no OpenAPI or other spec discovered.
  evidence:
  - status: 405
    url: https://gridgarden.eu/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GridGarden offers a free online garden design tool allowing users to create scaled plans, 3D visualisations, and AI‑assisted plant recommendations. It provides a studio for premium raised‑bed products, detailed care guides, and pricing per country within the EU. The platform supports plant lists, project management, and integrates with e‑commerce for Brick Premium raised beds.
image: https://gridgarden.eu/media-opt/m/files/zahon-i-02_hero_garden_v04.p1.07ccf675.w1195.jpg
layout: provider
modified: '2026-11-10'
name: GridGarden
nav: Providers
network: true
overview: 'GridGarden is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gardening, Design, Software-as-a-Service, and EU.


  GridGarden''s developer surface includes engineering blog, pricing, and 7 more developer resources.'
plans:
- name: GridGarden Plans Pricing
  plan_count: 4
  slug: gridgarden-eu-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.74
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridgarden-eu/gridgarden-eu-2026-12-08T213315.png
security:
- kind: domain-security
  name: GridGarden Domain Security
  slug: gridgarden-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gridgarden-eu
tags:
- Gardening
- Design
- Software-as-a-Service
- EU
website: https://gridgarden.eu/
---
