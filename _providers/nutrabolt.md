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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nutrabolt/well-known/nutrabolt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nutrabolt-well-known.yml
- group: other
  href: https://artifacts.apis.io/nutrabolt/hosts/nutrabolt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nutrabolt-hosts.yml
- group: other
  href: https://artifacts.apis.io/nutrabolt/vendors/nutrabolt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nutrabolt-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nutrabolt.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nutrabolt.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://nutrabolt.com/news/
- group: auth
  href: https://artifacts.apis.io/nutrabolt/security/nutrabolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutrabolt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nutrabolt.com/
coverage:
  checked: '2026-12-17'
  detail: No machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) was found despite the company having a public website.
  evidence:
  - status: 200
    url: https://nutrabolt.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Nutrabolt is a human performance company that creates and markets energy drinks, supplements, and performance nutrition brands such as C4, XTEND, and CELLUCOR. The company focuses on innovative product development, athlete sponsorship, and community engagement, operating globally with a portfolio of beverage and supplement lines. It emphasizes science‑backed formulations, sustainability, and a culture of high‑energy performance for consumers and athletes alike.
image: https://nutrabolt.com/wp-content/uploads/2021/11/home-page-masthead-scaled.webp
layout: provider
modified: '2026-12-17'
name: Nutrabolt
nav: Providers
network: true
overview: Nutrabolt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy Drinks, Supplements, Performance Nutrition, and Consumer Brand.
random_paper: 27
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 13.2
      score: 15.6
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nutrabolt Domain Security
  slug: nutrabolt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nutrabolt
tags:
- Company
- Energy Drinks
- Supplements
- Performance Nutrition
- Consumer Brand
website: https://nutrabolt.com/
---
