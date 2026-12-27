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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kidder.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://kidder.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://kidder.com/about/leadership/
- group: other
  href: https://artifacts.apis.io/kiddermathews2/hosts/kiddermathews2-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kiddermathews2-hosts.yml
- group: other
  href: https://artifacts.apis.io/kiddermathews2/vendors/kiddermathews2-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kiddermathews2-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kiddermathews2/security/kiddermathews2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kiddermathews2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kidder.com/
coverage:
  checked: '2026-12-19'
  detail: Kidder Mathews website provides no API documentation or developer portal
  evidence:
  - status: 200
    url: https://kidder.com/
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: Kidder Mathews is the largest fully independent commercial real estate firm in the Western United States, with an expanding presence in Texas. The company offers a comprehensive range of brokerage, appraisal, asset services, consulting, and debt and equity finance services for all property types. With over 900 professionals across 20 offices in six states, Kidder Mathews provides local market expertise and tailored solutions to help clients navigate complex real estate transactions and investments.
image: https://kidder.com/wp-content/uploads/page/social-sharing-image1.jpg
layout: provider
modified: '2026-12-05'
name: Kidder Mathews
nav: Providers
network: true
overview: Kidder Mathews is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Commercial, Brokerage, Valuation, and Debt Finance.
random_paper: 38
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.25
      facet: regulatory
      mean: 20.6
      score: 5.6
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.63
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kiddermathews2/kiddermathews2-2026-12-08T222734.png
security:
- kind: domain-security
  name: Kidder Mathews Domain Security
  slug: kiddermathews2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kiddermathews2
tags:
- Real Estate
- Commercial
- Brokerage
- Valuation
- Debt Finance
website: https://kidder.com/
---
