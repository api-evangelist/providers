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
- description: Merit Incentives provides loyalty, points exchange, and rewards platform APIs (details not publicly machine‑readable).
  name: Merit Incentives API
  slug: merit-incentives-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meritincentives.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.meritincentives.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meritincentives.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://meritincentives.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.meritincentives.com/
- group: other
  href: https://artifacts.apis.io/meritincentives/hosts/meritincentives-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/meritincentives-hosts.yml
- group: other
  href: https://artifacts.apis.io/meritincentives/vendors/meritincentives-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/meritincentives-vendors.yml
- group: auth
  href: https://artifacts.apis.io/meritincentives/security/meritincentives-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meritincentives-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meritincentives.com/
coverage:
  checked: '2026-12-19'
  detail: Main site and LMS pages require JavaScript rendering, blocking access to machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://meritincentives.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Merit Incentives provides API‑driven gift‑card, loyalty and rewards solutions, connecting merchants to a global network of thousands of brands. Their platform enables real‑time point accrual, redemption and engagement across many countries, offering seamless integration for developers.
image: https://meritincentives.com/images/og/home.jpg
layout: provider
modified: '2026-12-15'
name: Merit Incentives
nav: Providers
network: true
overview: 'Merit Incentives is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Loyalty, Gift Cards, and Rewards.


  Merit Incentives'' developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 12.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Merit Incentives Domain Security
  slug: meritincentives-domain-security
  summary_line: TLSv1.3 · DMARC
slug: meritincentives
tags:
- Company
- Loyalty
- Gift Cards
- Rewards
website: https://meritincentives.com/
---
