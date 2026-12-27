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
- group: other
  href: https://artifacts.apis.io/aviern/hosts/aviern-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aviern-hosts.yml
- group: other
  href: https://artifacts.apis.io/aviern/vendors/aviern-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aviern-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aviern/security/aviern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aviern-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aviern.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aviern
created: '2026-12-09'
description: Aviern is a Los Angeles-based, Y Combinator-backed company building unmanned fixed-wing cargo airplanes that take off and land autonomously for commercial and defence logistics. Its A1000 aircraft is designed to carry a 1,000 lb payload up to 1,000 miles from short, unprepared strips with nobody on board, flown by its AviernOS autonomy software stack. Aviern publishes no public API or developer documentation on its site.
image: https://www.aviern.com/renders/og.jpg
layout: provider
modified: '2026-12-09'
name: Aviern
nav: Providers
network: true
overview: Aviern is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Autonomous Aircraft, Cargo, and Logistics.
plans:
- name: Aviern Plans Pricing
  plan_count: 0
  slug: aviern-plans-pricing
random_paper: 5
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aviern Domain Security
  slug: aviern-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aviern
tags:
- Company
- Aerospace
- Autonomous Aircraft
- Cargo
- Logistics
- UAV
- Defense
website: https://www.aviern.com/
---
