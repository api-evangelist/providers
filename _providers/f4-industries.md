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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/f4-industries/plans/f4-industries-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/f4-industries-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://f4.dev/trust
- group: other
  href: https://artifacts.apis.io/f4-industries/hosts/f4-industries-hosts.yml
  title: ''
  type: Hosts
  url: hosts/f4-industries-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://f4.dev/
- group: company
  title: ''
  type: Blog
  url: https://f4.dev/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.f4.dev/
- group: operate
  title: ''
  type: FAQ
  url: https://f4.dev/faq
- group: operate
  title: ''
  type: StatusPage
  url: https://f4.dev/status
- group: auth
  title: ''
  type: Security
  url: https://f4.dev/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://f4.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://f4.dev/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://f4.dev/cookies-policy
- group: other
  title: ''
  type: Downloads
  url: https://download.f4.dev/
- group: auth
  href: https://artifacts.apis.io/f4-industries/security/f4-industries-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/f4-industries-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/f4-industries/security/f4-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/f4-industries-domain-security.yml
created: '2026-12-16'
description: F4 Industries, Inc. builds an on-device analysis platform for engineering drawings. Teams import PDF and STEP drawing packages, which are processed locally, to validate GD&T against the ASME Y14.5 standard, run interface tolerance stack-ups, visualize datum reference frames and tolerance zones, generate redlined drawings, and produce FAIR-ready exports. It accepts files from NX, CATIA, SolidWorks, Creo, Fusion 360 and Onshape, and serves aerospace and defense programs (DDTC registered, ITAR capable, SOC 2 Type I). Backed by Y Combinator.
image: https://f4.dev/social/og-default-1200x630.png
layout: provider
modified: '2026-12-16'
name: F4 Industries
nav: Providers
network: true
overview: 'F4 Industries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering Drawings, GD&T, CAD, and Manufacturing.


  F4 Industries'' developer surface includes engineering blog, documentation, FAQ, and 12 more developer resources.'
plans:
- name: F4 Industries Plans Pricing
  plan_count: 2
  slug: f4-industries-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: F4 Industries Rate Limits
  slug: f4-industries-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 19.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: F4 Industries Domain Security
  slug: f4-industries-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: F4 Industries Trust Center
  slug: f4-industries-trust-center
  summary_line: SOC 2
slug: f4-industries
tags:
- Company
- Engineering Drawings
- GD&T
- CAD
- Manufacturing
- Aerospace and Defense
- Quality Inspection
website: https://f4.dev/
---
