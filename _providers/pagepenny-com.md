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
- description: Templated PDF and image generation API.
  name: PagePenny API
  slug: pagepenny-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pagepenny-com/plans/pagepenny-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagepenny-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pagepenny-com/conformance/pagepenny-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagepenny-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagepenny-com/llms/pagepenny-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagepenny-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pagepenny-com/hosts/pagepenny-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagepenny-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagepenny-com/vendors/pagepenny-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagepenny-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://pagepenny.com/login
- group: auth
  href: https://artifacts.apis.io/pagepenny-com/security/pagepenny-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagepenny-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagepenny.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pagepenny.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pagepenny.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagepenny.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagepenny.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pagepenny.com/tools
- group: commercial
  href: https://artifacts.apis.io/pagepenny-com/terms/pagepenny-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pagepenny-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pagepenny-com/privacy/pagepenny-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pagepenny-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pagepenny-com/eligibility/pagepenny-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pagepenny-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pagepenny-com/ai-preferences/pagepenny-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pagepenny-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pagepenny-com/data-license/pagepenny-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pagepenny-com-data-license.yml
created: '2026-10-30'
description: PagePenny provides a low‑cost PDF and image generation API that renders templates into PDFs, PNGs, and social images for a penny per render. Users can send JSON data with a chosen template to receive invoices, receipts, reports, or custom graphics instantly via a simple HTTP POST. The service offers a free tier with 100 renders per month and paid usage at $0.01 per render. Documentation, pricing, and a live demo are available on the site, and an API key can be obtained after login.
image: https://pagepenny.com/og.png
layout: provider
modified: '2026-10-30'
name: pagepenny-com
nav: Providers
network: true
overview: 'pagepenny-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Templates, Developers, and Automation.


  pagepenny-com''s developer surface includes documentation, pricing, and 16 more developer resources.'
plans:
- name: pagepenny-com Plans Pricing
  plan_count: 1
  slug: pagepenny-com-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 24.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.01
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pagepenny-com/pagepenny-com-2026-11-03T140848.png
security:
- kind: domain-security
  name: pagepenny-com Domain Security
  slug: pagepenny-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pagepenny-com
tags:
- Templates
- Developers
- Automation
website: https://pagepenny.com/
---
