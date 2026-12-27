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
- group: other
  href: https://artifacts.apis.io/xrates/hosts/xrates-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xrates-hosts.yml
- group: auth
  href: https://artifacts.apis.io/xrates/security/xrates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xrates-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://x-rates.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://x-rates.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://x-rates.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/xrates/terms/xrates-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xrates-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xrates/privacy/xrates-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xrates-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xrates/eligibility/xrates-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xrates-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xrates/ai-preferences/xrates-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xrates-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xrates/data-license/xrates-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xrates-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The provider's website does not offer any developer program or API documentation.
  evidence:
  - status: 200
    url: https://x-rates.com/
  reason: no-developer-program
  state: none
created: '2026-10-27'
description: X-Rates provides free foreign exchange rates and tools, including a currency conversion calculator, historical rates, graphs, and a monthly exchange rate average. The service offers up-to-date exchange data for a wide range of currencies, supporting developers and travelers with reliable API access to global currency information.
layout: provider
modified: '2026-10-27'
name: X-Rates
nav: Providers
network: true
overview: X-Rates is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Currency, and Exchange Rates.
random_paper: 23
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.13
  coverage:
    artifact_dirs: 12
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xrates/xrates-2026-11-03T150310.png
security:
- kind: domain-security
  name: X-Rates Domain Security
  slug: xrates-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xrates
tags:
- Company
- Finance
- Currency
- Exchange Rates
website: https://x-rates.com/
---
