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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint providing schema for Elevate Movement data.
  name: Elevate Movement GraphQL API
  slug: elevate-movement-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/elevate-movement/well-known/elevate-movement-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elevate-movement-well-known.yml
- group: other
  href: https://artifacts.apis.io/elevate-movement/hosts/elevate-movement-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elevate-movement-hosts.yml
- group: other
  href: https://artifacts.apis.io/elevate-movement/vendors/elevate-movement-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elevate-movement-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elevatemovement.com/terms-of-service
- group: docs
  title: ''
  type: Documentation
  url: https://www.elevatemovement.com/guides/l-codes-ots-afo
- group: company
  title: ''
  type: Blog
  url: https://www.elevatemovement.com/about/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.elevatemovement.com/portal/getting-started
- group: auth
  href: https://artifacts.apis.io/elevate-movement/security/elevate-movement-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevate-movement-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elevatemovement.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://shop.elevatemovement.com/api/graphql
  - status: 401
    url: https://shop.elevatemovement.com/mcp
  - status: 200
    url: https://www.elevatemovement.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-11-30'
description: Elevate Movement designs and manufactures ankle‑foot orthoses and prosthetic solutions to improve mobility for individuals with drop foot and related conditions. The company offers a range of products such as the Sstep, Swift, FreeFlow, Glide, and HelixBand, providing custom fabrication, carbon‑fiber technology, and patient and clinician guides. Elevate Movement’s platform includes a portal for getting started, product overviews, and support resources, aiming to enhance quality of life through innovative foot‑support devices.
layout: provider
modified: '2026-11-30'
name: Elevate Movement
nav: Providers
network: true
overview: 'Elevate Movement is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical, Orthotics, Mobility, and Prosthetics.


  Elevate Movement''s developer surface includes documentation, engineering blog, getting-started guide, and 6 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 12.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elevate Movement Domain Security
  slug: elevate-movement-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: elevate-movement
tags:
- Company
- Medical
- Orthotics
- Mobility
- Prosthetics
website: https://www.elevatemovement.com
---
