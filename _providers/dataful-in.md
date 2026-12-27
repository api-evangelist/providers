---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Dataful provides public data APIs accessible via their platform.
  name: Dataful API
  slug: dataful-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/dataful-in/plans/dataful-in-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dataful-in-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dataful-in/hosts/dataful-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dataful-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/dataful-in/vendors/dataful-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dataful-in-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/factly
- group: auth
  href: https://artifacts.apis.io/dataful-in/security/dataful-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataful-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dataful.in/
- group: commercial
  title: ''
  type: Pricing
  url: https://dataful.in/plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dataful.in/terms-and-conditions/
coverage:
  checked: '2026-11-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.dataful.in/openapi.json
  - status: 404
    url: https://dataful.in/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: Dataful provides a platform that makes working with public data easy, fast, and simple. It offers datasets, collections, sector data, and AI‑powered products, enabling users to explore, analyze, and integrate public information across districts, HFIs, and other domains. The service includes a showcase, pricing plans, and various insights tools, all built to streamline data access for developers and analysts.
image: https://images.factly.in/mande/assets/open_graph.png
layout: provider
modified: '2026-11-04'
name: Dataful
nav: Providers
network: true
overview: 'Dataful is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Public Data, and Datasets.


  Dataful''s developer surface includes pricing and 7 more developer resources.'
plans:
- name: Dataful Plans Pricing
  plan_count: 8
  slug: dataful-in-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 13.3
      score: 7.0
      weight: 0.15
    base: 13.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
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
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dataful Domain Security
  slug: dataful-in-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: dataful-in
tags:
- Company
- Data
- Public Data
- Datasets
website: https://dataful.in/
---
