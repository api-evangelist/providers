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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Lookback provides a platform for remote user research and offers a developer API (not publicly documented).
  name: Lookback API
  slug: lookback-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/lookback/plans/lookback-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lookback-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lookback/changelog/lookback-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lookback-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://lookback.com/compliance
- group: design
  href: https://artifacts.apis.io/lookback/conformance/lookback-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lookback-conformance.yml
- group: other
  href: https://artifacts.apis.io/lookback/hosts/lookback-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lookback-hosts.yml
- group: other
  href: https://artifacts.apis.io/lookback/vendors/lookback-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lookback-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lookback.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://lookback.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lookback.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lookback.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://lookback.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://blog.lookback.com/
- group: auth
  href: https://artifacts.apis.io/lookback/security/lookback-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lookback-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lookback/security/lookback-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lookback-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lookback.com
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.lookback.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Lookback provides a platform for remote user research, enabling teams to capture, analyze, and share user experience insights through video recordings, live sessions, and collaborative annotations. The service helps product, design, and research teams understand user behavior, iterate quickly, and improve product usability across web and mobile applications. Lookback’s tools integrate with popular design and project management workflows, offering secure storage, compliance features, and customizable research workflows for enterprises and startups alike.
image: https://lookback.com/__l5e/assets-v1/eb3d42bb-9302-47e9-834f-c4ca9206c579/Featured_Image_Social.png
layout: provider
modified: '2026-12-06'
name: Lookback
nav: Providers
network: true
overview: 'Lookback is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, UX, Research, Video, and Collaboration.


  Lookback''s developer surface includes changelog, signup flow, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Lookback Plans Pricing
  plan_count: 1
  slug: lookback-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 23.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lookback/lookback-2026-12-08T225313.png
security:
- kind: domain-security
  name: Lookback Domain Security
  slug: lookback-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lookback Trust Center
  slug: lookback-trust-center
  summary_line: SOC 2, GDPR
slug: lookback
tags:
- Company
- UX
- Research
- Video
- Collaboration
website: https://lookback.com
---
