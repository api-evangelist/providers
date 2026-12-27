---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/profit/conformance/profit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/profit-conformance.yml
- group: other
  href: https://artifacts.apis.io/profit/hosts/profit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/profit-hosts.yml
- group: other
  href: https://artifacts.apis.io/profit/vendors/profit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/profit-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://profit.com/resources/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://profit.com/resources/help-center
- group: start
  title: ''
  type: Sandbox
  url: https://profit.com/console/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://profit.com/resources/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://profit.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://profit.com/news/home
- group: operate
  title: ''
  type: ChangeLog
  url: https://profit.com/learning/release-notes
- group: company
  title: ''
  type: Blog
  url: https://profit.com/learning/blog
- group: auth
  href: https://artifacts.apis.io/profit/security/profit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/profit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://profit.com/
- group: commercial
  href: https://artifacts.apis.io/profit/terms/profit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/profit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/profit/privacy/profit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/profit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/profit/eligibility/profit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/profit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/profit/ai-preferences/profit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/profit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/profit/data-license/profit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/profit-data-license.yml
created: '2026-10-21'
description: Profit.com is a cloud‑based financial analytics platform that offers a suite of APIs enabling businesses to integrate real‑time profit‑and‑loss reporting, revenue forecasting, expense tracking, and KPI dashboards into their own applications. The service provides programmable access to transactional data, customizable reporting templates, and secure multi‑tenant architecture, helping companies automate financial insights and drive data‑driven decision making. Profit.com’s APIs are RESTful, support JSON payloads, and include comprehensive documentation for developers.
image: https://cdn.profit.com/static/profit/open-graph/og-image-home.jpg
layout: provider
modified: '2026-10-21'
name: Profit.com
nav: Providers
network: true
overview: 'Profit.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Analytics, and Software-as-a-Service.


  Profit.com''s developer surface includes support, sandbox, pricing, changelog, engineering blog, and 13 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 17.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 41.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/profit/profit-2026-11-03T141529.png
security:
- kind: domain-security
  name: Profit.com Domain Security
  slug: profit-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: profit
tags:
- Company
- Finance
- Analytics
- Software-as-a-Service
website: https://profit.com/
---
