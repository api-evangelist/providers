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
- group: auth
  href: https://artifacts.apis.io/bolt-threads/security/bolt-threads-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bolt-threads-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boltthreads.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/boltthreads
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/bolt-threads_stock/
coverage:
  checked: '2026-08-08'
  detail: boltthreads.com now serves a single 1.4KB wind-down page reading "The Company is no longer operating" with a creditor-contact email at vlpc.com; api./developer./docs. subdomains do not resolve in DNS, and the boltthreads GitHub org holds 17 repositories that are all forks of third-party Ruby/JS open source, last pushed in 2020.
  evidence:
  - status: 200
    url: https://boltthreads.com/
  - status: 404
    url: https://boltthreads.com/developers
  - status: 404
    url: https://boltthreads.com/openapi.json
  - status: 404
    url: https://boltthreads.com/.well-known/agent-card.json
  - status: 0
    url: https://api.boltthreads.com/
  reason: defunct
  state: none
created: '2026-08-08'
description: Bolt Threads, Inc. was a San Francisco Bay Area biomaterials company founded in 2009 to engineer protein- and mycelium-based materials. It is best known for Microsilk, a bioengineered spider-silk fiber; Mylo, a mycelium-derived leather alternative developed with partners including adidas, Kering, Lululemon, Patagonia and Stella McCartney; and b-silk protein, a silk-protein ingredient for beauty and personal care. The company went public on Nasdaq in August 2024 via a SPAC business combination under the ticker BSLK, halted Mylo production, was suspended from Nasdaq in January 2026, and now trades OTC Pink while deregistering with the SEC. Its website serves only a notice that the company is no longer operating. Bolt Threads was a materials manufacturer, not a software vendor, and never operated a developer program, public API, SDK, or machine-readable specification.
layout: provider
modified: '2026-09-15'
name: Bolt Threads
nav: Providers
network: true
overview: Bolt Threads is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biomaterials, Biotechnology, Materials Science, and Sustainability.
random_paper: 25
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bolt-threads/bolt-threads-2026-09-02T144929.png
security:
- kind: domain-security
  name: Bolt Threads Domain Security
  slug: bolt-threads-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bolt-threads
tags:
- Company
- Biomaterials
- Biotechnology
- Materials Science
- Sustainability
- Personal Care
- Textiles
- Defunct
website: https://boltthreads.com/
---
