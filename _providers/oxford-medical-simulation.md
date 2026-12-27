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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Oxford Medical Simulation platform (no public contract discovered)
  name: Oxford Medical Simulation API
  slug: oxford-medical-simulation-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/oxford-medical-simulation/llms/oxford-medical-simulation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oxford-medical-simulation-llms.txt
- group: agent
  href: https://artifacts.apis.io/oxford-medical-simulation/well-known/oxford-medical-simulation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oxford-medical-simulation-well-known.yml
- group: other
  href: https://artifacts.apis.io/oxford-medical-simulation/hosts/oxford-medical-simulation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oxford-medical-simulation-hosts.yml
- group: other
  href: https://artifacts.apis.io/oxford-medical-simulation/vendors/oxford-medical-simulation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oxford-medical-simulation-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oxfordmedicalsimulation.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oxfordmedicalsimulation.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://oxfordmedicalsimulation.com/press/
- group: company
  title: ''
  type: Blog
  url: https://oxfordmedicalsimulation.com/knowledge-base/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://oxfordmedicalsimulation.com/onboarding-practice-transition-support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OxfordMedicalSimulation
- group: auth
  href: https://artifacts.apis.io/oxford-medical-simulation/security/oxford-medical-simulation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxford-medical-simulation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oxfordmedicalsimulation.com/
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found at the provider's API host.
  evidence:
  - status: no-response
    url: https://api.oxfordmedicalsimulation.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Oxford Medical Simulation provides immersive virtual reality training solutions for healthcare professionals. Their platform offers realistic clinical scenarios, enabling learners to practice procedures, improve decision‑making, and enhance patient safety. Founded in 2015, the company serves medical schools, hospitals, and simulation centers worldwide, delivering evidence‑based education and supporting curriculum integration.
image: https://oxfordmedicalsimulation.com/wp-content/uploads/2025/12/Girl_Cutout_faded.webp
layout: provider
modified: '2026-12-18'
name: Oxford Medical Simulation
nav: Providers
network: true
overview: 'Oxford Medical Simulation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Simulation, Virtual Reality, and Education.


  Oxford Medical Simulation''s developer surface includes engineering blog, getting-started guide, and 10 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 14.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.72
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 14.0
    discoverability: 76.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oxford Medical Simulation Domain Security
  slug: oxford-medical-simulation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oxford-medical-simulation
tags:
- Company
- Healthcare
- Simulation
- Virtual Reality
- Education
- Training
website: https://oxfordmedicalsimulation.com/
---
