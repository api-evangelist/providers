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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Brand protection API documented at Notolens guides page.
  name: Notolens API
  slug: notolens-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/notolens-com/plans/notolens-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notolens-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/notolens-com/security/notolens-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/notolens-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/notolens-com/authentication/notolens-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notolens-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/notolens-com/llms/notolens-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notolens-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/notolens-com/well-known/notolens-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/notolens-com-security.txt
- group: agent
  href: https://artifacts.apis.io/notolens-com/well-known/notolens-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notolens-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/notolens-com/hosts/notolens-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notolens-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/notolens-com/vendors/notolens-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notolens-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notolens.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notolens.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://notolens.com/pricing
- group: start
  title: ''
  type: Login
  url: https://notolens.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://notolens.com/guides
- group: auth
  href: https://artifacts.apis.io/notolens-com/security/notolens-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/notolens-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/notolens-com/security/notolens-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notolens-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notolens.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://notolens.com/mcp
  - status: 200
    url: https://notolens.com/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: notolens provides brand protection software that monitors new domain registrations across 1,570 TLDs, trademark registers, app stores and search ads, checking and explaining each match. It offers tools for AI agents and users to act on infringements, with pricing from $29/mo. The platform helps prevent brand impersonation and supports self‑guided takedown workflows.
image: https://notolens.com/_astro/og.DRUScWYi.png
layout: provider
modified: '2026-11-19'
name: notolens
nav: Providers
network: true
overview: 'notolens is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Brand Protection, Trademark Monitoring, Domain Monitoring, App Store Monitoring, and Ad Monitoring.


  notolens'' developer surface includes authentication, pricing, documentation, and 13 more developer resources.'
plans:
- name: notolens Plans Pricing
  plan_count: 2
  slug: notolens-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 23.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.4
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
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: notolens Authentication
  slug: notolens-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: notolens Domain Security
  slug: notolens-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: notolens Vulnerability Disclosure
  slug: notolens-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: notolens-com
tags:
- Brand Protection
- Trademark Monitoring
- Domain Monitoring
- App Store Monitoring
- Ad Monitoring
- AI Assessment
website: https://notolens.com/
---
