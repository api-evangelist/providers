---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: Spriggy provides a family‑focused fintech platform with a mobile app for managing pocket‑money, prepaid cards, investing and phone plans.
  name: Spriggy API
  slug: spriggy-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/spriggy/plans/spriggy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spriggy-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/spriggy/hosts/spriggy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spriggy-hosts.yml
- group: other
  href: https://artifacts.apis.io/spriggy/vendors/spriggy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spriggy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spriggy.com.au/mobile/terms/
- group: start
  title: ''
  type: SignUp
  url: https://register.spriggy.com.au/sign_up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spriggy.com.au/mobile/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://spriggy.com.au/plans/
- group: auth
  href: https://artifacts.apis.io/spriggy/security/spriggy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spriggy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spriggy.com.au
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 301
    url: https://api.com.au/openapi.json
  - status: 404
    url: https://spriggy.com.au/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Spriggy is an Australian fintech platform that provides a family‑focused money‑management app, offering kid‑friendly pocket‑money accounts, prepaid cards, investing options and mobile phone plans. It aims to teach financial literacy while giving parents tools to allocate allowances, set savings goals, and monitor spending. The service includes a range of educational resources, compliance documents, and a mobile app available on iOS and Android.
image: https://www.spriggy.com.au/images/meta/og-default.png
layout: provider
modified: '2026-12-22'
name: Spriggy
nav: Providers
network: true
overview: 'Spriggy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Kids, Money Management, Investing, and Mobile.


  Spriggy''s developer surface includes signup flow, pricing, and 7 more developer resources.'
plans:
- name: Spriggy Plans Pricing
  plan_count: 3
  slug: spriggy-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spriggy Domain Security
  slug: spriggy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spriggy
tags:
- Fintech
- Kids
- Money Management
- Investing
- Mobile
website: https://spriggy.com.au
---
