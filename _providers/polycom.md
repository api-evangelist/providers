---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://www.polycom.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.hp.com/us-en/poly.html — a different registrable domain (polycom.com -> hp.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- description: REST API for the Polycom RealPresence Platform (RealPresence Resource Manager / Distributed Media Application, later Poly Clariti). Integrates the platform into business processes such as resource mon
  name: RealPresence Platform REST API
  slug: realpresence-platform-rest-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: http://www.polycom.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.hp.com/poly-apis
- group: docs
  title: ''
  type: Documentation
  url: https://support.hp.com/bundle/PolyClaritiAPI
- group: operate
  title: ''
  type: Support
  url: https://www.poly.com/us/en/support
- group: auth
  href: https://artifacts.apis.io/polycom/security/polycom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polycom-domain-security.yml
created: '2026-07-17'
description: Polycom, Inc. was a pioneer of unified communications and video conferencing, known for its RealPresence video collaboration platform, SoundStation conference phones, and Group Series and HDX room video endpoints. Polycom merged with Plantronics in 2018 to form Poly, which HP acquired in 2022; the polycom.com domain now redirects to HP's Poly product line. For developers, Polycom exposed the RealPresence Platform REST API (via the RealPresence Resource Manager and Distributed Media Application, later branded Clariti) along with device REST APIs on its VideoOS endpoints, enabling programmatic conference control, scheduling, provisioning, resource monitoring, and billing integration. Developer resources are now consolidated under HP's Poly developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polycom.png
layout: provider
modified: '2026-07-20'
name: Polycom
nav: Providers
network: true
overview: 'Polycom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Conferencing, Unified Communications, Collaboration, and Telepresence.


  Polycom''s developer surface includes documentation, support, and 3 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.8
  coverage:
    artifact_dirs: 4
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polycom/polycom-2026-09-02T151707.png
security:
- kind: domain-security
  name: Polycom Domain Security
  slug: polycom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: polycom
tags:
- Company
- Video Conferencing
- Unified Communications
- Collaboration
- Telepresence
- Real Presence
- Hardware
- Poly
website: http://www.polycom.com
---
