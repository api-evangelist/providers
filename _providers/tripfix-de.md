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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for TripFix expense reporting platform
  name: TripFix API
  slug: tripfix-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/tripfix-de/mcp/tripfix-de-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/tripfix-de-hosted-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tripfix-de/security/tripfix-de-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tripfix-de-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/tripfix-de/hosts/tripfix-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tripfix-de-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.tripfix.de/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tripfix.de/changelog
- group: auth
  href: https://artifacts.apis.io/tripfix-de/security/tripfix-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tripfix-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tripfix-de/security/tripfix-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripfix-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tripfix.de/
created: '2026-10-30'
description: TripFix is a German SaaS platform that simplifies travel expense reporting for freelancers, self‑employed professionals, and small businesses. It offers automated calculation of per‑diem rates, mileage, accommodation costs, and integrates with German tax regulations for 2026. Users can create accounts, submit trips, and generate compliant expense reports without manual spreadsheets. The service includes a public pricing page, detailed guides, and a developer portal for API access.
image: https://www.tripfix.de/opengraph-image?0f9887d7ebc9ffb6
layout: provider
modified: '2026-10-30'
name: tripfix-de
nav: Providers
network: true
overview: 'tripfix-de is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Expenses, Software-as-a-Service, Germany, and Freelancers.


  tripfix-de''s developer surface includes changelog and 7 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 7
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
    discoverability: 68.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tripfix-de/tripfix-de-2026-11-03T145102.png
security:
- kind: domain-security
  name: tripfix-de Domain Security
  slug: tripfix-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: tripfix-de Vulnerability Disclosure
  slug: tripfix-de-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tripfix-de
tags:
- Travel
- Expenses
- Software-as-a-Service
- Germany
- Freelancers
website: https://tripfix.de/
---
