---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/cafepress/security/cafepress-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cafepress-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/cafepress/hosts/cafepress-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cafepress-hosts.yml
- group: other
  href: https://artifacts.apis.io/cafepress/vendors/cafepress-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cafepress-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cafepress.com/p/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cafepress.com/p/privacy-notice
- group: start
  title: ''
  type: Login
  url: https://www.cafepress.com/secure/checkout/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cafepress
- group: auth
  href: https://artifacts.apis.io/cafepress/security/cafepress-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cafepress-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cafepress/security/cafepress-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cafepress-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cafepress.com/
- group: commercial
  href: https://artifacts.apis.io/cafepress/terms/cafepress-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cafepress-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cafepress/privacy/cafepress-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cafepress-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cafepress/eligibility/cafepress-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cafepress-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cafepress/ai-preferences/cafepress-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cafepress-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cafepress/data-license/cafepress-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cafepress-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: CafePress does not provide a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.cafepress.com/
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: CafePress is an online marketplace and print‑on‑demand platform that enables individuals and businesses to create, customize, and sell a wide range of merchandise, including apparel, accessories, home décor, and gifts. Users can upload designs, select products, and the company handles production, fulfillment, and shipping worldwide. Founded in 1999, CafePress serves millions of customers, offering tools for personal expression and brand promotion through custom products.
layout: provider
modified: '2026-10-28'
name: CafePress
nav: Providers
network: true
overview: CafePress is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Print on Demand, Custom Merchandise, and Online Marketplace.
plans:
- name: CafePress Plans Pricing
  plan_count: 0
  slug: cafepress-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: CafePress Rate Limits
  slug: cafepress-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.31
  coverage:
    artifact_dirs: 25
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CafePress Authentication
  slug: cafepress-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CafePress Domain Security
  slug: cafepress-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CafePress Vulnerability Disclosure
  slug: cafepress-vulnerability-disclosure
  summary_line: no policy recorded
slug: cafepress
tags:
- Company
- E-Commerce
- Print on Demand
- Custom Merchandise
- Online Marketplace
website: https://www.cafepress.com/
---
