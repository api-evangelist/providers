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
- description: API for sample submission, data retrieval, and analytics (no public documentation found)
  name: Hoofprint Biome API
  slug: hoofprint-biome-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hoofprint-biome/hosts/hoofprint-biome-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hoofprint-biome-hosts.yml
- group: other
  href: https://artifacts.apis.io/hoofprint-biome/vendors/hoofprint-biome-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hoofprint-biome-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hoofprint-biome/security/hoofprint-biome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoofprint-biome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hoofprintbiome.com/
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.hoofprintbiome.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hoofprint Biome is a biotechnology company focused on environmental DNA analysis and microbial ecosystem mapping. It provides a platform that collects, processes, and visualizes biome data to help researchers, conservationists, and policymakers understand biodiversity patterns and changes over time. The service offers APIs for sample submission, data retrieval, analytics, and integration with third‑party tools, supporting both academic and commercial projects aimed at preserving ecosystems and advancing ecological research.
image: http://static1.squarespace.com/static/647f9ba5ee243f502d87f19c/t/647f9f0d26eb0f1816476e97/1686085389968/Logo-Primary_trans.png?format=1500w
layout: provider
modified: '2026-12-03'
name: Hoofprint Biome
nav: Providers
network: true
overview: Hoofprint Biome is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Environmental, DNA, Ecosystem, and Analytics.
random_paper: 34
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/hoofprint-biome/hoofprint-biome-2026-12-08T215013.png
security:
- kind: domain-security
  name: Hoofprint Biome Domain Security
  slug: hoofprint-biome-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hoofprint-biome
tags:
- Biotechnology
- Environmental
- DNA
- Ecosystem
- Analytics
- Company
website: https://www.hoofprintbiome.com/
---
