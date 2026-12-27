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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tugboat Logic is now OneTrust Certification Automation. Programmatic access, where available, is provided through the OneTrust developer platform. Legacy Tugboat Logic APIs are not separately document
  name: Tugboat Logic via OneTrust Developer Platform
  slug: onetrust-platform
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.onetrust.com/blog/
- group: other
  title: OneTrust
  type: ParentCompany
  url: https://apis.io/providers/onetrust/
- group: auth
  href: https://artifacts.apis.io/tugboat-logic/security/tugboat-logic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tugboat-logic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tugboat-logic/security/tugboat-logic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tugboat-logic-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tugboat-logic-inc
- group: company
  title: ''
  type: Website
  url: https://www.onetrust.com/products/certification-automation/
- group: other
  title: ''
  type: Developer
  url: https://developer.onetrust.com/
- group: commercial
  href: https://artifacts.apis.io/tugboat-logic/plans/tugboat-logic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tugboat-logic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tugboat-logic/rate-limits/tugboat-logic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tugboat-logic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tugboat-logic/finops/tugboat-logic-finops.yml
  title: ''
  type: FinOps
  url: finops/tugboat-logic-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.onetrust.com/integrations/
created: '2026-05-08'
description: Tugboat Logic is a security assurance and compliance automation platform acquired by OneTrust in 2021. It supports SOC 2, ISO 27001, HIPAA, GDPR, and NIST. As of 2024, the product has been rebranded under OneTrust's Certification Automation offering; legacy Tugboat Logic APIs are not publicly documented and integrations now flow through OneTrust's developer platform.
finops:
- has_sources: true
  method: generated
  name: Tugboat Logic Finops
  primary_unit: ''
  service_category: Compliance & Governance
  slug: tugboat-logic-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tugboat-logic.png
layout: provider
modified: '2026-10-06'
name: Tugboat Logic
nav: Providers
network: true
overview: 'Tugboat Logic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GRC, Compliance, SOC 2, ISO 27001, and Security.


  Tugboat Logic''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Tugboat Logic Plans Pricing
  plan_count: 1
  slug: tugboat-logic-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Tugboat Logic Rate Limits
  slug: tugboat-logic-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 11.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tugboat-logic/tugboat-logic-2026-06-20T195824.png
security:
- kind: domain-security
  name: Tugboat Logic Domain Security
  slug: tugboat-logic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Tugboat Logic Trust Center
  slug: tugboat-logic-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: tugboat-logic
tags:
- GRC
- Compliance
- SOC 2
- ISO 27001
- Security
website: https://www.onetrust.com/products/certification-automation/
---
