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
  href: https://artifacts.apis.io/elevation-spine/security/elevation-spine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevation-spine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elevationspine.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elevation-spine/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ElevationSpine
coverage:
  checked: '2026-08-12'
  detail: Elevation Spine manufactures physical spinal implants (the Saber-C ACDF system); its entire web presence is an eleven-link Webflow marketing page plus a customer /login portal, with no developer, docs, or api subdomain resolving in DNS and no GitHub organization under either elevationspine or elevation-spine.
  evidence:
  - status: 200
    url: https://www.elevationspine.com/
  - status: 404
    url: https://www.elevationspine.com/openapi.json
  - status: 404
    url: https://www.elevationspine.com/llms.txt
  - status: 404
    url: https://www.elevationspine.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/elevationspine
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: Elevation Spine is a privately held medical device company headquartered in Monterey, California, founded in 2015, that designs and manufactures integrated-fixation spinal implants. Its Saber platform combines interbody support with in-line spike or screw fixation in a single construct; the flagship Saber-C anterior cervical fusion system is a zero-profile ACDF device cleared as an anterior cervical plate, and the company received FDA 510(k) clearance for Saber-C AVIA, a porous 3D-printed titanium interbody, in July 2026. Elevation Spine sells physical surgical implants and instrumentation to hospitals and surgeons through distributors; it operates a Webflow marketing site and a customer login portal, and publishes no developer program, public API, SDK, or machine-readable specification of any kind.
image: https://cdn.prod.website-files.com/664d1086abc543fb20c8a670/664e494bc8e9eca4be229625_ES_logo_RGB_v10.png
layout: provider
modified: '2026-08-12'
name: Elevation Spine
nav: Providers
network: true
overview: 'Elevation Spine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Spinal Implants, and Surgery.


  Elevation Spine''s developer surface includes YouTube channel and 3 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elevation-spine/elevation-spine-2026-09-02T145338.png
security:
- kind: domain-security
  name: Elevation Spine Domain Security
  slug: elevation-spine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elevation-spine
tags:
- Company
- Medical Devices
- Healthcare
- Spinal Implants
- Surgery
- Orthopedics
- Manufacturing
- Private Company
website: https://www.elevationspine.com/
---
