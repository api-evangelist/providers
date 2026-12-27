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
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/hiresweet/integrations/hiresweet-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hiresweet-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hiresweet/plans/hiresweet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hiresweet-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.hiresweet.com/fr/security
- group: other
  href: https://artifacts.apis.io/hiresweet/hosts/hiresweet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hiresweet-hosts.yml
- group: other
  href: https://artifacts.apis.io/hiresweet/vendors/hiresweet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hiresweet-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hiresweet/security/hiresweet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hiresweet-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hiresweet/security/hiresweet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hiresweet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hiresweet/security/hiresweet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiresweet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hiresweet.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hiresweet.com/en/hiresweet-pricing
- group: start
  title: ''
  type: Login
  url: https://candidates.hiresweet.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hiresweet.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hiresweet.com/en/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.hiresweet.com/en/security
coverage:
  checked: '2026-11-24'
  detail: HireSweet sells an ATS+CRM whose 50+ integrations are built in-house; its site and sitemap list no API, docs or developer pages, api./docs./developers.hiresweet.com do not resolve, and the app MCP paths return 403.
  evidence:
  - status: 200
    url: https://www.hiresweet.com/sitemap.xml
  - status: 404
    url: https://www.hiresweet.com/llms.txt
  - status: 403
    url: https://app.hiresweet.com/mcp
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: HireSweet is a Paris and San Francisco based talent acquisition software company (founded 2016) selling an AI-powered ATS + CRM for recruitment agencies, temp staffing firms and corporate recruiting teams, with multi-channel sourcing sequences, a Chrome extension and native integrations with ATSs such as Lever, Greenhouse, Teamtailor and SAP SuccessFactors, plus a tech-candidate Marketplace billed on success. It publishes no public developer API, documentation or machine-readable contract; integrations are built by HireSweet itself.
image: https://cdn.prod.website-files.com/663bacb1f121ab5b536d4255/6670b0851968a59954c40a21_HS_logo_bgblue%20(1).png
layout: provider
modified: '2026-11-24'
name: HireSweet
nav: Providers
network: true
overview: 'HireSweet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Applicant Tracking, CRM, and Human Resources.


  HireSweet''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: HireSweet Plans Pricing
  plan_count: 3
  slug: hiresweet-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.15
      facet: regulatory
      mean: 18.8
      score: 26.5
      weight: 0.15
    base: 20.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hiresweet/hiresweet-2026-12-08T214745.png
security:
- kind: domain-security
  name: HireSweet Domain Security
  slug: hiresweet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HireSweet Vulnerability Disclosure
  slug: hiresweet-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: HireSweet Trust Center
  slug: hiresweet-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: hiresweet
tags:
- Company
- Recruiting
- Applicant Tracking
- CRM
- Human Resources
- Talent Acquisition
website: https://hiresweet.com/
---
