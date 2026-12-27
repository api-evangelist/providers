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
- group: company
  title: ''
  type: Website
  url: https://www.gustav.app/
- group: company
  title: ''
  type: About
  url: https://www.gustav.app/about-us
- group: other
  title: ''
  type: Features
  url: https://www.gustav.app/features
- group: operate
  title: ''
  type: Support
  url: https://help.hellogustav.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.hellogustav.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.hellogustav.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.hellogustav.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gustav.app/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gustav.app/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fusegustav
- group: build
  title: ''
  type: Integrations
  url: https://www.gustav.app/bullhorn-integration
- group: auth
  href: https://artifacts.apis.io/gustav/security/gustav-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gustav-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gustav/terms/gustav-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gustav-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gustav/privacy/gustav-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gustav-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gustav/eligibility/gustav-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gustav-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gustav/ai-preferences/gustav-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gustav-ai-preferences.yml
created: '2026-07-17'
description: Gustav is a vendor management platform (VMS) and sub-vendor marketplace for the staffing industry, enabling staffing firms to source talent from their trusted vendor network, share open jobs, collect and screen candidate submissions, run standardized hiring pipelines, schedule interviews, message vendors, and track performance in one place. Vendors organize into "Gustav Circles" with tiered job-release controls, and candidate submissions sync to applicant tracking systems including Bullhorn and JobDiva. Originally a Speedinvest-backed startup, Gustav is now operated by the member-owned Fuse Cooperative (a Colorado Limited Cooperative Association) and bills itself as the staffing industry's largest sub-vendor marketplace. Gustav is a SaaS web application; it does not currently publish a public developer API, OpenAPI specification, or SDKs — integrations are delivered through the Bullhorn and JobDiva marketplaces.
image: https://app.hellogustav.com/gustav-favicon.png
layout: provider
modified: '2026-07-19'
name: Gustav
nav: Providers
network: true
overview: 'Gustav is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, Vendor Management, VMs, and Recruiting.


  Gustav''s developer surface includes support, signup flow, and 14 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gustav/gustav-2026-07-25T220441.png
security:
- kind: domain-security
  name: Gustav Domain Security
  slug: gustav-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gustav
tags:
- Company
- Staffing
- Vendor Management
- VMs
- Recruiting
- Marketplace
- Contingent Workforce
- Human Resources
- ATS Integration
website: https://www.gustav.app/
---
