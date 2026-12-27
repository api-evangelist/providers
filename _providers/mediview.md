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
  href: https://artifacts.apis.io/mediview/hosts/mediview-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mediview-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mediview.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mediview.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://mediview.com/about/team/
- group: auth
  href: https://artifacts.apis.io/mediview/security/mediview-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediview-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mediview.com
coverage:
  checked: '2026-12-16'
  detail: MediView provides no public API documentation or machine-readable contracts.
  evidence:
  - status: no-response
    url: https://api.mediview.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: MediView develops augmented reality solutions for medical imaging and procedural navigation, enabling clinicians to visualize patient anatomy in 3D during interventions. Their platforms, such as OmnifyXR and XR90, aim to improve ergonomics, precision, and collaboration across hospitals and research institutions.
image: https://mediview.com/wp-content/uploads/2024/08/image-4-1.png
layout: provider
modified: '2026-12-15'
name: MediView
nav: Providers
network: true
overview: MediView is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Imaging, Augmented Reality, Surgical Navigation, Interventional Radiology, and Health Tech.
random_paper: 18
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 12.1
      score: 7.1
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.65
  coverage:
    artifact_dirs: 7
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
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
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
  name: MediView Domain Security
  slug: mediview-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mediview
tags:
- Medical Imaging
- Augmented Reality
- Surgical Navigation
- Interventional Radiology
- Health Tech
website: https://mediview.com
---
