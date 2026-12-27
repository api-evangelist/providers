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
  href: https://artifacts.apis.io/cs-group/hosts/cs-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cs-group-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cs-soprasteria.com/en/legal-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cs-soprasteria.com/en/newsroom/
- group: auth
  href: https://artifacts.apis.io/cs-group/security/cs-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cs-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cs-soprasteria.com/en/
- group: commercial
  href: https://artifacts.apis.io/cs-group/terms/cs-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cs-group-terms-of-service.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.cs-soprasteria.com/en/
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: CS Group is a European mid‑size engineering and technology company specializing in designing, integrating and operating advanced information and communication systems for critical sectors such as defense, space, aerospace, transport, energy and industry 4.0. The group delivers solutions ranging from surveillance and command systems, tactical communications, cybersecurity, safe industrial embedded systems, data intelligence and digitalization of industrial processes, to simulation and training platforms. With a strong focus on innovation and research, CS Group collaborates closely with clients to develop tailored architectures that meet operational requirements and future‑proof their missions.
layout: provider
modified: '2026-10-23'
name: CS Group
nav: Providers
network: true
overview: CS Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering, Defense, Space, and Aerospace.
random_paper: 16
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 7.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.11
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
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cs-group/cs-group-2026-11-03T125718.png
security:
- kind: domain-security
  name: CS Group Domain Security
  slug: cs-group-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: cs-group
tags:
- Company
- Engineering
- Defense
- Space
- Aerospace
- Energy
website: https://www.cs-soprasteria.com/en/
---
