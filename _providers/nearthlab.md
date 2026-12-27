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
  href: https://artifacts.apis.io/nearthlab/hosts/nearthlab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nearthlab-hosts.yml
- group: other
  href: https://artifacts.apis.io/nearthlab/vendors/nearthlab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nearthlab-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nearthlab.com/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nearthlab
- group: auth
  href: https://artifacts.apis.io/nearthlab/security/nearthlab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nearthlab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nearthlab.com/en
coverage:
  checked: '2026-12-16'
  detail: Nearthlab provides no public developer documentation or machine‑readable API specifications.
  evidence:
  - status: 0
    url: https://api.nearthlab.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Nearthlab, founded in 2015 by KAIST aerospace engineers, develops autonomous drone and AI solutions for defense, wind‑turbine inspection, and other high‑risk environments. Their Physical AI platform combines computer‑vision, navigation and digital‑twin technologies to automate safety‑critical inspections, reduce costs, and protect lives across global markets.
image: https://www.nearthlab.com/images/og-image.jpg
layout: provider
modified: '2026-12-16'
name: Nearthlab
nav: Providers
network: true
overview: Nearthlab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drone, Artificial Intelligence, Defense, and Wind.
random_paper: 25
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.97
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 6.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nearthlab Domain Security
  slug: nearthlab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nearthlab
tags:
- Company
- Drone
- Artificial Intelligence
- Defense
- Wind
website: https://www.nearthlab.com/en
---
