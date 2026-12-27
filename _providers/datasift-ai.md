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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/datasift-ai/plans/datasift-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datasift-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/datasift-ai/llms/datasift-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datasift-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/datasift-ai/well-known/datasift-ai-intercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datasift-ai-intercom-security.txt
- group: auth
  href: https://artifacts.apis.io/datasift-ai/well-known/datasift-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datasift-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/datasift-ai/well-known/datasift-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datasift-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/datasift-ai/hosts/datasift-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datasift-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/datasift-ai/vendors/datasift-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datasift-ai-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.datasift.ai/
- group: auth
  href: https://artifacts.apis.io/datasift-ai/security/datasift-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datasift-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datasift.ai
- group: company
  title: ''
  type: Blog
  url: https://www.datasift.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datasift.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datasift.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datasift.ai/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/reisift/en/
- group: commercial
  href: https://artifacts.apis.io/datasift-ai/terms/datasift-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datasift-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datasift-ai/privacy/datasift-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datasift-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datasift-ai/eligibility/datasift-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datasift-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datasift-ai/ai-preferences/datasift-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datasift-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datasift-ai/data-license/datasift-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datasift-ai-data-license.yml
created: '2026-10-22'
description: DataSift provides a real‑estate data platform that aggregates, enriches, and delivers property‑related information to developers, marketers, and analysts. Their APIs enable access to property listings, transaction histories, market trends, and predictive analytics, helping users build applications for property search, valuation, and market intelligence. DataSift focuses on delivering high‑quality, up‑to‑date real‑estate data across multiple regions, with robust documentation and developer support.
layout: provider
modified: '2026-10-22'
name: Datasift
nav: Providers
network: true
overview: 'Datasift is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Data Platform, Marketing, and Analytics.


  Datasift''s developer surface includes documentation, engineering blog, pricing, support, and 16 more developer resources.'
plans:
- name: Datasift Plans Pricing
  plan_count: 3
  slug: datasift-ai-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.07
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 12.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Datasift Domain Security
  slug: datasift-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datasift-ai
tags:
- Real Estate
- Data Platform
- Marketing
- Analytics
website: https://www.datasift.ai
---
