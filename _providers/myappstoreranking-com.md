---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
api_count: 1
apis:
- description: Read-only access to tracked apps, rankings, competitors and reports.
  name: My App Store Ranking API
  slug: my-app-store-ranking-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/myappstoreranking-com/plans/myappstoreranking-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myappstoreranking-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/myappstoreranking-com/conformance/myappstoreranking-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myappstoreranking-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myappstoreranking-com/well-known/myappstoreranking-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myappstoreranking-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/myappstoreranking-com/hosts/myappstoreranking-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myappstoreranking-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myappstoreranking-com/vendors/myappstoreranking-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myappstoreranking-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/myappstoreranking-com/authentication/myappstoreranking-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myappstoreranking-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/myappstoreranking-com/security/myappstoreranking-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myappstoreranking-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myappstoreranking.com/
- group: docs
  href: https://myappstoreranking.com/docs/mcp
  title: ''
  type: Documentation
  url: https://myappstoreranking.com/docs/mcp?utm_source=homepage&utm_medium=section&utm_campaign=mcp
- group: docs
  title: ''
  type: APIReference
  url: https://myappstoreranking.com/top-charts/peru/iphone/free/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://myappstoreranking.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myappstoreranking.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myappstoreranking.com/legal/terms
- group: company
  title: ''
  type: Newsroom
  url: https://myappstoreranking.com/top-charts/peru/iphone/free/news
created: '2026-11-18'
description: My App Store Ranking provides a platform to track and analyze app rankings across major app stores including Apple App Store, Google Play, and others. Users can monitor daily rank changes, receive alerts, and access competitor insights. The service offers free and paid plans, with features such as country‑level rankings, historical data, and AI‑driven notifications. Founded by Arnaud Dellinger of Rebels Productions, the company aims to help developers and marketers make data‑driven decisions to improve app visibility and performance.
image: https://myappstoreranking.com/img/og-image.png
layout: provider
modified: '2026-11-18'
name: My App Store Ranking
nav: Providers
network: true
overview: 'My App Store Ranking is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include App Ranking, Mobile Analytics, Competitor Intelligence, Artificial Intelligence, and Software-as-a-Service.


  My App Store Ranking''s developer surface includes authentication, documentation, API reference, pricing, and 10 more developer resources.'
plans:
- name: My App Store Ranking Plans Pricing
  plan_count: 2
  slug: myappstoreranking-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 21.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: My App Store Ranking Authentication
  slug: myappstoreranking-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: My App Store Ranking Domain Security
  slug: myappstoreranking-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: myappstoreranking-com
tags:
- App Ranking
- Mobile Analytics
- Competitor Intelligence
- Artificial Intelligence
- Software-as-a-Service
website: https://myappstoreranking.com/
---
