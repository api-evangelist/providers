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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/zizzl-health/well-known/zizzl-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zizzl-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/zizzl-health/hosts/zizzl-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zizzl-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/zizzl-health/vendors/zizzl-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zizzl-health-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.termly.io/
- group: auth
  href: https://artifacts.apis.io/zizzl-health/security/zizzl-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zizzl-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zizzlhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://zizzlhealth.com/ichra-insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zizzlhealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://app.termly.io/policy-viewer/policy.html?policyUUID=834e242c-caf7-4b17-8995-0ba4d33d8c60
- group: commercial
  href: https://artifacts.apis.io/zizzl-health/terms/zizzl-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zizzl-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zizzl-health/privacy/zizzl-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zizzl-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zizzl-health/eligibility/zizzl-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zizzl-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zizzl-health/ai-preferences/zizzl-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zizzl-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zizzl-health/data-license/zizzl-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zizzl-health-data-license.yml
created: '2026-10-21'
description: Zizzl Health provides an Individual Coverage Health Reimbursement Arrangement (ICHRA) administration service that enables employers to set budgeted contributions for employee‑selected individual health coverage. The platform is built for brokers, who remain central to the employer‑broker‑employee relationship, and includes enrollment, reimbursement, reporting, and payroll connectivity tools.
layout: provider
modified: '2026-10-21'
name: Zizzl Health
nav: Providers
network: true
overview: 'Zizzl Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Telehealth, Remote Monitoring, AI Analytics, and Healthcare API.


  Zizzl Health''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 13.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.31
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zizzl-health/zizzl-health-2026-11-03T150534.png
security:
- kind: domain-security
  name: Zizzl Health Domain Security
  slug: zizzl-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zizzl-health
tags:
- Health
- Telehealth
- Remote Monitoring
- AI Analytics
- Healthcare API
- Company
website: https://zizzlhealth.com/
---
