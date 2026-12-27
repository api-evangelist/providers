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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/exotrail/llms/exotrail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exotrail-llms.txt
- group: agent
  href: https://artifacts.apis.io/exotrail/well-known/exotrail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exotrail-well-known.yml
- group: other
  href: https://artifacts.apis.io/exotrail/hosts/exotrail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exotrail-hosts.yml
- group: other
  href: https://artifacts.apis.io/exotrail/vendors/exotrail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exotrail-vendors.yml
- group: build
  href: https://artifacts.apis.io/exotrail/packages/exotrail-packages.yml
  title: ''
  type: SDKs
  url: packages/exotrail-packages.yml
- group: build
  href: https://artifacts.apis.io/exotrail/packages/exotrail-packages.yml
  title: ''
  type: Packages
  url: packages/exotrail-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exotrail.com/legal-notice
- group: company
  title: ''
  type: Blog
  url: https://www.exotrail.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exotrail
- group: auth
  href: https://artifacts.apis.io/exotrail/security/exotrail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exotrail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.exotrail.com
coverage:
  checked: '2026-12-01'
  detail: Exotrail's website provides no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://www.exotrail.com
  reason: not-a-software-company
  state: none
created: '2026-12-01'
description: Exotrail provides end‑to‑end space mobility solutions, offering electric propulsion and in‑orbit services to enable secure, sustainable satellite operations. Their portfolio includes hall‑effect thrusters, on‑orbit maneuvering, and de‑orbiting capabilities, supporting a growing space infrastructure and fostering a better Earth through innovative space logistics.
image: https://cdn.prod.website-files.com/630f5352b3eb3142490a5cd4/630f8ba30a877cf4cd5b2a1e_Open%20graph%201200x630.jpg
layout: provider
modified: '2026-12-01'
name: Exotrail
nav: Providers
network: true
overview: 'Exotrail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Propulsion, Satellite, and Mobility.


  Exotrail''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 10.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exotrail Domain Security
  slug: exotrail-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: exotrail
tags:
- Company
- Space
- Propulsion
- Satellite
- Mobility
website: https://www.exotrail.com
---
