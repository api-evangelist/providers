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
api_count: 1
apis:
- description: InterWell Health does not appear to expose a public developer API. The website provides no developer documentation or machine‑readable contract.
  name: InterWell Health API
  slug: interwell-health-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.interwellhealth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.interwellhealth.com/privacy-center/
- group: company
  title: ''
  type: Newsroom
  url: https://www.interwellhealth.com/who-we-are/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.interwellhealth.com/who-we-are/leadership/
- group: other
  href: https://artifacts.apis.io/interwell-health/hosts/interwell-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/interwell-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/interwell-health/vendors/interwell-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/interwell-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/interwell-health/security/interwell-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interwell-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.interwellhealth.com
coverage:
  checked: '2026-12-23'
  detail: InterWell Health provides healthcare services and does not expose a public developer API.
  evidence:
  - status: 200
    url: https://www.interwellhealth.com
  reason: not-a-software-company
  state: none
created: '2026-12-04'
description: InterWell Health is a value‑based kidney care management company that partners with physicians and health plans to improve outcomes and reduce costs. It provides coordinated patient support, provider enablement, and advanced technology to identify health risks early, personalize care, and lower hospitalizations. The company’s mission is to reimagine healthcare through compassionate, data‑driven services that help patients live their best lives.
layout: provider
modified: '2026-12-04'
name: InterWell Health
nav: Providers
network: true
overview: InterWell Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Kidney Care, Value-Based Care, and Patient Support.
random_paper: 17
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.8
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/interwell-health/interwell-health-2026-12-08T221007.png
security:
- kind: domain-security
  name: InterWell Health Domain Security
  slug: interwell-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: interwell-health
tags:
- Company
- Healthcare
- Kidney Care
- Value-Based Care
- Patient Support
website: https://www.interwellhealth.com
---
