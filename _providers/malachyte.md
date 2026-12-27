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
- group: docs
  title: ''
  type: Documentation
  url: https://docs.malachyte.com/
- group: agent
  href: https://artifacts.apis.io/malachyte/well-known/malachyte-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/malachyte-well-known.yml
- group: other
  href: https://artifacts.apis.io/malachyte/hosts/malachyte-hosts.yml
  title: ''
  type: Hosts
  url: hosts/malachyte-hosts.yml
- group: other
  href: https://artifacts.apis.io/malachyte/vendors/malachyte-vendors.yml
  title: ''
  type: Vendors
  url: vendors/malachyte-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.malachyte.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.malachyte.com/get-started/headless
- group: auth
  href: https://artifacts.apis.io/malachyte/security/malachyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/malachyte-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.malachyte.com/
- group: company
  title: ''
  type: Blog
  url: https://www.malachyte.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.malachyte.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.malachyte.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/malachyte/terms/malachyte-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/malachyte-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/malachyte/privacy/malachyte-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/malachyte-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/malachyte/eligibility/malachyte-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/malachyte-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/malachyte/ai-preferences/malachyte-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/malachyte-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/malachyte/data-license/malachyte-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/malachyte-data-license.yml
created: '2026-10-24'
description: Malachyte provides a real‑time personalization platform that builds live shopper profiles from the first click, without requiring login or historical data. Backed by Gradient Ventures with a $10M seed round, the company helps retailers increase add‑to‑cart rates and conversion by delivering intent‑based product recommendations. Their solution integrates via APIs and SDKs to power continuous, intent‑driven experiences across e‑commerce sites.
image: https://www.malachyte.com/og/malachyte-share.png
layout: provider
modified: '2026-10-24'
name: Malachyte
nav: Providers
network: true
overview: 'Malachyte is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personalization, Retail, and Real-Time.


  Malachyte''s developer surface includes documentation, support, getting-started guide, engineering blog, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.47
  coverage:
    artifact_dirs: 14
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 39.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/malachyte/malachyte-2026-11-03T135300.png
security:
- kind: domain-security
  name: Malachyte Domain Security
  slug: malachyte-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: malachyte
tags:
- Company
- Personalization
- Retail
- Real-Time
website: https://www.malachyte.com/
---
