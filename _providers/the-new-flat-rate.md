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
api_count: 1
apis:
- description: Flat‑rate pricing platform API (no public machine‑readable specification found).
  name: The New Flat Rate API
  slug: the-new-flat-rate-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/the-new-flat-rate/plans/the-new-flat-rate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-new-flat-rate-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/the-new-flat-rate/hosts/the-new-flat-rate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the-new-flat-rate-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-new-flat-rate/vendors/the-new-flat-rate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/the-new-flat-rate-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://thenewflatrate.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheNewFlatRate
- group: auth
  href: https://artifacts.apis.io/the-new-flat-rate/security/the-new-flat-rate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-new-flat-rate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thenewflatrate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://thenewflatrate.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://thenewflatrate.com/help-desk
- group: company
  title: ''
  type: Blog
  url: https://thenewflatrate.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://thenewflatrate.com/contractor-pricing-plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thenewflatrate.com/member-user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thenewflatrate.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/the-new-flat-rate/terms/the-new-flat-rate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-new-flat-rate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-new-flat-rate/privacy/the-new-flat-rate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-new-flat-rate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-new-flat-rate/eligibility/the-new-flat-rate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-new-flat-rate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/the-new-flat-rate/ai-preferences/the-new-flat-rate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/the-new-flat-rate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/the-new-flat-rate/data-license/the-new-flat-rate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-new-flat-rate-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: The provider's website offers documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL files were found.
  evidence:
  - status: 200
    url: https://thenewflatrate.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: The New Flat Rate provides flat‑rate pricing software with built‑in menu options for HVAC, plumbing, electrical and chimney contractors. Its platform lets technicians present five service options on each job, enabling customers to choose the level of service while businesses increase ticket value and reduce pricing guesswork. The solution includes training, coaching and a suite of resources to help contractors grow profitably and streamline operations.
layout: provider
modified: '2026-10-28'
name: The New Flat Rate
nav: Providers
network: true
overview: 'The New Flat Rate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pricing, Software, Contractors, and HVAC.


  The New Flat Rate''s developer surface includes documentation, support, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: The New Flat Rate Plans Pricing
  plan_count: 1
  slug: the-new-flat-rate-plans-pricing
- name: The New Flat Rate Plans
  plan_count: 0
  slug: the-new-flat-rate-plans
random_paper: 37
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.24
  coverage:
    artifact_dirs: 17
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-new-flat-rate/the-new-flat-rate-2026-11-03T144545.png
security:
- kind: domain-security
  name: The New Flat Rate Domain Security
  slug: the-new-flat-rate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-new-flat-rate
tags:
- Company
- Pricing
- Software
- Contractors
- HVAC
website: https://thenewflatrate.com/
---
