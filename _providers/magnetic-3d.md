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
- description: API documented at Magnetic 3D documentation site.
  name: Magnetic 3D API
  slug: magnetic-3d-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/magnetic-3d/hosts/magnetic-3d-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magnetic-3d-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magnetic3d.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magnetic3d.com/privacy-statement/
- group: company
  title: ''
  type: Newsroom
  url: https://magnetic3d.com/press/
- group: company
  title: ''
  type: Blog
  url: https://blog.magnetic3d.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.magnetic3d.com/
- group: auth
  href: https://artifacts.apis.io/magnetic-3d/security/magnetic-3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magnetic-3d-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magnetic3d.com/
coverage:
  checked: '2026-12-15'
  detail: Documentation page returns HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://magnetic3d.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Magnetic 3D provides glasses‑free autostereoscopic 3D displays and software tools for creating 3D content. Its products include multi‑viewer and single‑viewer display platforms for public and professional environments such as advertising, hospitality, education, healthcare, and digital‑out‑of‑home, as well as plugins for Unity, Unreal, and Blender.
image: https://magnetic3d.com/wp-content/uploads/2026/11/GenericCover_Watch.jpg
layout: provider
modified: '2026-12-15'
name: Magnetic 3D
nav: Providers
network: true
overview: 'Magnetic 3D is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Displays, Autostereoscopic Technology, Digital Signage, Healthcare, and Education.


  Magnetic 3D''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 12.1
      score: 7.1
      weight: 0.15
    base: 11.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Magnetic 3D Domain Security
  slug: magnetic-3d-domain-security
  summary_line: TLSv1.3 · DMARC
slug: magnetic-3d
tags:
- 3D Displays
- Autostereoscopic Technology
- Digital Signage
- Healthcare
- Education
- Advertising
- Software Plugins
website: https://magnetic3d.com/
---
