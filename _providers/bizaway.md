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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/bizaway/plans/bizaway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bizaway-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bizaway.com/en/security
- group: other
  href: https://artifacts.apis.io/bizaway/hosts/bizaway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bizaway-hosts.yml
- group: other
  href: https://artifacts.apis.io/bizaway/vendors/bizaway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bizaway-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bizaway.com/en/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.bizaway.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bizaway.com/en/privacy-cookie-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bizaway.com/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.bizaway.com/en/news
- group: company
  title: ''
  type: Blog
  url: https://www.bizaway.com/en/blog
- group: auth
  href: https://artifacts.apis.io/bizaway/security/bizaway-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bizaway-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bizaway/security/bizaway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bizaway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bizaway.com
- group: commercial
  href: https://artifacts.apis.io/bizaway/terms/bizaway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bizaway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bizaway/privacy/bizaway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bizaway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bizaway/compliance/bizaway-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bizaway-compliance.yml
- group: other
  href: https://artifacts.apis.io/bizaway/eligibility/bizaway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bizaway-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bizaway/data-license/bizaway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bizaway-data-license.yml
coverage:
  checked: '2026-09-29'
  detail: OpenAPI spec URLs on api.bizaway.com return HTTP 403, indicating authentication is required.
  evidence:
  - status: 403
    url: https://api.bizaway.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-09-29'
description: BizAway is a corporate travel management platform that centralizes booking, policy enforcement, and expense control for businesses. It combines powerful technology with 24/7 human support, offering multilingual assistance, automated travel policy rules, and comprehensive visibility over travel spend across teams, entities, and currencies. Trusted by over 2,000 companies, BizAway simplifies complex travel itineraries, provides real‑time support, and ensures compliance with regional regulations, making business travel efficient and cost‑effective.
image: https://cdn.prod.website-files.com/69e5de1a79f2fdb689c1d01c/6a1a4ffd81c60eedf17641aa_OG%20Image%20(1).jpg
layout: provider
modified: '2026-09-29'
name: BizAway
nav: Providers
network: true
overview: 'BizAway is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Software-as-a-Service, B2B, and Platform.


  BizAway''s developer surface includes pricing, engineering blog, and 16 more developer resources.'
plans:
- name: BizAway Plans Pricing
  plan_count: 2
  slug: bizaway-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 21.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.03
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 22.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bizaway/bizaway-2026-11-03T121812.png
security:
- kind: domain-security
  name: BizAway Domain Security
  slug: bizaway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BizAway Trust Center
  slug: bizaway-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, GDPR
slug: bizaway
tags:
- Company
- Travel
- Software-as-a-Service
- B2B
- Platform
website: https://www.bizaway.com
---
