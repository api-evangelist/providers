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
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/expent-inc/llms/expent-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/expent-inc-llms.txt
- group: other
  href: https://artifacts.apis.io/expent-inc/hosts/expent-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/expent-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/expent-inc/vendors/expent-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/expent-inc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hyperproof.io/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://hyperproof.io/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hyperproof.io/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://community.hyperproof.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.expent.ai/
- group: auth
  href: https://artifacts.apis.io/expent-inc/security/expent-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expent-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.expent.ai/
- group: company
  title: ''
  type: Newsroom
  url: https://hyperproof.io/resource/hyperproof-acquires-expent-ai/
created: '2026-12-16'
description: Expent (Expent Inc, operating as Expent.ai) is a Y Combinator-backed, AI-native platform for vendor lifecycle management, vendor assurance and third-party risk management (TPRM), automating vendor risk assessments and centralizing third-party risk data. In October 2025 Expent.ai was acquired by Hyperproof, the enterprise GRC platform; expent.ai now redirects to Hyperproof's third-party risk management product page, and the Expent web application remains at app.expent.ai. No public API documentation for Expent was found.
image: https://app.expent.ai/logo.svg
layout: provider
modified: '2026-12-16'
name: Expent
nav: Providers
network: true
overview: 'Expent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Third-Party Risk Management, Vendor Management, Compliance, and GRC.


  Expent''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: Expent Plans Pricing
  plan_count: 0
  slug: expent-inc-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Expent Rate Limits
  slug: expent-inc-rate-limits
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 14.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Expent Domain Security
  slug: expent-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: expent-inc
tags:
- Company
- Third-Party Risk Management
- Vendor Management
- Compliance
- GRC
- Artificial Intelligence
- Y Combinator
website: https://www.expent.ai/
---
