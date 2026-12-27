---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.catch.club/api/v1
  baseurl_source: declared
  description: Catch.Club API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Catch.Club API
  slug: catch-club-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/catch-club/rules/catch-club-rules.yml
  title: ''
  type: Spectral
  url: rules/catch-club-rules.yml
- group: design
  href: https://artifacts.apis.io/catch-club/vocabulary/catch-club-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/catch-club-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/catch-club/conventions/catch-club-conventions.yml
  title: ''
  type: Conventions
  url: conventions/catch-club-conventions.yml
- group: auth
  href: https://artifacts.apis.io/catch-club/authentication/catch-club-authentication.yml
  title: ''
  type: Authentication
  url: authentication/catch-club-authentication.yml
- group: design
  href: https://artifacts.apis.io/catch-club/conformance/catch-club-conformance.yml
  title: ''
  type: Conformance
  url: conformance/catch-club-conformance.yml
- group: other
  href: https://artifacts.apis.io/catch-club/hosts/catch-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/catch-club-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://catch.club/login/
- group: company
  title: ''
  type: Blog
  url: https://catch.club/blog/how-to-get-back-a-lost-domain/
- group: auth
  href: https://artifacts.apis.io/catch-club/security/catch-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catch-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catch.club
- group: docs
  title: ''
  type: Documentation
  url: https://catch.club/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://catch.club/api-docs/
created: '2026-12-10'
description: Catch.Club is a domain backorder and expired-domain auction service powered by NameSilo. Customers backorder pending-delete domains, bid in domain auctions, watch domains for drops and manage DNS. Its public REST API at api.catch.club/api/v1, authenticated with a permission-scoped X-API-Key, covers auction lookups, auction search, backorders, bidding, domain watchlists, DNS records, billing plans, invoices, transactions and account info.
image: https://catch.club/static/img/catch-club-logo.png
layout: provider
modified: '2026-12-19'
name: Catch.Club
nav: Providers
network: true
overview: 'Catch.Club is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Domains, Domain Auctions, Domain Backorders, and DNS.


  The Catch.Club catalog on APIs.io includes 1 Spectral governance ruleset.


  Catch.Club''s developer surface includes authentication, engineering blog, documentation, API reference, and 8 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Catch.Club API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: catch-club-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 18.4
      score: 11.6
      weight: 0.15
    base: 20.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.77
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Catch.Club Authentication
  slug: catch-club-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Catch.Club Domain Security
  slug: catch-club-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: catch-club
tags:
- Company
- Domains
- Domain Auctions
- Domain Backorders
- DNS
- Registrars
website: https://catch.club
---
