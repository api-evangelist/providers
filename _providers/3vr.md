---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://3vr.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.hirschsecure.com/us/en-us/support — a different registrable domain (3vr.com -> hirschsecure.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/3vr/security/3vr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3vr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://3vr.com
- group: other
  title: ''
  type: Product
  url: https://www.identiv.com
created: '2026-07-17'
description: 3VR, Inc. was a San Francisco-based video intelligence and video surveillance analytics company founded in 2005 and backed by Kleiner Perkins among others. Its VisionPoint VMS and Video Intelligence Platform combined video management with search-driven analytics including facial recognition, license plate recognition, object tracking, dwell/loitering detection, people counting, queue management, and forensic video search across IP, analog, and megapixel cameras, with an open architecture for third-party integration into POS, access control, and alarm systems. 3VR was acquired by Identiv in 2018 (approximately $6.9M) and folded into Identiv's Hirsch physical access control platform; Identiv's physical security business, including the 3VR line, was subsequently divested to Vitaprotech in 2024. The 3vr.com domain now redirects to Hirsch/Identiv support and no public developer API is documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/3vr.png
layout: provider
modified: '2026-07-17'
name: 3VR
nav: Providers
network: true
overview: 3VR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Video Analytics, Video Surveillance, and Physical Security.
random_paper: 3
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 17.9
      score: 4.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.78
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
    discoverability: 48.2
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3vr/3vr-2026-07-25T181200.png
security:
- kind: domain-security
  name: 3VR Domain Security
  slug: 3vr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: 3vr
tags:
- Company
- Enterprise
- Video Analytics
- Video Surveillance
- Physical Security
- Facial Recognition
- Security
website: https://3vr.com
---
