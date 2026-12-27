---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/frontdesko-app/plans/frontdesko-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frontdesko-app-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://frontdesko.app/security
- group: agent
  href: https://artifacts.apis.io/frontdesko-app/llms/frontdesko-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontdesko-app-llms.txt
- group: other
  href: https://artifacts.apis.io/frontdesko-app/hosts/frontdesko-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontdesko-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/frontdesko-app/vendors/frontdesko-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frontdesko-app-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://frontdesko.app/signup
- group: auth
  title: ''
  type: Security
  url: https://frontdesko.app/security
- group: auth
  href: https://artifacts.apis.io/frontdesko-app/security/frontdesko-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/frontdesko-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/frontdesko-app/security/frontdesko-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontdesko-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frontdesko.app/
- group: docs
  title: ''
  type: Documentation
  url: https://frontdesko.app/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://frontdesko.app/demo
- group: commercial
  title: ''
  type: Pricing
  url: https://frontdesko.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://frontdesko.app/blog
- group: operate
  title: ''
  type: Support
  url: https://frontdesko.app/help
- group: operate
  title: ''
  type: StatusPage
  url: https://frontdesko.app/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frontdesko.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frontdesko.app/privacy
created: '2026-11-08'
description: Frontdesko provides a simple, free, modern hotel management software platform for independent hotels, resorts, boutique hotels, hostels, serviced apartments, and vacation rentals. The cloud‑based PMS includes reservations, front‑desk operations, housekeeping, billing, channel management with 200+ OTA integrations, AI‑assistant for staff queries, and transparent pricing with no hidden fees. It aims to streamline hotel operations, improve guest experience, and support growth across multiple countries and currencies.
image: https://frontdesko.app/assets/images/og-image.jpg?v=20260901
layout: provider
modified: '2026-11-08'
name: Frontdesko
nav: Providers
network: true
overview: 'Frontdesko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hotels, Management, PMS, Software-as-a-Service, and Hospitality.


  Frontdesko''s developer surface includes signup flow, documentation, getting-started guide, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: Frontdesko Plans Pricing
  plan_count: 4
  slug: frontdesko-app-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 29.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frontdesko-app/frontdesko-app-2026-12-08T210859.png
security:
- kind: domain-security
  name: Frontdesko Domain Security
  slug: frontdesko-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Frontdesko Trust Center
  slug: frontdesko-app-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: frontdesko-app
tags:
- Hotels
- Management
- PMS
- Software-as-a-Service
- Hospitality
website: https://frontdesko.app/
---
