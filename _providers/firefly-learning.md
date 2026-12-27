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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/firefly-learning/well-known/firefly-learning-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firefly-learning-well-known.yml
- group: other
  href: https://artifacts.apis.io/firefly-learning/hosts/firefly-learning-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firefly-learning-hosts.yml
- group: other
  href: https://artifacts.apis.io/firefly-learning/vendors/firefly-learning-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firefly-learning-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fireflylearning.com/privacy-and-cookies
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fireflylearning
- group: auth
  href: https://artifacts.apis.io/firefly-learning/security/firefly-learning-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/firefly-learning-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/firefly-learning/security/firefly-learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firefly-learning-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fireflylearning.com/
coverage:
  checked: '2026-11-15'
  detail: Firefly Learning provides educational services and does not offer a public developer program or API.
  evidence:
  - status: 200
    url: https://www.fireflylearning.com/
  reason: no-developer-program
  state: none
created: '2026-11-15'
description: Firefly Learning provides a comprehensive suite of education software solutions for schools, including teaching and learning platforms, parent engagement tools, student motivation systems, management information systems, and school communication portals. Founded by two GCSE students in 2009, the company grew rapidly, securing significant Series A and B funding, and joined the Veracross family in 2023. It serves independent, state, and international schools across the UK, Australia, and beyond, aiming to empower teachers, students, and parents with intuitive digital tools.
image: https://media.fireflylearning.com/eyJidWNrZXQiOiJkaWdpc3Rvcm0td2Vic2l0ZXMtZXUiLCJrZXkiOiJmbC1nYi1sb24tMTI1OS13ZWJzaXRlLTIwMjRcL2NvbnRlbnRcL2ltYWdlc1wvUHJvZHVjdC1vbi10YWJsZXQtNTIweDUzNC5wbmciLCJlZGl0cyI6eyJyZXNpemUiOnsiZml0IjoiY292ZXIiLCJwb3NpdGlvbiI6ImNlbnRlciIsIndpZHRoIjoxMjAwLCJoZWlnaHQiOjYzMH0sInF1YWxpdHkiOjg1fX0=
layout: provider
modified: '2026-11-15'
name: Firefly Learning
nav: Providers
network: true
overview: Firefly Learning is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, EdTech, Software-as-a-Service, Schools, and Learning.
random_paper: 6
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 18.4
      score: 16.1
      weight: 0.15
    base: 8.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Firefly Learning Domain Security
  slug: firefly-learning-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Firefly Learning Trust Center
  slug: firefly-learning-trust-center
  summary_line: trust center published
slug: firefly-learning
tags:
- Education
- EdTech
- Software-as-a-Service
- Schools
- Learning
website: https://fireflylearning.com/
---
