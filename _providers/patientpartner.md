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
  href: https://artifacts.apis.io/patientpartner/hosts/patientpartner-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patientpartner-hosts.yml
- group: other
  href: https://artifacts.apis.io/patientpartner/vendors/patientpartner-vendors.yml
  title: ''
  type: Vendors
  url: vendors/patientpartner-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.patientpartner.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.patientpartner.com/blog/patient-journey-map
- group: start
  title: ''
  type: GettingStarted
  url: https://www.patientpartner.com/blog/how-onboarding-impacts-patient-mentorship-success
- group: auth
  href: https://artifacts.apis.io/patientpartner/security/patientpartner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patientpartner-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.patientpartner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.patientpartner.com/resources
- group: docs
  title: ''
  type: APIReference
  url: https://www.patientpartner.com/resources
coverage:
  checked: '2026-12-18'
  detail: Resource pages are HTML without any OpenAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.patientpartner.com/resources
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: PatientPartner provides patient engagement software solutions for life‑science companies, pharma, med‑device manufacturers, and clinical trial organizations. Their platform offers AI‑driven mentorship, peer support, and tools to improve patient adoption, adherence, and recruitment. The company focuses on building trust in medical devices and delivering scalable patient support across chronic, rare, and oncology disease areas.
image: https://cdn.prod.website-files.com/67ab8a022edd6044d96d2597/6ab40c343030c3ab3dc7ba78_patientpartner-generic-social.png
layout: provider
modified: '2026-12-18'
name: PatientPartner
nav: Providers
network: true
overview: 'PatientPartner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Patient Engagement, Artificial Intelligence, and Pharma.


  PatientPartner''s developer surface includes engineering blog, getting-started guide, documentation, API reference, and 5 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 11.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.48
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 30.2
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PatientPartner Domain Security
  slug: patientpartner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: patientpartner
tags:
- Company
- Healthcare
- Patient Engagement
- Artificial Intelligence
- Pharma
website: https://www.patientpartner.com/
---
