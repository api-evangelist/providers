---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Entry point of the Esker on Demand Web Service: retrieves the service bindings (GetBindings) and opens or closes an authenticated session (Login, Logout, GetSessionInformation). SOAP 1.1 service (urn:'
  name: Esker on Demand Session Service
  slug: esker-on-demand-session-service
- description: Manages documents and submits them to Esker on Demand for processing and delivery (fax, mail, email and other transports). SOAP 1.1 service (urn:SubmissionService2); the docs require calling SessionSe
  name: Esker on Demand Submission Service
  slug: esker-on-demand-submission-service
- description: 'Queries and manages documents already submitted to Esker on Demand: query transports, attachments and statistics, download files, approve, cancel and resubmit. SOAP 1.1 service (urn:QueryService2); th'
  name: Esker on Demand Query Service
  slug: esker-on-demand-query-service
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/esker/conventions/esker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/esker-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.esker.com/capabilities/security-certifications/
- group: auth
  href: https://artifacts.apis.io/esker/authentication/esker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/esker-authentication.yml
- group: operate
  href: https://artifacts.apis.io/esker/lifecycle/esker-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/esker-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/esker/lifecycle/esker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/esker-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/esker/conformance/esker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esker-conformance.yml
- group: agent
  href: https://artifacts.apis.io/esker/llms/esker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esker-llms.txt
- group: agent
  href: https://artifacts.apis.io/esker/well-known/esker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esker-well-known.yml
- group: other
  href: https://artifacts.apis.io/esker/hosts/esker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esker-hosts.yml
- group: other
  href: https://artifacts.apis.io/esker/vendors/esker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esker-vendors.yml
- group: build
  href: https://artifacts.apis.io/esker/packages/esker-packages.yml
  title: ''
  type: SDKs
  url: packages/esker-packages.yml
- group: build
  href: https://artifacts.apis.io/esker/packages/esker-packages.yml
  title: ''
  type: Packages
  url: packages/esker-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.esker.com/company/press
- group: other
  title: ''
  type: Leadership
  url: https://www.esker.com/company/leadership/
- group: auth
  href: https://artifacts.apis.io/esker/security/esker-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/esker-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/esker/security/esker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.esker.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.esker.com/index.asp
- group: docs
  title: ''
  type: APIReference
  url: https://doc.esker.com/eskerondemand/cv_ly/en/webservices/Content/Introduction_v2.html
- group: company
  title: ''
  type: Blog
  url: https://www.esker.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.esker.com/customer-enablement/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://esker.my.site.com/
- group: auth
  title: ''
  type: Security
  url: https://www.esker.com/capabilities/security-certifications/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.esker.com/terms-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.esker.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/esker/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/eskersa
- group: commercial
  href: https://artifacts.apis.io/esker/terms/esker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/esker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/esker/privacy/esker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/esker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/esker/eligibility/esker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/esker-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/esker/data-license/esker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/esker-data-license.yml
created: '2026-10-18'
description: Esker is a software company that automates document-driven business processes for the Office of the CFO, with cloud solutions spanning Source-to-Pay (accounts payable, procurement) and Order-to-Cash (order management, credit, collections, e-invoicing), plus document delivery, fax (VSI-Fax) and terminal emulation products. Its site describes them as document automation and order management software that helps businesses cut costs and increase efficiencies. Developers integrate through the Esker on Demand Web Services API (SOAP/WSDL session, submission and query services), documented at doc.esker.com.
image: https://www.esker.com/sites/default/files/screenshot_home_us.jpg
layout: provider
modified: '2026-10-18'
name: Esker
nav: Providers
network: true
overview: 'Esker is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounts Payable, Order-to-Cash, Source-to-Pay, and Document Automation.


  Esker''s developer surface includes authentication, documentation, API reference, engineering blog, support, YouTube channel, and 25 more developer resources.'
plans:
- name: Esker Plans Pricing
  plan_count: 0
  slug: esker-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Esker Rate Limits
  slug: esker-rate-limits
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 37.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.77
  coverage:
    artifact_dirs: 28
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 41.9
    discoverability: 92.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/esker/esker-2026-11-03T131620.png
security:
- kind: authentication
  name: Esker Authentication
  slug: esker-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Esker Domain Security
  slug: esker-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Esker Trust Center
  slug: esker-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
slug: esker
tags:
- Company
- Accounts Payable
- Order-to-Cash
- Source-to-Pay
- Document Automation
- E-Invoicing
- Procurement
- SOAP
website: https://www.esker.com/
---
