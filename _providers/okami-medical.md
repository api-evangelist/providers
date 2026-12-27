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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/okami-medical/security/okami-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okami-medical-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/okami-medical/well-known/okami-medical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/okami-medical-well-known.yml
- group: other
  href: https://artifacts.apis.io/okami-medical/hosts/okami-medical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okami-medical-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://okamimedical.com/
- group: docs
  title: ''
  type: Documentation
  url: https://okamimedical.com/lobo-technology/
- group: docs
  title: ''
  type: APIReference
  url: https://okamimedical.com/lobo-technology/
- group: company
  title: ''
  type: About
  url: https://okamimedical.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okamimedical.com/data-privacy-and-cookie-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://okamimedical.com/terms-and-conditions-agreement/
coverage:
  checked: '2026-12-17'
  detail: The provider’s website presents only HTML pages with no publicly available OpenAPI, GraphQL, or other machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://okamimedical.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Okami Medical, Inc. is a privately‑held medical device company founded in 2017, focused on innovative vascular occlusion technologies such as the LOBO® Vascular Occlusion System. The company develops versatile devices for peripheral vessel treatment, offering products like the LOBO® HD BRAID® Vascular Occluder and the SENDERO delivery catheter. Backed by Vensana Capital and U.S. Venture Partners, Okami aims to improve patient outcomes through advanced engineering and clinical evidence, providing education, case studies, and support for physicians.
layout: provider
modified: '2026-12-17'
name: Okami Medical
nav: Providers
network: true
overview: 'Okami Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Vascular Occlusion, Peripheral Vessels, and Healthcare.


  Okami Medical''s developer surface includes documentation, API reference, and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 12.1
      score: 12.7
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Okami Medical Domain Security
  slug: okami-medical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: okami-medical
tags:
- Medical Devices
- Vascular Occlusion
- Peripheral Vessels
- Healthcare
website: https://okamimedical.com/
---
