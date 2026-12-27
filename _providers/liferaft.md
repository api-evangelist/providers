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
- description: Liferaft provides a health benefits platform; documentation is available at the Guides page.
  name: Liferaft API
  slug: liferaft-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/liferaft/plans/liferaft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liferaft-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/liferaft/hosts/liferaft-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liferaft-hosts.yml
- group: other
  href: https://artifacts.apis.io/liferaft/vendors/liferaft-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liferaft-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.liferaft.co/user/login/
- group: docs
  title: ''
  type: Documentation
  url: https://blog.liferaft.co/guides
- group: auth
  href: https://artifacts.apis.io/liferaft/security/liferaft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liferaft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.liferaft.co/
- group: company
  title: ''
  type: Blog
  url: https://blog.liferaft.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.liferaft.co/company/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liferaft.co/company/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liferaft.co/company/privacy/
- group: commercial
  href: https://artifacts.apis.io/liferaft/terms/liferaft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liferaft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liferaft/privacy/liferaft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liferaft-privacy-policy.yml
coverage:
  checked: '2026-10-12'
  detail: Guides page renders via JavaScript, no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://blog.liferaft.co/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-12'
description: Liferaft provides flexible and affordable health benefits for individuals and employers, supplementing existing coverage with affordable options. Their platform offers easy enrollment, comprehensive plan options, and tools to manage health benefits, aiming to protect users when they need it most. Liferaft aims to simplify health benefit administration and improve access to care.
image: https://www.liferaft.co/static/img/logos/liferaft_horizontallogo_pink.svg
layout: provider
modified: '2026-10-12'
name: Liferaft
nav: Providers
network: true
overview: 'Liferaft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Benefits, Insurance, and Software-as-a-Service.


  Liferaft''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Liferaft Plans Pricing
  plan_count: 4
  slug: liferaft-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 19.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.77
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 18.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liferaft/liferaft-2026-11-03T134855.png
security:
- kind: domain-security
  name: Liferaft Domain Security
  slug: liferaft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liferaft
tags:
- Company
- Health
- Benefits
- Insurance
- Software-as-a-Service
website: https://www.liferaft.co/
---
