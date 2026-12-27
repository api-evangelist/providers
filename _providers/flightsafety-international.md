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
  href: https://artifacts.apis.io/flightsafety-international/hosts/flightsafety-international-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flightsafety-international-hosts.yml
- group: other
  href: https://artifacts.apis.io/flightsafety-international/vendors/flightsafety-international-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flightsafety-international-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flightsafety.com/privacy-statement
- group: other
  title: ''
  type: Leadership
  url: https://www.flightsafety.com/about/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FlightSafety
- group: auth
  href: https://artifacts.apis.io/flightsafety-international/security/flightsafety-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightsafety-international-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.flightsafety.com
- group: other
  href: https://artifacts.apis.io/flightsafety-international/privacy/flightsafety-international-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flightsafety-international-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://go.flightsafety.com/api/mcp
  - status: 200
    url: http://www.flightsafety.com
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: FlightSafety International provides training and simulation services for aviation professionals, including pilots, maintenance technicians, cabin attendants, dispatchers, and schedulers. It offers curriculum development, instructor expertise, full‑flight simulators, visual systems, and operational support across more than 70 global locations. The company’s programs are approved by regulatory authorities such as the FAA, EASA, and UK CAA.
layout: provider
modified: '2026-10-26'
name: FlightSafety International
nav: Providers
network: true
overview: FlightSafety International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aviation Training, Simulation, Pilot Training, Maintenance Training, and Cabin Safety.
random_paper: 15
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 13.3
      score: 7.0
      weight: 0.15
    base: 7.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flightsafety-international/flightsafety-international-2026-11-03T132149.png
security:
- kind: domain-security
  name: FlightSafety International Domain Security
  slug: flightsafety-international-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flightsafety-international
tags:
- Aviation Training
- Simulation
- Pilot Training
- Maintenance Training
- Cabin Safety
- Government & Military
- UAS Training
- Flight Simulation
website: http://www.flightsafety.com
---
