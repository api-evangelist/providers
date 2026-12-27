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
api_count: 1
apis:
- description: API for Vested Finance platform providing access to investment data and operations.
  name: Vested API
  slug: vested-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/vested-co-in/wsdl/vestedfinance_com_?wsdl.wsdl
  title: ''
  type: WSDL
  url: wsdl/vestedfinance_com_?wsdl.wsdl
- group: agent
  href: https://artifacts.apis.io/vested-co-in/llms/vested-co-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vested-co-in-llms.txt
- group: other
  href: https://artifacts.apis.io/vested-co-in/hosts/vested-co-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vested-co-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/vested-co-in/vendors/vested-co-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vested-co-in-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vested-co-in/security/vested-co-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vested-co-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vested.co.in/
- group: commercial
  title: ''
  type: Pricing
  url: https://vestedfinance.com/in/pricing/
- group: company
  title: ''
  type: Blog
  url: https://vestedfinance.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vestedfinance.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vestedfinance.com/legal/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.vestedfinance.com/portal/en/home
- group: commercial
  href: https://artifacts.apis.io/vested-co-in/terms/vested-co-in-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vested-co-in-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vested-co-in/privacy/vested-co-in-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vested-co-in-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vested-co-in/eligibility/vested-co-in-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vested-co-in-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vested-co-in/ai-preferences/vested-co-in-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vested-co-in-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vested-co-in/data-license/vested-co-in-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vested-co-in-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Documentation page https://vestedfinance.com/in/ returns HTML rendered by JavaScript with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://vestedfinance.com/in/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Vested Finance is a fintech platform that enables Indian investors to access global equities, ETFs, mutual funds, private market opportunities, and ESOP/RSU liquidity through a regulated, user-friendly interface. The service offers a single account to buy and hold international stocks, diversified portfolios, and manage tax-efficient investments, backed by partnerships with global custodians and compliance with Indian financial regulations. Vested aims to democratize global investing for retail investors, providing educational resources, low fees, and a seamless onboarding experience.
image: https://vested-wordpress-media-prod-in.s3.ap-south-1.amazonaws.com/wp-content/uploads/2025/11/14083935/logo-primary.svg
layout: provider
modified: '2026-10-29'
name: Vested
nav: Providers
network: true
overview: 'Vested is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Investment, Global Markets, India, and Platform.


  Vested''s developer surface includes pricing, engineering blog, support, and 13 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 15.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.76
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vested-co-in/vested-co-in-2026-11-03T145805.png
security:
- kind: domain-security
  name: Vested Domain Security
  slug: vested-co-in-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vested-co-in
tags:
- Fintech
- Investment
- Global Markets
- India
- Platform
website: https://vested.co.in/
---
