---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: Mainline provides a project management platform with continuous delivery features.
  name: Mainline API
  slug: mainline-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mainline-dev/plans/mainline-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mainline-dev-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mainline-dev/authentication/mainline-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mainline-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/mainline-dev/llms/mainline-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mainline-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/mainline-dev/hosts/mainline-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mainline-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mainline-dev/vendors/mainline-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mainline-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mainline.dev/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://mainline.dev/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mainline.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mainline.dev/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://mainline.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://mainline.dev/docs/coding-agents
- group: auth
  href: https://artifacts.apis.io/mainline-dev/security/mainline-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mainline-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mainline.dev/
coverage:
  checked: '2026-11-17'
  detail: OpenAPI URL returned an HTML login page, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://mainline.dev/openapi.json
  reason: partner-login
  state: gated
created: '2026-11-17'
description: Mainline provides a project management platform built around continuous delivery principles. It eliminates ticket admin overhead, offering small story limits, work‑in‑progress constraints, and pipeline‑driven deploy reporting. Founded by Nat Young, the tool targets teams seeking fast, safe delivery without traditional backlog clutter, integrating directly with CI pipelines to surface real‑time flow metrics and inventory tracking.
image: https://mainline.dev/og-image.png
layout: provider
modified: '2026-11-17'
name: Mainline
nav: Providers
network: true
overview: 'Mainline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management, Continuous Delivery, DevOps, and Software-as-a-Service.


  Mainline''s developer surface includes authentication, signup flow, pricing, documentation, getting-started guide, and 8 more developer resources.'
plans:
- name: Mainline Plans Pricing
  plan_count: 2
  slug: mainline-dev-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 23.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.77
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 23.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/mainline-dev/mainline-dev-2026-12-08T225825.png
security:
- kind: authentication
  name: Mainline Authentication
  slug: mainline-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mainline Domain Security
  slug: mainline-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mainline-dev
tags:
- Company
- Project Management
- Continuous Delivery
- DevOps
- Software-as-a-Service
website: https://mainline.dev/
---
