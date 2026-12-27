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
  href: https://artifacts.apis.io/atia-vision/security/atia-vision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atia-vision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atiavision.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atia-vision
coverage:
  checked: '2026-08-06'
  detail: 'Atia Vision is a clinical-stage implantable-device maker whose product is the OmniVu intraocular lens, not software — no api./docs./developer./portal. host resolves in DNS, no atiavision GitHub organization exists, no npm/PyPI package is published, and every path on the marketing site (including a random control path) is answered identically by a SiteGround `sg-captcha: challenge` interstitial, so there is no developer surface to read behind it either.'
  evidence:
  - status: 404
    url: https://api.github.com/orgs/atiavision
  - status: 202
    url: https://atiavision.com/openapi.json
  - status: 202
    url: https://atiavision.com/.well-known/agent-card.json
  - status: 404
    url: https://registry.npmjs.org/atia-vision
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Atia Vision, Inc. is a clinical-stage ophthalmic medical device company headquartered in Campbell, California, and a portfolio company of the Shifamed medical innovation hub. It develops the OmniVu modular shape-changing intraocular lens (IOL) — a two-part implant pairing a fluid-filled, shape-changing base with an exchangeable fixed-power front optic — designed to work with the eye''s natural accommodative mechanism to restore a full range of functional vision in cataract patients, and implanted using conventional cataract surgical technique. The company raised a $20M Series D and a $42M Series E, and in May 2025 the U.S. Food and Drug Administration granted it an Investigational Device Exemption to begin a feasibility clinical study of the OmniVu Lens System; the device is investigational and is not approved for sale or use in the United States. Atia Vision is an implantable-device manufacturer: it publishes no developer program, no public API, and no machine-readable specification.'
layout: provider
modified: '2026-08-06'
name: Atia Vision
nav: Providers
network: true
overview: Atia Vision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Ophthalmology, Intraocular Lens, and Cataract Surgery.
random_paper: 4
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.78
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atia-vision/atia-vision-2026-08-07T161850.png
security:
- kind: domain-security
  name: Atia Vision Domain Security
  slug: atia-vision-domain-security
  summary_line: TLSv1.3
slug: atia-vision
tags:
- Company
- Medical Devices
- Ophthalmology
- Intraocular Lens
- Cataract Surgery
- Health
- Clinical Stage
website: https://atiavision.com/
---
