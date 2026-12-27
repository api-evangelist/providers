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
  href: https://artifacts.apis.io/causes/hosts/causes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/causes-hosts.yml
- group: other
  href: https://artifacts.apis.io/causes/vendors/causes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/causes-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.causes.com/feed/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.causes.com/privacypolicy
- group: company
  title: ''
  type: Newsroom
  url: https://www.causes.com/feed/news
- group: start
  title: ''
  type: Login
  url: https://www.causes.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.causes.com/feed/blog
- group: auth
  href: https://artifacts.apis.io/causes/security/causes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/causes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.causes.com/
- group: other
  href: https://artifacts.apis.io/causes/privacy/causes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/causes-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.causes.com/
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Causes is a technology-driven nonprofit platform that connects donors, volunteers, and organizations to create positive social impact. By aggregating data on charitable initiatives, Causes enables transparent giving, real-time tracking of contributions, and collaborative project management. The platform offers APIs for accessing cause listings, donation processing, volunteer coordination, and impact analytics, empowering developers to build applications that foster community engagement and measurable outcomes across a wide range of social sectors.
layout: provider
modified: '2026-10-22'
name: Causes
nav: Providers
network: true
overview: 'Causes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Donations, Volunteers, and Impact.


  Causes'' developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 37.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/causes/causes-2026-11-03T123524.png
security:
- kind: domain-security
  name: Causes Domain Security
  slug: causes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: causes
tags:
- Non-Profit
- Donations
- Volunteers
- Impact
website: https://www.causes.com/
---
