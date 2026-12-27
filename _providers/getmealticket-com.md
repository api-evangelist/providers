---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: served
    cli: false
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Meal Ticket provides API endpoints for its TrackMax+ platform, but no machine‑readable contract was found.
  name: Meal Ticket API
  slug: meal-ticket-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/getmealticket-com/llms/getmealticket-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getmealticket-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getmealticket-com/well-known/getmealticket-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getmealticket-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getmealticket-com/hosts/getmealticket-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getmealticket-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getmealticket-com/vendors/getmealticket-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getmealticket-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mealticket.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mealticket.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/getmealticket-com/security/getmealticket-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmealticket-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmealticket.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mealticket.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.mealticket.com/support
- group: company
  title: ''
  type: About
  url: https://www.mealticket.com/about
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mealticket.com/get-a-demo
- group: start
  title: ''
  type: SignUp
  url: https://www.mealticket.com/demo
- group: start
  title: ''
  type: Login
  url: https://login.mealticket.com/
- group: commercial
  href: https://artifacts.apis.io/getmealticket-com/terms/getmealticket-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getmealticket-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getmealticket-com/privacy/getmealticket-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getmealticket-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getmealticket-com/eligibility/getmealticket-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getmealticket-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/getmealticket-com/data-license/getmealticket-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getmealticket-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: All attempted OpenAPI spec URLs on api.getmealticket.com returned redirects to www.mealticket.com and ultimately 404, with no machine‑readable API documentation found.
  evidence:
  - status: 302
    url: https://api.getmealticket.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Meal Ticket provides an end‑to‑end profitability management platform for foodservice distributors, suppliers, and restaurants. Their TrackMax+ solution helps businesses optimize pricing, rebates, and margins across the supply chain, delivering real‑time analytics and actionable insights to improve financial performance.
image: https://cdn.prod.website-files.com/69bb9bea9c683b00952f085d/69bbbd9b487f6dacf569a385_main_logo.svg
layout: provider
modified: '2026-10-29'
name: Meal Ticket
nav: Providers
network: true
overview: 'Meal Ticket is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Service, Profitability, Software-as-a-Service, and B2B.


  Meal Ticket''s developer surface includes engineering blog, support, getting-started guide, signup flow, and 14 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.41
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getmealticket-com/getmealticket-com-2026-11-03T132727.png
security:
- kind: authentication
  name: Meal Ticket Authentication
  slug: getmealticket-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Meal Ticket Domain Security
  slug: getmealticket-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getmealticket-com
tags:
- Company
- Food Service
- Profitability
- Software-as-a-Service
- B2B
website: https://getmealticket.com/
---
