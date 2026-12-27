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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The backend API behind Rivia''s embeddable tours, checklists, banners, changelog and feedback widgets: fetching tour and checklist configuration, tracking user progress, identifying users, publishing c'
  name: Rivia API
  slug: rivia-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/riviaai/plans/riviaai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riviaai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/riviaai/components/riviaai-components.yml
  title: ''
  type: Components
  url: components/riviaai-components.yml
- group: design
  href: https://artifacts.apis.io/riviaai/conventions/riviaai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/riviaai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/riviaai/authentication/riviaai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/riviaai-authentication.yml
- group: other
  href: https://artifacts.apis.io/riviaai/hosts/riviaai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/riviaai-hosts.yml
- group: build
  href: https://artifacts.apis.io/riviaai/integrations/riviaai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/riviaai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/riviaai/vendors/riviaai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/riviaai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://rivia.ai
- group: auth
  href: https://artifacts.apis.io/riviaai/security/riviaai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riviaai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dashboard.rivia.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://rivia.ai/pricing
- group: other
  title: ''
  type: Features
  url: https://rivia.ai/features
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.rivia.ai/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.rivia.ai/
- group: operate
  title: ''
  type: HelpCenter
  url: https://rivia.hippochat.io/#/
- group: operate
  title: ''
  type: ChangeLog
  url: https://testing.rivia.ai/users/changelog
created: '2026-12-23'
description: Rivia.ai is a no-code product growth platform, powered by Jungleworks, for building interactive product demos, guided product tours, onboarding checklists, in-app banners and announcements, changelogs and feedback boards. Developers embed these surfaces in React, Next.js, Angular, Vue, Flutter Web or vanilla JavaScript apps through the first-party rivia npm module, which loads workspace configuration and tracks user progress against Rivia's backend API, and can trigger custom events that complete checklist items automatically.
image: https://rivia.ai/assets/rivia-logo-Dndr328x.svg
layout: provider
modified: '2026-12-23'
name: Rivia.ai
nav: Providers
network: true
overview: 'Rivia.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Product Tours, User Onboarding, Interactive Demos, and Product Management.


  Rivia.ai''s developer surface includes authentication, documentation, pricing, signup flow, changelog, and 11 more developer resources.'
plans:
- name: Rivia.ai Plans Pricing
  plan_count: 9
  slug: riviaai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Rivia.ai Rate Limits
  slug: riviaai-rate-limits
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 22.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rivia.ai Authentication
  slug: riviaai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rivia.ai Domain Security
  slug: riviaai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: riviaai
tags:
- Company
- Product Tours
- User Onboarding
- Interactive Demos
- Product Management
- Changelog
- Feedback
- Digital Adoption
- Software-as-a-Service
website: https://rivia.ai
---
