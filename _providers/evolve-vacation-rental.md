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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Evolve Vacation Rental developer API (no public machine‑readable spec found)
  name: Evolve API
  slug: evolve-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/evolve-vacation-rental/llms/evolve-vacation-rental-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evolve-vacation-rental-llms.txt
- group: agent
  href: https://artifacts.apis.io/evolve-vacation-rental/well-known/evolve-vacation-rental-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evolve-vacation-rental-well-known.yml
- group: other
  href: https://artifacts.apis.io/evolve-vacation-rental/hosts/evolve-vacation-rental-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evolve-vacation-rental-hosts.yml
- group: other
  href: https://artifacts.apis.io/evolve-vacation-rental/vendors/evolve-vacation-rental-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evolve-vacation-rental-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evolve.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.evolve.com/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evolve.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://evolve.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://evolve.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.evolve.com/
- group: auth
  href: https://artifacts.apis.io/evolve-vacation-rental/security/evolve-vacation-rental-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evolve-vacation-rental-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/evolve-vacation-rental/security/evolve-vacation-rental-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evolve-vacation-rental-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evolve.com
coverage:
  checked: '2026-12-01'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was discovered despite probing known hosts and documentation pages.
  evidence:
  - status: 200
    url: https://evolve.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Evolve Vacation Rental provides a hybrid vacation rental management platform that connects property owners with travelers. Founded in 2011, the company offers marketing, booking, and operational support to help owners maximize revenue while delivering consistent guest experiences. Evolve handles listing distribution, pricing optimization, cleaning coordination, and 24/7 guest support, positioning itself as a technology‑driven partner for vacation rental owners across the United States.
layout: provider
modified: '2026-12-01'
name: Evolve Vacation Rental
nav: Providers
network: true
overview: 'Evolve Vacation Rental is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vacation Rentals, Hospitality, Property Management, and Travel.


  Evolve Vacation Rental''s developer surface includes support, engineering blog, documentation, and 11 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    base: 14.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evolve Vacation Rental Domain Security
  slug: evolve-vacation-rental-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Evolve Vacation Rental Vulnerability Disclosure
  slug: evolve-vacation-rental-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: evolve-vacation-rental
tags:
- Company
- Vacation Rentals
- Hospitality
- Property Management
- Travel
website: https://evolve.com
---
