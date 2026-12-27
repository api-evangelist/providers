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
- description: Milk Stork provides a breast milk shipping solution with insulated containers, logistics, and lactation support for working parents.
  name: Milk Stork API
  slug: milk-stork-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/milk-stork/hosts/milk-stork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/milk-stork-hosts.yml
- group: other
  href: https://artifacts.apis.io/milk-stork/vendors/milk-stork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/milk-stork-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.milkstork.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.milkstork.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.milkstork.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.milkstork.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.milkstork.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/milkstork
- group: auth
  href: https://artifacts.apis.io/milk-stork/security/milk-stork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/milk-stork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.milkstork.com/
coverage:
  checked: '2026-12-16'
  detail: Developer portal at https://portal.milkstork.com/ serves HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://portal.milkstork.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Milk Stork provides a breast milk shipping solution for working parents, offering insulated containers, logistics, and lactation support. The service enables parents to ship milk home safely during travel or work assignments, helping employers support early parenthood benefits and improving retention. Milk Stork has shipped over 21 million ounces of milk and supports 850+ employers, emphasizing convenience, safety, and compliance with health standards.
image: https://www.milkstork.com/assets/images/social_share.png
layout: provider
modified: '2026-12-16'
name: Milk Stork
nav: Providers
network: true
overview: 'Milk Stork is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Breast Milk Shipping, Parenting, Logistics, and Health.


  Milk Stork''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 13.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Milk Stork Domain Security
  slug: milk-stork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: milk-stork
tags:
- Company
- Breast Milk Shipping
- Parenting
- Logistics
- Health
website: https://www.milkstork.com/
---
