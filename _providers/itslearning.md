---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: SOAP web services (DataService, ReadDataService, FileService, FileStreamService, InstanceService) to automate workflows by managing courses, content, files and assessments on an itslearning site. Used
  name: itslearning Organisation API
  slug: itslearning-organisation-api
- description: OData-based reporting and analytics API over a star-schema data warehouse refreshed by a daily overnight ETL, compatible with common BI and reporting tools. Access is granted via the customer's accoun
  name: itslearning Data Warehouse API
  slug: itslearning-data-warehouse-api
- description: Standardized IMS Enterprise web services and SFTP XML imports to manage users, groups and courses (persons, memberships and groups) for provisioning and roster synchronization.
  name: itslearning IMS Enterprise Services
  slug: itslearning-ims-enterprise-services
- description: Learning Tools Interoperability integration supporting LTI 1.3 Core and LTI Advantage (itslearning holds LTI Advantage Complete certification) to securely embed third-party tools and contribute conten
  name: itslearning LTI Integration
  slug: itslearning-lti-integration
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/itslearning/plans/itslearning-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/itslearning-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://itslearning.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/itslearning/security/itslearning-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/itslearning-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://itslearning.com/privacy-commitment/responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/itslearning/security/itslearning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itslearning-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/itslearning/well-known/itslearning-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/itslearning-security.txt
- group: agent
  href: https://artifacts.apis.io/itslearning/well-known/itslearning-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/itslearning-well-known.yml
- group: auth
  href: https://artifacts.apis.io/itslearning/authentication/itslearning-authentication.yml
  title: ''
  type: Authentication
  url: authentication/itslearning-authentication.yml
- group: design
  href: https://artifacts.apis.io/itslearning/conformance/itslearning-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itslearning-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://itslearning.com/privacy-commitment/gdpr
- group: design
  href: https://artifacts.apis.io/itslearning/lifecycle/itslearning-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/itslearning-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.itslearning.com/Content-and-tool-integrations.html
- group: agent
  href: https://artifacts.apis.io/itslearning/llms/itslearning-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itslearning-llms.txt
- group: company
  title: ''
  type: Website
  url: https://itslearning.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.itslearning.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.itslearning.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.itslearning.com/Content-and-tool-integrations.html
- group: operate
  title: ''
  type: Support
  url: https://itslearning.com/support
- group: company
  title: ''
  type: Blog
  url: https://itslearning.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://itslearning.com/learn/pricing
- group: start
  title: ''
  type: SignUp
  url: https://itslearning.com/request-a-demo
- group: start
  title: ''
  type: Login
  url: https://eu1.itslearning.com/welcome.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://itslearning.com/privacy-commitment
- group: commercial
  title: ''
  type: TermsOfService
  url: https://itslearning.com/privacy-commitment/gdpr
- group: operate
  title: ''
  type: Roadmap
  url: https://itslearning.com/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.itslearning.com/
- group: build
  title: ''
  type: Integrations
  url: https://itslearning.com/solution/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://itslearning.com/product-updates
- group: commercial
  href: https://artifacts.apis.io/itslearning/terms/itslearning-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/itslearning-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/itslearning/privacy/itslearning-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/itslearning-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/itslearning/eligibility/itslearning-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/itslearning-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/itslearning/data-license/itslearning-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/itslearning-data-license.yml
created: '2026-07-17'
description: itslearning is a Norwegian learning management system (LMS) founded in 1999 and headquartered in Bergen, Norway, now part of the Sanoma Learning group. Its cloud platform serves primary, secondary, vocational, higher education, lifelong-learning and international schools across Europe and beyond, giving teachers lesson planning ("Plans"), assessment and quizzing, communication, an AI Toolkit, administration and reporting in one place. For integrators itslearning exposes an Organisation API (SOAP web services for courses, content, files and assessments), a Data Warehouse OData reporting API, IMS Enterprise Services and SFTP imports for user/course provisioning, and standards-based Learning Tools Interoperability (LTI 1.3 Core and LTI Advantage, with LTI 1.0/1.1 deprecated since June 2022) for third-party tool and content integration into the itslearning Library.
finops:
- has_sources: true
  method: derived
  name: itslearning Finops
  primary_unit: ''
  service_category: ''
  slug: itslearning-finops
  template: true
image: https://itslearning.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: itslearning
nav: Providers
network: true
overview: 'itslearning is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Education, EdTech, and LMS.


  itslearning''s developer surface includes authentication, documentation, API reference, support, engineering blog, pricing, signup flow, and 25 more developer resources.'
plans:
- name: itslearning Plans Pricing
  plan_count: 0
  slug: itslearning-plans-pricing
random_paper: 24
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.75
      facet: regulatory
      mean: 18.4
      score: 36.7
      weight: 0.15
    base: 38.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.76
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 6.3
    developer_ergonomics: 44.2
    discoverability: 78.6
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 40.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/itslearning/itslearning-2026-07-25T223009.png
security:
- kind: authentication
  name: itslearning Authentication
  slug: itslearning-authentication
  summary_line: oauth2/http/ims-enterprise · 3 schemes
- kind: domain-security
  name: itslearning Domain Security
  slug: itslearning-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: itslearning Vulnerability Disclosure
  slug: itslearning-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: itslearning
tags:
- Company
- Software-as-a-Service
- Education
- EdTech
- LMS
- LTI
- Norway
website: https://itslearning.com/
---
