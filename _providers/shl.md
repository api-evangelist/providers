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
  href: https://artifacts.apis.io/shl/llms/shl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shl-llms.txt
- group: other
  href: https://artifacts.apis.io/shl/hosts/shl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shl-hosts.yml
- group: other
  href: https://artifacts.apis.io/shl/vendors/shl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shl-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shl.com/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shl.com/legal/privacy/
- group: start
  title: ''
  type: Login
  url: https://www.shl.com:443/login/
- group: auth
  href: https://artifacts.apis.io/shl/security/shl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shl.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.shl.com/
- group: company
  title: ''
  type: Blog
  url: https://www.shl.com/resources/by-type/blog/
- group: commercial
  href: https://artifacts.apis.io/shl/terms/shl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shl/privacy/shl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shl/eligibility/shl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shl/ai-preferences/shl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shl/data-license/shl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shl-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: Main website serves HTML that requires JavaScript to access any API documentation.
  evidence:
  - status: 200
    url: https://www.shl.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: SHL (formerly CEB) is a global leader in people science, providing talent assessment, development, and analytics solutions. Their platform helps organizations hire, develop, and retain talent through psychometric tests, simulations, and data-driven insights. SHL serves enterprises worldwide across industries, offering tools for talent acquisition, talent management, and workforce planning.
image: https://www.shl.com/assets/logos/shl-logo-500x500-v2.png
layout: provider
modified: '2026-10-27'
name: SHL
nav: Providers
network: true
overview: 'SHL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Talent Assessment, People Science, HR Technology, and Workforce Analytics.


  SHL''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.72
  coverage:
    artifact_dirs: 17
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
  previous_composite: 15.7
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/shl/shl-2026-11-03T143134.png
security:
- kind: domain-security
  name: SHL Domain Security
  slug: shl-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: shl
tags:
- Company
- Talent Assessment
- People Science
- HR Technology
- Workforce Analytics
website: https://shl.com/
---
