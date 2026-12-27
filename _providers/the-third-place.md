---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/the-third-place/plans/the-third-place-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-third-place-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/the-third-place/hosts/the-third-place-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-third-place-hosts.yml
- group: build
  href: https://artifacts.apis.io/the-third-place/integrations/the-third-place-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/the-third-place-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/the-third-place/vendors/the-third-place-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-third-place-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-third-place/security/the-third-place-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-third-place-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thethirdplace.is/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thethirdplace.is/privacy-20201101.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thethirdplace.is/terms-20201101.pdf
- group: start
  title: ''
  type: Login
  url: https://thethirdplace.is/login/
- group: company
  title: ''
  type: About
  url: https://www.thethirdplace.is/our-story
coverage:
  checked: '2026-12-24'
  detail: The Third Place sells restaurant membership, subscription, events and online-shop software through its www.thethirdplace.is product pages and a logged-in web app; thethirdplace.is/docs, /llms.txt and /integrations all fall through to the app's catch-all shell and api.thethirdplace.is answers 404, so there is no developer program or published contract.
  evidence:
  - status: 200
    url: https://www.thethirdplace.is/
  - status: 200
    url: https://thethirdplace.is/docs
  - status: 404
    url: https://api.thethirdplace.is/
  - status: 404
    url: https://developers.thethirdplace.is/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: The Third Place (The Third Place, Inc.) is community software for local businesses, especially restaurants, wine bars and food makers, offering memberships, subscriptions such as wine clubs, ticketed events, an online shop, digital stamp cards and a marketing companion that imports guest lists from reservation and point-of-sale platforms. It is backed by Y Combinator. It publishes no public developer API, documentation or machine-readable contract.
layout: provider
modified: '2026-12-24'
name: The Third Place
nav: Providers
network: true
overview: The Third Place is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Hospitality, Membership, and Subscription.
plans:
- name: The Third Place Plans Pricing
  plan_count: 1
  slug: the-third-place-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: The Third Place Rate Limits
  slug: the-third-place-rate-limits
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Third Place Domain Security
  slug: the-third-place-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: the-third-place
tags:
- Company
- Restaurant
- Hospitality
- Membership
- Subscription
- Event
- Loyalty
- Local Business
website: https://www.thethirdplace.is/
---
