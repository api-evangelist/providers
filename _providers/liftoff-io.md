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
- group: agent
  href: https://artifacts.apis.io/liftoff-io/llms/liftoff-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liftoff-io-llms.txt
- group: other
  href: https://artifacts.apis.io/liftoff-io/hosts/liftoff-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liftoff-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/liftoff-io/vendors/liftoff-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liftoff-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://liftoff.ai/login/
- group: auth
  href: https://artifacts.apis.io/liftoff-io/security/liftoff-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liftoff-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liftoff.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://liftoff.ai/help/
- group: company
  title: ''
  type: Blog
  url: https://liftoff.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liftoff.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liftoff.ai/terms-of-service/
- group: commercial
  href: https://artifacts.apis.io/liftoff-io/terms/liftoff-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liftoff-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liftoff-io/privacy/liftoff-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liftoff-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liftoff-io/eligibility/liftoff-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liftoff-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/liftoff-io/ai-preferences/liftoff-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/liftoff-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/liftoff-io/data-license/liftoff-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liftoff-io-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable API spec was found.
  evidence:
  - status: 200
    url: https://liftoff.ai/help/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: Liftoff is a leading growth acceleration platform for the mobile industry, offering AI‑powered solutions for user acquisition, monetization, and programmatic advertising. Their platform helps marketers, agencies, DSPs, publishers, and mobile game developers acquire high‑quality users at scale, maximize earnings, and gain insights through products like Accelerate, Monetize, Vungle Exchange, Creative, and Intelligence.
image: https://www.liftoff.ai/wp-content/uploads/2025/01/B-Meta-Image-20240912-122239.jpg
layout: provider
modified: '2026-10-28'
name: Liftoff
nav: Providers
network: true
overview: 'Liftoff is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Advertising, Artificial Intelligence, and Growth.


  Liftoff''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 16.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.3
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liftoff-io/liftoff-io-2026-11-03T134854.png
security:
- kind: domain-security
  name: Liftoff Domain Security
  slug: liftoff-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: liftoff-io
tags:
- Company
- Mobile
- Advertising
- Artificial Intelligence
- Growth
website: https://liftoff.ai/
---
