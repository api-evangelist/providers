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
  href: https://artifacts.apis.io/creekstoneenergy/hosts/creekstoneenergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creekstoneenergy-hosts.yml
- group: other
  href: https://artifacts.apis.io/creekstoneenergy/vendors/creekstoneenergy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/creekstoneenergy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.creekstone.energy/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.creekstone.energy/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.creekstone.energy/news
- group: other
  title: ''
  type: Leadership
  url: https://www.creekstone.energy/team
- group: auth
  href: https://artifacts.apis.io/creekstoneenergy/security/creekstoneenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creekstoneenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.creekstone.energy
- group: commercial
  href: https://artifacts.apis.io/creekstoneenergy/terms/creekstoneenergy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/creekstoneenergy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/creekstoneenergy/privacy/creekstoneenergy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/creekstoneenergy-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/creekstoneenergy/data-license/creekstoneenergy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/creekstoneenergy-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.creekstone.energy/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: Creekstone Energy develops purpose‑built, behind‑the‑meter power generation for hyperscale AI data centers. Combining natural gas, solar, and storage, the company delivers multi‑source, high‑density, reliable electricity directly at AI campuses. Their flagship Delta Gigasite in Utah showcases over 10 GW in development, 100 % behind‑the‑meter generation, and 60+ kW per rack density, positioning Creekstone as a critical infrastructure provider for AI workloads.
image: https://www.creekstone.energy/img/datacenter1.webp
layout: provider
modified: '2026-10-11'
name: Creekstoneenergy
nav: Providers
network: true
overview: Creekstoneenergy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Artificial Intelligence, Infrastructure, and Power.
random_paper: 5
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 13.2
      score: 8.5
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/creekstoneenergy/creekstoneenergy-2026-11-03T125559.png
security:
- kind: domain-security
  name: Creekstoneenergy Domain Security
  slug: creekstoneenergy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: creekstoneenergy
tags:
- Company
- Energy
- Artificial Intelligence
- Infrastructure
- Power
website: https://www.creekstone.energy
---
