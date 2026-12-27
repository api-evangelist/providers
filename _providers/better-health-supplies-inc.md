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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Better Health Supplies
  name: Better Health API
  slug: better-health-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/better-health-supplies-inc/llms/better-health-supplies-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/better-health-supplies-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/better-health-supplies-inc/well-known/better-health-supplies-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/better-health-supplies-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/better-health-supplies-inc/hosts/better-health-supplies-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/better-health-supplies-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/better-health-supplies-inc/vendors/better-health-supplies-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/better-health-supplies-inc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinbetter.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinbetter.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://joinbetter.com/pages/press
- group: company
  title: ''
  type: Blog
  url: https://blog.joinbetter.com
- group: auth
  href: https://artifacts.apis.io/better-health-supplies-inc/security/better-health-supplies-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/better-health-supplies-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinbetter.com/
- group: commercial
  href: https://artifacts.apis.io/better-health-supplies-inc/terms/better-health-supplies-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/better-health-supplies-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/better-health-supplies-inc/privacy/better-health-supplies-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/better-health-supplies-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/better-health-supplies-inc/eligibility/better-health-supplies-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/better-health-supplies-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/better-health-supplies-inc/ai-preferences/better-health-supplies-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/better-health-supplies-inc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/better-health-supplies-inc/data-license/better-health-supplies-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/better-health-supplies-inc-data-license.yml
created: '2026-09-28'
description: Better Health Supplies, Inc. (Better Health) is a modern medical supply e‑commerce company that provides a wide range of products for diabetes, incontinence, urology, ostomy, and wound care. It operates an online storefront offering continuous glucose monitors, catheters, ostomy bags, and related accessories, serving both consumers and healthcare professionals across the United States.
image: http://joinbetter.com/cdn/shop/files/better-health-bg_1200x1200.png?v=1747645316
layout: provider
modified: '2026-09-28'
name: Better Health Supplies, Inc.
nav: Providers
network: true
overview: 'Better Health Supplies, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Supplies, E-Commerce, and Diabetes.


  Better Health Supplies, Inc.''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.7
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/better-health-supplies-inc/better-health-supplies-inc-2026-10-11T102014.png
security:
- kind: domain-security
  name: Better Health Supplies, Inc. Domain Security
  slug: better-health-supplies-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: better-health-supplies-inc
tags:
- Company
- Healthcare
- Medical Supplies
- E-Commerce
- Diabetes
- Urology
website: https://joinbetter.com/
---
