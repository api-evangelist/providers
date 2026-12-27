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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/brigit-com/plans/brigit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brigit-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/brigit-com/hosts/brigit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brigit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/brigit-com/vendors/brigit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brigit-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.hellobrigit.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.hellobrigit.com/press
- group: auth
  href: https://artifacts.apis.io/brigit-com/security/brigit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brigit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brigit.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.hellobrigit.com/learn
- group: operate
  title: ''
  type: Support
  url: https://help.hellobrigit.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellobrigit.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellobrigit.com/terms
- group: commercial
  href: https://artifacts.apis.io/brigit-com/terms/brigit-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brigit-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brigit-com/privacy/brigit-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brigit-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brigit-com/eligibility/brigit-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brigit-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brigit-com/ai-preferences/brigit-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brigit-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brigit-com/data-license/brigit-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brigit-com-data-license.yml
created: '2026-10-24'
description: Brigit is a fintech company offering cash advances, credit building, and financial management tools to help everyday Americans avoid overdraft fees, build credit, and save money. Their mobile app provides instant cash, credit builder, budgeting assistance, and personalized financial guidance, serving over 15 million users.
image: https://www.hellobrigit.com/wp-content/uploads/2023/09/BannerBackground-Credit-2.png
layout: provider
modified: '2026-10-24'
name: Brigit
nav: Providers
network: true
overview: 'Brigit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Personal Finance, Cash Advance, Credit Building, and Budgeting.


  Brigit''s developer surface includes documentation, support, and 14 more developer resources.'
plans:
- name: Brigit Plans Pricing
  plan_count: 3
  slug: brigit-com-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.37
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brigit-com/brigit-com-2026-11-03T122636.png
security:
- kind: domain-security
  name: Brigit Domain Security
  slug: brigit-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: brigit-com
tags:
- Fintech
- Personal Finance
- Cash Advance
- Credit Building
- Budgeting
website: https://brigit.com
---
