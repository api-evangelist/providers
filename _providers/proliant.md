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
- group: other
  href: https://artifacts.apis.io/proliant/hosts/proliant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proliant-hosts.yml
- group: other
  href: https://artifacts.apis.io/proliant/vendors/proliant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proliant-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://blog.proliant.com/topic/security
- group: auth
  href: https://artifacts.apis.io/proliant/security/proliant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proliant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proliant.com/
- group: operate
  title: ''
  type: Support
  url: https://www.proliant.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://blog.proliant.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proliant.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proliant.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/proliant/terms/proliant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/proliant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/proliant/privacy/proliant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/proliant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/proliant/eligibility/proliant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/proliant-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/proliant/ai-preferences/proliant-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/proliant-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/proliant/data-license/proliant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/proliant-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The public website provides no machine‑readable API specifications or developer documentation.
  evidence:
  - status: 200
    url: https://www.proliant.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: ProLiant provides modern payroll and HR management software for businesses, offering solutions such as payroll processing, tax services, employee onboarding, applicant tracking, time and labor management, and compensation management. Their platform emphasizes a people‑first economy, delivering cloud‑based tools that streamline workforce administration and integrate with various HR ecosystems.
image: https://www.proliant.com/hubfs/01%20-%20Website/4%20-%20Main%20Pages/Home/proliant-home-feature-image.png
layout: provider
modified: '2026-10-27'
name: ProLiant
nav: Providers
network: true
overview: 'ProLiant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payroll, Human Resources, Software-as-a-Service, Cloud, and People First.


  ProLiant''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 18.8
      score: 15.2
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proliant/proliant-2026-11-03T141541.png
security:
- kind: domain-security
  name: ProLiant Domain Security
  slug: proliant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proliant
tags:
- Payroll
- Human Resources
- Software-as-a-Service
- Cloud
- People First
- Company
website: https://www.proliant.com/
---
