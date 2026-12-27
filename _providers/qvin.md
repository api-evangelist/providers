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
- group: auth
  href: https://artifacts.apis.io/qvin/security/qvin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qvin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qvin.com
- group: operate
  title: ''
  type: Support
  url: https://support.qvin.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.qvin.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://consents.qvin.com/236d24d6-9739-46aa-ae90-990bd45fd38c
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qvin.com/terms-of-use-website/
- group: company
  title: ''
  type: Careers
  url: http://qvin.weebly.com/
- group: commercial
  href: https://artifacts.apis.io/qvin/terms/qvin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qvin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qvin/eligibility/qvin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qvin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/qvin/data-license/qvin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qvin-data-license.yml
created: '2026-07-17'
description: Qvin is a women's health diagnostics company that develops the Q-Pad, described as the first and only FDA-cleared diagnostic menstrual pad, enabling non-invasive at-home health screening from menstrual blood. The company analyzes collected samples in its CLIA-certified laboratory to test biomarkers for conditions such as diabetes (A1c), and is researching screening for cervical cancer, endometriosis, sexually transmitted infections, and uterine fibroids. Qvin operates as a consumer and clinical diagnostics provider rather than a developer platform, and does not currently publish a public API, SDKs, or developer documentation. This profile was added to the API Evangelist network as a portfolio company of Version One Ventures.
image: https://qvin.com/wp-content/uploads/2023/01/qvin-logo.png
layout: provider
modified: '2026-07-20'
name: Qvin
nav: Providers
network: true
overview: 'Qvin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Diagnostics, Women''s Health, and Medical Devices.


  Qvin''s developer surface includes support and 9 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qvin/qvin-2026-09-02T152724.png
security:
- kind: domain-security
  name: Qvin Domain Security
  slug: qvin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: qvin
tags:
- Company
- Health
- Diagnostics
- Women's Health
- Medical Devices
- Laboratory
- Biomarkers
website: https://qvin.com
---
