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
- description: Aptimiz provides digital solutions for agricultural time‑tracking and farm management. Documentation is available at the website but no machine‑readable contract was found.
  name: Aptimiz API
  slug: aptimiz-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/aptimiz/vendors/aptimiz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aptimiz-vendors.yml
- group: other
  href: https://artifacts.apis.io/aptimiz/hosts/aptimiz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aptimiz-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.aptimiz.com/
- group: auth
  href: https://artifacts.apis.io/aptimiz/security/aptimiz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aptimiz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aptimiz.com
- group: start
  title: ''
  type: GettingStarted
  url: https://aptimiz.com/a-propos/
- group: operate
  title: ''
  type: Support
  url: https://aptimiz.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://aptimiz.com/prerequis-techniques/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aptimiz.com/cgv/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aptimiz.com/politique-de-confidentialite/
- group: commercial
  href: https://artifacts.apis.io/aptimiz/terms/aptimiz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aptimiz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aptimiz/privacy/aptimiz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aptimiz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aptimiz/eligibility/aptimiz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aptimiz-eligibility.yml
coverage:
  checked: 2026-09-25
  detail: Documentation pages are HTML only and no OpenAPI/AsyncAPI/GraphQL contract could be located.
  evidence:
  - status: 200
    url: https://aptimiz.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-25'
description: Aptimiz provides digital solutions for agricultural time‑tracking and farm management, offering connected devices and software to monitor labor, equipment, traceability, and crop activities. Their platform helps growers optimize operations, ensure regulatory compliance, and improve decision‑making through real‑time data.
layout: provider
modified: '2026-09-25'
name: Aptimiz
nav: Providers
network: true
overview: 'Aptimiz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Farm Management, Time Tracking, Connected Devices, and Compliance.


  Aptimiz''s developer surface includes documentation, getting-started guide, support, pricing, and 9 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aptimiz/aptimiz-2026-10-11T100056.png
security:
- kind: domain-security
  name: Aptimiz Domain Security
  slug: aptimiz-domain-security
  summary_line: TLSv1.2 · DMARC
slug: aptimiz
tags:
- Agriculture
- Farm Management
- Time Tracking
- Connected Devices
- Compliance
website: https://aptimiz.com
---
