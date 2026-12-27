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
api_count: 1
apis:
- description: 'Web services API for CosmoLex legal practice management. Enables programmatic access to matters, time entries, billing, trust accounting, documents, and client data. Access is subject to a maximum of '
  name: CosmoLex API
  slug: cosmolex-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/cosmolex/security/cosmolex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cosmolex-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/cosmolex/refs/heads/main/plans/cosmolex-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/cosmolex/refs/heads/main/rate-limits/cosmolex-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/cosmolex/refs/heads/main/finops/cosmolex-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.cosmolex.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cosmolex.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.cosmolex.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.cosmolex.com/
- group: start
  title: ''
  type: Login
  url: https://law.cosmolex.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cosmolex.com/subscription-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cosmolex.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/cosmolex/terms/cosmolex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cosmolex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cosmolex/privacy/cosmolex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cosmolex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cosmolex/eligibility/cosmolex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cosmolex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cosmolex/data-license/cosmolex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cosmolex-data-license.yml
created: '2026-06-13'
description: CosmoLex is a cloud-based legal practice management platform that combines matter management, time tracking, billing, trust accounting, and client engagement in a single system. It provides a web services API for integrating matters, time entries, billing, trust accounting, and compliance workflows, subject to a per-user-license monthly call quota. CosmoLex serves solo practitioners and law firms up to 100 users and is designed to satisfy state bar trust accounting compliance requirements.
finops:
- has_sources: false
  method: generated
  name: CosmoLex Finops
  primary_unit: ''
  service_category: ''
  slug: cosmolex-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cosmolex.png
jsonld:
- class_count: 11
  name: Cosmolex Context
  property_count: 25
  slug: cosmolex-context
layout: provider
modified: '2026-06-13'
name: CosmoLex
nav: Providers
network: true
overview: 'CosmoLex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal, Law Practice Management, Matter Management, Billing, and Trust Accounting.


  The CosmoLex catalog on APIs.io includes 1 JSON-LD context.


  CosmoLex''s developer surface includes pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: CosmoLex Plans Pricing
  plan_count: 3
  slug: cosmolex-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: CosmoLex Rate Limits
  slug: cosmolex-rate-limits
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 26.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.27
  coverage:
    artifact_dirs: 13
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 26.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cosmolex/cosmolex-2026-06-20T175047.png
security:
- kind: domain-security
  name: CosmoLex Domain Security
  slug: cosmolex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cosmolex
tags:
- Legal
- Law Practice Management
- Matter Management
- Billing
- Trust Accounting
- Time Tracking
- Legal Compliance
- Legal Software
website: https://www.cosmolex.com/
---
