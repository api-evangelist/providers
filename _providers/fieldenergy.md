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
api_count: 1
apis:
- description: Fieldenergy provides renewable energy financing and operations services.
  name: Fieldenergy API
  slug: fieldenergy-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/fieldenergy/hosts/fieldenergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fieldenergy-hosts.yml
- group: other
  href: https://artifacts.apis.io/fieldenergy/vendors/fieldenergy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fieldenergy-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.field.energy/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.field.energy/team
- group: auth
  href: https://artifacts.apis.io/fieldenergy/security/fieldenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fieldenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://field.energy
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on documented hosts.
  evidence:
  - status: no-response
    url: https://api.field.energy/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Fieldenergy will finance, build and operate renewable energy infrastructure needed to reach net zero, starting with battery storage projects. The company focuses on developing sustainable energy solutions, partnering with investors and communities to deliver clean power and storage capacity across regions.
image: https://www.field.energy/images/social.jpg
layout: provider
modified: '2026-12-13'
name: Fieldenergy
nav: Providers
network: true
overview: Fieldenergy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Renewable Energy, Battery Storage, Clean Power, and Sustainable Infrastructure.
random_paper: 6
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fieldenergy Domain Security
  slug: fieldenergy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fieldenergy
tags:
- Company
- Renewable Energy
- Battery Storage
- Clean Power
- Sustainable Infrastructure
website: https://field.energy
---
