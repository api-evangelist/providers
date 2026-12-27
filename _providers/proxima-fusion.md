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
  url: https://www.proximafusion.com
- group: company
  title: ''
  type: Blog
  url: https://www.proximafusion.com/press-news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proximafusion.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proximafusion.com/imprint
- group: auth
  href: https://artifacts.apis.io/proxima-fusion/security/proxima-fusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxima-fusion-domain-security.yml
created: '2026-07-17'
description: Proxima Fusion is a Munich-based fusion energy company building the first generation of commercial fusion power plants using quasi-isodynamic (QI) stellarators. Spun out of the Max Planck Institute for Plasma Physics, the company is developing Stellaris, a stellarator power plant concept, with milestones that include a Stellarator Model Coil and an Alpha demonstration stellarator on the path to grid-scale fusion energy. Proxima Fusion is a privately held deep-tech startup and does not currently publish a public API, developer portal, SDK, or machine-readable API surface; this profile captures its identity and public web properties for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/proxima-fusion.png
layout: provider
modified: '2026-07-20'
name: Proxima Fusion
nav: Providers
network: true
overview: 'Proxima Fusion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fusion Energy, Energy, Deep Tech, and Stellarator.


  Proxima Fusion''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.98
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proxima-fusion/proxima-fusion-2026-09-02T152248.png
security:
- kind: domain-security
  name: Proxima Fusion Domain Security
  slug: proxima-fusion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proxima-fusion
tags:
- Company
- Fusion Energy
- Energy
- Deep Tech
- Stellarator
- Clean Energy
- Climate
website: https://www.proximafusion.com
---
