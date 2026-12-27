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
  href: https://artifacts.apis.io/spiro-bike/vendors/spiro-bike-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spiro-bike-vendors.yml
- group: design
  href: https://artifacts.apis.io/spiro-bike/conformance/spiro-bike-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spiro-bike-conformance.yml
- group: other
  href: https://artifacts.apis.io/spiro-bike/hosts/spiro-bike-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spiro-bike-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spiro.com/terms-and-conditions/
- group: company
  title: ''
  type: Newsroom
  url: https://spiro.com/newsroom/
- group: company
  title: ''
  type: Website
  url: https://spiro.com
- group: auth
  href: https://artifacts.apis.io/spiro-bike/security/spiro-bike-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spiro-bike-domain-security.yml
coverage:
  checked: '2026-12-14'
  detail: Spiro Bike website provides marketing content but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://spiro.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Spiro is a global experiential marketing agency that designs and executes brand activations, events, digital and mixed‑media experiences, and custom exhibits. It works with brands to create connected experiences that attract attention, drive participation, and build preference over time. The agency offers strategy, flagship experiences, and ongoing engagement across physical and digital touchpoints.
image: https://spiro.com/wp-content/uploads/Spiro-Website.jpg
layout: provider
modified: '2026-12-14'
name: Spiro Bike
nav: Providers
network: true
overview: Spiro Bike is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Experiential Marketing, Brand Activations, Event, Digital Media, and Custom Exhibits.
random_paper: 13
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 8.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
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
  previous_composite: 8.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spiro Bike Domain Security
  slug: spiro-bike-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spiro-bike
tags:
- Experiential Marketing
- Brand Activations
- Event
- Digital Media
- Custom Exhibits
- Marketing Agency
website: https://spiro.com
---
