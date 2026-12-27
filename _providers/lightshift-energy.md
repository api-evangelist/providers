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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Lightshift Energy (no public documentation found)
  name: Lightshift Energy API
  slug: lightshift-energy-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lightshift-energy/llms/lightshift-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightshift-energy-llms.txt
- group: agent
  href: https://artifacts.apis.io/lightshift-energy/well-known/lightshift-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightshift-energy-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightshift-energy/hosts/lightshift-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lightshift-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightshift-energy/vendors/lightshift-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lightshift-energy-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lightshift.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.lightshift.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.lightshift.com/team/mj-kim
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/lightshift-energy/security/lightshift-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightshift-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lightshift.com/
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite probing known API host and website.
  evidence:
  - status: 0
    url: https://api.lightshift.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Lightshift Energy develops, owns, and operates utility‑scale battery storage solutions in North America. It provides turnkey energy storage projects for utilities, municipal utilities, rural electric cooperatives, large industrial consumers, data centers, and other large electric users, offering services such as peak shaving, renewables integration, grid resilience, and ancillary grid support.
image: https://static.wixstatic.com/media/cbe753_248a40971c4e4c7784d48b99820384bf%7Emv2.png/v1/fit/w_2500,h_1330,al_c/cbe753_248a40971c4e4c7784d48b99820384bf%7Emv2.png
layout: provider
modified: '2026-12-05'
name: Lightshift Energy
nav: Providers
network: true
overview: Lightshift Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy Storage, Utility Scale, Municipal Utilities, Electric Cooperatives, and Industrial Power.
random_paper: 13
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.02
  coverage:
    artifact_dirs: 10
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
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/lightshift-energy/lightshift-energy-2026-12-08T224709.png
security:
- kind: domain-security
  name: Lightshift Energy Domain Security
  slug: lightshift-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lightshift-energy
tags:
- Energy Storage
- Utility Scale
- Municipal Utilities
- Electric Cooperatives
- Industrial Power
- Grid Services
website: https://www.lightshift.com/
---
