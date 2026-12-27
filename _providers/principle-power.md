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
  href: https://artifacts.apis.io/principle-power/hosts/principle-power-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/principle-power-hosts.yml
- group: other
  href: https://artifacts.apis.io/principle-power/vendors/principle-power-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/principle-power-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.principlepower.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.principlepower.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.principlepower.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/principle-power/security/principle-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/principle-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.principlepower.com/
coverage:
  checked: '2026-12-20'
  detail: Principle Power provides offshore wind services and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.principlepower.com/
  reason: tenant-only
  state: none
created: '2026-12-19'
description: Principle Power designs, builds, and operates floating offshore wind farms, advancing renewable energy by unlocking deep‑water wind resources. Founded on the belief that competitive floating wind technology is essential for a sustainable future, the company delivers end‑to‑end services from concept and pre‑FEED design through detailed engineering, construction, and long‑term operation and maintenance. Their patented WindFloat® platform enables projects in waters over 40 m deep, helping to decarbonize the grid and power millions of homes worldwide.
image: https://images.prismic.io/principlepower/2e039eab-8075-4178-98b6-49e4ecd261cd_windfloat_advantage_performance_seo.jpg?auto=compress,format
layout: provider
modified: '2026-12-19'
name: Principle Power
nav: Providers
network: true
overview: Principle Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Floating Offshore Wind, Engineering Services, Project Development, Maintenance, and Decommissioning.
random_paper: 8
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Principle Power Domain Security
  slug: principle-power-domain-security
  summary_line: TLSv1.3 · DMARC
slug: principle-power
tags:
- Floating Offshore Wind
- Engineering Services
- Project Development
- Maintenance
- Decommissioning
- Renewable Energy
website: https://www.principlepower.com/
---
