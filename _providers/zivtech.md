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
- group: auth
  href: https://artifacts.apis.io/zivtech/security/zivtech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zivtech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zivtech.com
- group: company
  title: ''
  type: Blog
  url: https://zivtech.com/blog
- group: company
  title: ''
  type: About
  url: https://zivtech.com/about
- group: operate
  title: ''
  type: Contact
  url: https://zivtech.com/contact
- group: other
  title: ''
  type: Services
  url: https://zivtech.com/services
created: 2026-05-23
description: 'Zivtech is a Philadelphia-based digital design and development agency founded in 2008, specializing in open-source web platforms (Drupal and WordPress) for mission-driven organizations including universities, hospitals, museums, and foundations. Founder and CEO Alex Urevick-Ackelsberg leads a small team (~10 staff) serving clients such as Children''s Hospital of Philadelphia, Rutgers University, Temple University, Johns Hopkins Bloomberg School of Public Health, the Institute for Advanced Study, the Science History Institute, and the John Templeton Foundation. Their tagline: "We design and build technology that helps progressive organizations meet ambitious goals." Zivtech is a services firm — not an API provider. They build custom Drupal and WordPress sites, mobile applications, and digital experiences for clients, but they do not publish or operate any public APIs, SDKs, developer portals, pricing, status pages, or OpenAPI artifacts of their own. Their value lies in professional
  services and long-term client partnerships rather than a product or platform with a programmable surface area. For API Evangelist purposes this repo serves only as a registry placeholder confirming the agency''s existence, scope, and status.'
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/api-evangelist-network/zivtech.png
layout: provider
modified: '2026-05-23'
name: Zivtech
nav: Providers
network: true
overview: 'Zivtech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agency, Drupal, WordPress, Web Development, and Philadelphia.


  Zivtech''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 5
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zivtech/zivtech-2026-06-20T201923.png
security:
- kind: domain-security
  name: Zivtech Domain Security
  slug: zivtech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zivtech
tags:
- Agency
- Drupal
- WordPress
- Web Development
- Philadelphia
- Services
website: https://zivtech.com
---
