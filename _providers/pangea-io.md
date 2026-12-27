---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- description: Full Stack FX Management API providing endpoints for foreign exchange risk management.
  name: Pangea API
  slug: pangea-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pangea-io/plans/pangea-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pangea-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pangea-io/hosts/pangea-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pangea-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pangea-io/vendors/pangea-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pangea-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pangea.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pangea.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pangea.io/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pangea.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pangea.io/
- group: auth
  href: https://artifacts.apis.io/pangea-io/security/pangea-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pangea-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pangea.io/
- group: commercial
  href: https://artifacts.apis.io/pangea-io/terms/pangea-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pangea-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pangea-io/eligibility/pangea-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pangea-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pangea-io/ai-preferences/pangea-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pangea-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pangea-io/data-license/pangea-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pangea-io-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://docs.pangea.io/mcp
  - status: 200
    url: https://www.pangea.io/
  reason: partner-login
  state: gated
created: '2026-10-26'
description: Pangea provides a powerful financial risk management platform built by treasury and trading veterans to reduce FX volatility, improve transparency, and lower total cost of ownership. Their AI‑powered foreign exchange hedging solutions help enterprises mitigate currency risk, automate hedging strategies, and gain real‑time insights across global markets.
image: https://cdn.prod.website-files.com/63ab4ce341b0cab2cbe22132/640b5e5c97b40f170e67bdc9_pangea-seo-image-2023-03-10.jpg
layout: provider
modified: '2026-10-26'
name: Pangea
nav: Providers
network: true
overview: 'Pangea is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Risk Management, FX Hedging, and Artificial Intelligence.


  Pangea''s developer surface includes pricing, documentation, and 12 more developer resources.'
plans:
- name: Pangea Plans Pricing
  plan_count: 1
  slug: pangea-io-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pangea-io/pangea-io-2026-11-03T140911.png
security:
- kind: domain-security
  name: Pangea Domain Security
  slug: pangea-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pangea-io
tags:
- Company
- Finance
- Risk Management
- FX Hedging
- Artificial Intelligence
website: https://www.pangea.io/
---
