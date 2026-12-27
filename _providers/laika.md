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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/laika/llms/laika-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laika-llms.txt
- group: agent
  href: https://artifacts.apis.io/laika/well-known/laika-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laika-well-known.yml
- group: other
  href: https://artifacts.apis.io/laika/hosts/laika-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laika-hosts.yml
- group: other
  href: https://artifacts.apis.io/laika/vendors/laika-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laika-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.laika.com/
- group: auth
  href: https://artifacts.apis.io/laika/security/laika-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laika-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.laika.com
created: '2026-12-05'
description: Laika Studios is an award‑winning stop‑motion animation studio based in Portland, Oregon. Founded in 2005, Laika creates feature‑length animated films using a blend of traditional craftsmanship and cutting‑edge technology. Their portfolio includes critically acclaimed titles such as "Coraline", "Kubo and the Two Strings", "The Boxtrolls", and "Missing Link". Laika also develops live‑action projects and offers a range of services for filmmakers, including visual effects, character design, and storytelling consulting. The company emphasizes artistic innovation, sustainability, and collaborative creativity across all its productions.
image: https://www.datocms-assets.com/153672/1768593844-homepage-hero-image-2560x1440.jpg
layout: provider
modified: '2026-12-05'
name: Laika
nav: Providers
network: true
overview: 'Laika is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Animation, Studio, Stop-motion, Film, and Portland.


  Laika''s developer surface includes support and 6 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.64
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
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
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laika/laika-2026-12-08T223848.png
security:
- kind: domain-security
  name: Laika Domain Security
  slug: laika-domain-security
  summary_line: TLSv1.3 · DMARC
slug: laika
tags:
- Animation
- Studio
- Stop-motion
- Film
- Portland
website: https://www.laika.com
---
