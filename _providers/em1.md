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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/em1/hosts/em1-hosts.yml
  title: ''
  type: Hosts
  url: hosts/em1-hosts.yml
- group: other
  href: https://artifacts.apis.io/em1/vendors/em1-vendors.yml
  title: ''
  type: Vendors
  url: vendors/em1-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.em1.com/
- group: auth
  href: https://artifacts.apis.io/em1/security/em1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/em1-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://em1.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.em1.com
- group: docs
  title: ''
  type: Documentation
  url: https://em1.com/docs
- group: company
  title: ''
  type: Blog
  url: https://em1.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://em1.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://em1.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://em1.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.em1.com
- group: other
  href: https://artifacts.apis.io/em1/privacy/em1-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/em1-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/em1/ai-preferences/em1-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/em1-ai-preferences.yml
created: '2026-10-24'
description: EM1 provides AI‑powered tools for emergency management agencies, helping them modernize plans, ensure hazmat compliance, and streamline after‑action reporting. Trusted by county emergency management offices and universities, EM1 offers a secure, privacy‑first platform that integrates knowledge bases, resource queries, and automated documentation to keep responders prepared for both routine and crisis situations.
image: https://em1.com/images/7hn1Iry54AX7bpJUC9KpRFXFs.png
layout: provider
modified: '2026-10-24'
name: EM1
nav: Providers
network: true
overview: 'EM1 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Emergency Management, AI Tools, Safety, and Compliance.


  EM1''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/em1/em1-2026-11-03T131444.png
security:
- kind: domain-security
  name: EM1 Domain Security
  slug: em1-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: em1
tags:
- Company
- Emergency Management
- AI Tools
- Safety
- Compliance
website: https://em1.com/
---
