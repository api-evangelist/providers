---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
- description: API documented on the Lifeable guides page, describing endpoints for tasks, reminders, budgeting, and habit tracking.
  name: Lifeable API
  slug: lifeable-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lifeable-co/plans/lifeable-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lifeable-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lifeable-co/well-known/lifeable-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lifeable-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/lifeable-co/hosts/lifeable-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lifeable-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/lifeable-co/vendors/lifeable-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lifeable-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lifeable.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lifeable.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lifeable.co/pricing
- group: start
  title: ''
  type: Login
  url: https://app.lifeable.co/login
- group: docs
  title: ''
  type: Documentation
  url: https://lifeable.co/guides
- group: company
  title: ''
  type: Blog
  url: https://lifeable.co/blog
- group: auth
  href: https://artifacts.apis.io/lifeable-co/security/lifeable-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifeable-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lifeable.co/
coverage:
  checked: '2026-11-15'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://lifeable.co/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Lifeable is an AI life organizer offering tasks, reminders, budgeting, family dates, travel planning, and habit tracking. Users can interact via Claude or ChatGPT, and the app integrates with Android and web platforms. It provides a free tier and aims to centralize personal data in one place.
image: https://lifeable.co/img/og.png
layout: provider
modified: '2026-11-15'
name: Lifeable
nav: Providers
network: true
overview: 'Lifeable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Life Organizer, Productivity, Finance, and Wellness.


  Lifeable''s developer surface includes pricing, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Lifeable Plans Pricing
  plan_count: 1
  slug: lifeable-co-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lifeable-co/lifeable-co-2026-12-08T224621.png
security:
- kind: domain-security
  name: Lifeable Domain Security
  slug: lifeable-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lifeable-co
tags:
- Artificial Intelligence
- Life Organizer
- Productivity
- Finance
- Wellness
website: https://lifeable.co/
---
