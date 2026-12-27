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
- description: API for accessing Bitbiome dataset metadata and discovery.
  name: Bitbiome API
  slug: bitbiome-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bitbiome/hosts/bitbiome-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitbiome-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitbiome/vendors/bitbiome-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitbiome-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bitbiome/security/bitbiome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitbiome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/bitbiome
coverage:
  checked: '2026-09-28'
  detail: The provider's WordPress REST endpoint at https://bitbiome.bio/wp-json/ returns JSON but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://bitbiome.bio/wp-json/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: Bitbiome is a data‑focused biotechnology platform that aggregates, curates, and provides access to a wide range of biological datasets and analytical tools. It aims to accelerate research and development in life sciences by offering APIs for dataset discovery, metadata retrieval, and integration with computational pipelines. The company positions itself as a bridge between raw biological data and actionable insights for scientists, developers, and enterprises in the biotech sector.
layout: provider
modified: '2026-09-28'
name: Bitbiome
nav: Providers
network: true
overview: Bitbiome is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Data, Life Sciences, and Platform.
random_paper: 3
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.92
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitbiome/bitbiome-2026-10-11T102358.png
security:
- kind: domain-security
  name: Bitbiome Domain Security
  slug: bitbiome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitbiome
tags:
- Biotechnology
- Data
- Life Sciences
- Platform
website: https://equityzen.com/company/bitbiome
---
