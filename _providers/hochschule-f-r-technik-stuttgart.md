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
  href: https://artifacts.apis.io/hochschule-f-r-technik-stuttgart/hosts/hochschule-f-r-technik-stuttgart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hochschule-f-r-technik-stuttgart-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hft-stuttgart.de/news
- group: start
  title: ''
  type: Login
  url: https://www.hft-stuttgart.de/login
- group: auth
  href: https://artifacts.apis.io/hochschule-f-r-technik-stuttgart/security/hochschule-f-r-technik-stuttgart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hochschule-f-r-technik-stuttgart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.hft-stuttgart.de
coverage:
  checked: '2026-10-23'
  detail: The provider's website does not expose any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.hft-stuttgart.de
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-23'
description: Hochschule für Technik Stuttgart (HFT) is a public university of applied sciences in Stuttgart, Germany, offering a wide range of engineering, computer science, architecture, and business programs. It focuses on research, innovation, and close collaboration with industry partners, providing students with practical experience and access to modern facilities. The institution emphasizes sustainability, digital transformation, and interdisciplinary projects, preparing graduates for the evolving technological landscape.
layout: provider
modified: '2026-10-23'
name: Hochschule für Technik Stuttgart
nav: Providers
network: true
overview: Hochschule für Technik Stuttgart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, University, Engineering, Computer Science, and Research.
random_paper: 10
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 6.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hochschule-f-r-technik-stuttgart/hochschule-f-r-technik-stuttgart-2026-11-03T133420.png
security:
- kind: domain-security
  name: Hochschule für Technik Stuttgart Domain Security
  slug: hochschule-f-r-technik-stuttgart-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hochschule-f-r-technik-stuttgart
tags:
- Education
- University
- Engineering
- Computer Science
- Research
website: http://www.hft-stuttgart.de
---
