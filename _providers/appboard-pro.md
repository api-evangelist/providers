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
api_count: 1
apis:
- description: Free REST API for product discovery.
  name: AppBoard API
  slug: appboard-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/appboard-pro/plans/appboard-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appboard-pro-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/appboard-pro/llms/appboard-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appboard-pro-llms.txt
- group: other
  href: https://artifacts.apis.io/appboard-pro/hosts/appboard-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appboard-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/appboard-pro/vendors/appboard-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appboard-pro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appboard.pro/terms/
- group: operate
  title: ''
  type: Support
  url: https://appboard.pro/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appboard.pro/privacy/
- group: start
  title: ''
  type: Login
  url: https://appboard.pro/login/
- group: auth
  href: https://artifacts.apis.io/appboard-pro/security/appboard-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appboard-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appboard.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://appboard.pro/api-docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://appboard.pro/pricing/
- group: commercial
  href: https://artifacts.apis.io/appboard-pro/terms/appboard-pro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appboard-pro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appboard-pro/privacy/appboard-pro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appboard-pro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appboard-pro/eligibility/appboard-pro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appboard-pro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/appboard-pro/ai-preferences/appboard-pro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/appboard-pro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/appboard-pro/data-license/appboard-pro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appboard-pro-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: API documentation page renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://appboard.pro/api-docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AppBoard is a free product discovery platform that helps creators launch, rank, and grow their software through community engagement. It offers a REST API for product discovery, allowing searches, trending data, and category vocabularies. The service provides free API keys, rate limits, and aims to surface great software without gatekeepers.
image: https://appboard.pro/og.png
layout: provider
modified: '2026-11-01'
name: AppBoard
nav: Providers
network: true
overview: 'AppBoard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Product Discovery, Free, and Community.


  AppBoard''s developer surface includes support, documentation, pricing, and 14 more developer resources.'
plans:
- name: AppBoard Plans Pricing
  plan_count: 4
  slug: appboard-pro-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 23.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.67
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appboard-pro/appboard-pro-2026-12-08T192455.png
security:
- kind: domain-security
  name: AppBoard Domain Security
  slug: appboard-pro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: appboard-pro
tags:
- Company
- Product Discovery
- Free
- Community
website: https://appboard.pro/
---
