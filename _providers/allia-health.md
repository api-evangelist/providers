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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/allia-health/plans/allia-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allia-health-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/allia-health/conformance/allia-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allia-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/allia-health/hosts/allia-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allia-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/allia-health/integrations/allia-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/allia-health-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.allia.health/article/getting-started-with-the-allia-calendar
- group: auth
  href: https://artifacts.apis.io/allia-health/security/allia-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allia-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allia.health/
- group: company
  title: ''
  type: About
  url: https://allia.health/about
- group: company
  title: ''
  type: Blog
  url: https://allia.health/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.allia.health/
- group: operate
  title: ''
  type: Support
  url: https://support.allia.health/
- group: auth
  title: ''
  type: Security
  url: https://help.allia.health/collection/security
- group: operate
  title: ''
  type: Contact
  url: https://allia.health/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.allia.health/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.allia.health/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allia.health/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allia.health/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alliahealth/
created: '2026-12-09'
description: 'Allia Health (styled "Allia" on allia.health) builds an operating system for behavioral health practices: one connected platform covering client intake, care documentation, billing and practice management for independent mental health clinics, plus a provider network for health plans, a patient portal and a therapy worksheets library. Backed by Y Combinator. No public developer API or API documentation was found on its site.'
image: https://framerusercontent.com/images/8RLyA49T7l3p8paScO1pzQ08nhw.png
layout: provider
modified: '2026-12-09'
name: Allia Health
nav: Providers
network: true
overview: 'Allia Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Behavioral Health, Mental Health, and Practice Management.


  Allia Health''s developer surface includes getting-started guide, engineering blog, support, signup flow, and 14 more developer resources.'
plans:
- name: Allia Health Plans Pricing
  plan_count: 2
  slug: allia-health-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Allia Health Rate Limits
  slug: allia-health-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 12.1
      score: 16.4
      weight: 0.15
    base: 18.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Allia Health Domain Security
  slug: allia-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allia-health
tags:
- Company
- Healthcare
- Behavioral Health
- Mental Health
- Practice Management
- Medical Billing
- Clinical Documentation
website: https://allia.health/
---
