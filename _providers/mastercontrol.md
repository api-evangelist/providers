---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The MasterControl Manufacturing Excellence (Mx) RESTful API creates, modifies, retrieves and deletes manufacturing and production-record data in Mx. It is delivered through the separately licensed Mas
  name: MasterControl Mx RESTful API
  slug: mx-restful-api
artifact_total: 5
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mastercontrol.com/support
- group: auth
  href: https://artifacts.apis.io/mastercontrol/security/mastercontrol-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mastercontrol-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/mastercontrol/lifecycle/mastercontrol-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mastercontrol-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/mastercontrol/hosts/mastercontrol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mastercontrol-hosts.yml
- group: other
  href: https://artifacts.apis.io/mastercontrol/vendors/mastercontrol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mastercontrol-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.mastercontrol.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.mastercontrol.com/company/team/
- group: auth
  href: https://artifacts.apis.io/mastercontrol/security/mastercontrol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mastercontrol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mastercontrol.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mastercontrol.com/solutions/toolkit/
- group: operate
  title: ''
  type: Support
  url: https://support.mastercontrol.com/support?id=customer_login
- group: start
  title: ''
  type: Login
  url: https://support.mastercontrol.com/support?id=customer_login
- group: company
  title: ''
  type: Blog
  url: https://www.mastercontrol.com/insights/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mastercontrol.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mastercontrol.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mastercontrol.com/legal/terms/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.mastercontrol.com/ai-trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://www.mastercontrol.com/ai-trust-center/
- group: design
  href: https://artifacts.apis.io/mastercontrol/conformance/mastercontrol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mastercontrol-conformance.yml
- group: design
  href: https://artifacts.apis.io/mastercontrol/lifecycle/mastercontrol-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mastercontrol-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/mastercontrol/terms/mastercontrol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mastercontrol-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mastercontrol/privacy/mastercontrol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mastercontrol-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mastercontrol/compliance/mastercontrol-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mastercontrol-compliance.yml
- group: other
  href: https://artifacts.apis.io/mastercontrol/eligibility/mastercontrol-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mastercontrol-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mastercontrol/ai-preferences/mastercontrol-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mastercontrol-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mastercontrol/data-license/mastercontrol-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mastercontrol-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: MasterControl's Qx/Mx REST reference is a Swagger UI served per customer tenant on mx.<region>.svc.mastercontrol.com behind a separately licensed API Toolkit, and the public toolkit page carries no contract, pricing or limits.
  evidence:
  - status: 404
    url: https://mx.us-west-2.svc.mastercontrol.com/
  - status: 200
    url: https://www.mastercontrol.com/solutions/toolkit/
  - status: 401
    url: https://support.mastercontrol.com/api/mcp
  reason: customer-only-docs
  state: gated
created: '2026-08-04'
description: MasterControl is a Salt Lake City based software company that builds cloud quality management (QMS) and manufacturing execution (MES) software for regulated industries, primarily life sciences — pharmaceutical, biotechnology, medical device, CRO/CDMO, and food and beverage manufacturers. Its platform spans document control, training, CAPA, change control, audit, supplier quality, electronic batch records, and production records, and is built to support FDA 21 CFR Part 11, EU MDR, GDPR and HIPAA obligations. MasterControl exposes RESTful APIs for its Qx (Quality Excellence) and Mx (Manufacturing Excellence) products through a separately licensed API Toolkit, used to integrate the quality system with ERP, CRM, MES, PDM and document repositories; the API reference is published as a Swagger UI inside each customer tenant rather than on a public developer portal.
image: https://static.mastercontrol.com/assets/persist/images/home/MasterControl_Thumbnail.jpg
layout: provider
modified: '2026-08-04'
name: MasterControl
nav: Providers
network: true
overview: 'MasterControl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quality Management, Manufacturing, Life Sciences, and Compliance.


  MasterControl''s developer surface includes documentation, support, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: MasterControl Plans Pricing
  plan_count: 0
  slug: mastercontrol-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: MasterControl Rate Limits
  slug: mastercontrol-rate-limits
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 28.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.41
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 21.4
  previous_composite: 29.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mastercontrol/mastercontrol-2026-08-07T172117.png
security:
- kind: domain-security
  name: MasterControl Domain Security
  slug: mastercontrol-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: MasterControl Trust Center
  slug: mastercontrol-trust-center
  summary_line: ISO 9001, ISO 27001, ISO 27017, ISO 27701, ISO 42001
slug: mastercontrol
tags:
- Company
- Quality Management
- Manufacturing
- Life Sciences
- Compliance
- Document Management
- Regulatory
- Enterprise Software
website: https://www.mastercontrol.com/
---
