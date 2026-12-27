---
access_model:
  confidence: high
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/steerd-io/rate-limits/steerd-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/steerd-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/steerd-io/plans/steerd-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/steerd-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/steerd-io/changelog/steerd-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/steerd-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/steerd-io/conventions/steerd-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/steerd-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/steerd-io/conventions/steerd-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/steerd-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/steerd-io/authentication/steerd-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/steerd-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/steerd-io/lifecycle/steerd-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/steerd-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/steerd-io/lifecycle/steerd-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/steerd-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/steerd-io/well-known/steerd-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/steerd-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/steerd-io/hosts/steerd-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/steerd-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.steerd.io/terms
- group: operate
  title: ''
  type: Support
  url: https://help.steerd.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.steerd.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.steerd.io/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://docs.steerd.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.steerd.io/quickstart
- group: auth
  href: https://artifacts.apis.io/steerd-io/security/steerd-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steerd-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://steerd.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.steerd.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://www.steerd.io/pricing
- group: other
  title: ''
  type: Features
  url: https://www.steerd.io/features
coverage:
  checked: '2026-11-26'
  detail: Documentation is a JavaScript-rendered site with no machine‑readable OpenAPI spec accessible via GET.
  evidence:
  - status: 200
    url: https://docs.steerd.io/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Steerd provides an all‑in‑one platform for freelancers and small businesses, combining CRM, CV management, time tracking, travel expense logging, and invoicing. The tool lets users manage client relationships, store candidate resumes, track project hours, record trips, and generate invoices in a unified interface, streamlining administrative workflows and improving billing accuracy.
image: https://www.steerd.io/opengraph-image-35z9bs?6f70c1f465669967
layout: provider
modified: '2026-11-26'
name: Steerd
nav: Providers
network: true
overview: 'Steerd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, Invoicing, Time Tracking, Freelancers, and Small Business.


  Steerd''s developer surface includes changelog, authentication, support, API reference, getting-started guide, documentation, pricing, and 14 more developer resources.'
plans:
- name: Steerd Plans Pricing
  plan_count: 4
  slug: steerd-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Steerd Rate Limits
  slug: steerd-io-rate-limits
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 30.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 51.0
    catalog_earned_first_party: 24.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 48.2
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    mcp: unknown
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
security:
- kind: authentication
  name: Steerd Authentication
  slug: steerd-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Steerd Domain Security
  slug: steerd-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: steerd-io
tags:
- CRM
- Invoicing
- Time Tracking
- Freelancers
- Small Business
website: https://steerd.io/
---
