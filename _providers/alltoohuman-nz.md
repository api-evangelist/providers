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
  href: https://artifacts.apis.io/alltoohuman-nz/hosts/alltoohuman-nz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alltoohuman-nz-hosts.yml
- group: other
  href: https://artifacts.apis.io/alltoohuman-nz/vendors/alltoohuman-nz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alltoohuman-nz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alltoohuman-nz/security/alltoohuman-nz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alltoohuman-nz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alltoohuman.nz/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.alltoohuman.nz/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alltoohuman.nz/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alltoohuman.nz/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/alltoohuman-nz/terms/alltoohuman-nz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alltoohuman-nz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alltoohuman-nz/privacy/alltoohuman-nz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alltoohuman-nz-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/alltoohuman-nz/data-license/alltoohuman-nz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alltoohuman-nz-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.alltoohuman.nz/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: All Too Human builds practical AI tools and systems for iwi, community organisations and local businesses across Aotearoa. Their technology serves communities, emphasizing data sovereignty, open-source solutions, and self‑hosted infrastructure. They offer custom AI agents, automation, reporting, and blockchain‑based records, all designed to keep data in the hands of the community.
image: https://www.alltoohuman.nz/opengraph-image?5d239ce30a4c6a71
layout: provider
modified: '2026-11-01'
name: All Too Human
nav: Providers
network: true
overview: 'All Too Human is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Community, New Zealand, Data Sovereignty, and Open Source.


  All Too Human''s developer surface includes getting-started guide and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.77
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alltoohuman-nz/alltoohuman-nz-2026-12-08T192005.png
security:
- kind: domain-security
  name: All Too Human Domain Security
  slug: alltoohuman-nz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: alltoohuman-nz
tags:
- Artificial Intelligence
- Community
- New Zealand
- Data Sovereignty
- Open Source
website: https://www.alltoohuman.nz/
---
