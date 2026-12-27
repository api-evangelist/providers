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
- description: Square Roots does not publish a public API specification; attempts to locate OpenAPI, AsyncAPI, GraphQL, or other contracts on known hosts returned none.
  name: Square Roots API
  slug: square-roots-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/square-roots/hosts/square-roots-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/square-roots-hosts.yml
- group: other
  href: https://artifacts.apis.io/square-roots/vendors/square-roots-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/square-roots-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://squareroots.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://squareroots.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://squareroots.com/leadership/
- group: auth
  href: https://artifacts.apis.io/square-roots/security/square-roots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/square-roots-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://squareroots.com/
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other spec found on api.squareroots.com or squareroots.com.
  evidence:
  - status: 0
    url: https://api.squareroots.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Square Roots is a mission‑driven organization focused on improving maternal health and longevity through innovative partnerships across health, science, capital, policy, and sport. Founded in 2015, it unites universities, NGOs, and global football networks to launch initiatives like the FC Mother platform, aiming to fund life‑years and advance women’s health worldwide.
image: https://squareroots.com/wp-content/uploads/2020/06/02-A-WEB-Grab2-2400-1256@2x-1.jpg
layout: provider
modified: '2026-12-22'
name: Square Roots
nav: Providers
network: true
overview: Square Roots is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Maternal Health, Longevity, and Non-Profit.
random_paper: 29
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Square Roots Domain Security
  slug: square-roots-domain-security
  summary_line: TLSv1.3
slug: square-roots
tags:
- Company
- Health
- Maternal Health
- Longevity
- Non-Profit
website: https://squareroots.com/
---
