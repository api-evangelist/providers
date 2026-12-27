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
  href: https://artifacts.apis.io/exly/plans/exly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exly-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/exly/hosts/exly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exly-hosts.yml
- group: build
  href: https://artifacts.apis.io/exly/integrations/exly-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/exly-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/exly/vendors/exly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exly-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.exlyapp.com/
- group: company
  title: ''
  type: Website
  url: https://exlyapp.com/
- group: auth
  href: https://artifacts.apis.io/exly/security/exly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exly-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://exlyapp.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.exlyapp.com/support/home
- group: build
  title: ''
  type: Integrations
  url: https://exlyapp.com/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exlyapp.com/static/html/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exlyapp.com/static/html/privacy_policy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exly/
created: '2026-12-16'
description: 'Exly is a creator-commerce platform operated by MyScoot Tech Private Limited (India) that lets coaches, fitness trainers, dance choreographers, astrologers, consultants and digital marketers launch, manage and grow an online business: selling courses, workshops, webinars, classes, appointments and community memberships, taking payments, and running marketing such as WhatsApp broadcasting and affiliates. Backed by Y Combinator. No public developer API or API documentation was found on its site.'
image: https://lpcdn.exlyapp.com/lp/static/images/og_image.jpg
layout: provider
modified: '2026-12-16'
name: Exly
nav: Providers
network: true
overview: 'Exly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, E-Commerce, Online Courses, and Payments.


  Exly''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
plans:
- name: Exly Plans Pricing
  plan_count: 4
  slug: exly-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Exly Rate Limits
  slug: exly-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exly Domain Security
  slug: exly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: exly
tags:
- Company
- Creator Economy
- E-Commerce
- Online Courses
- Payments
- Scheduling
- Marketing
- Software-as-a-Service
website: https://exlyapp.com/
---
