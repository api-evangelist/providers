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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API documented in the Arcot for Issuers TechDocs (Broadcom) for managing Risk Analytics users, roles and child organizations, authenticated with an OAuth2 token from api.arcot.io (production) or '
  name: Arcot Risk Analytics User Management API
  slug: arcot-risk-analytics-user-management-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/arcot-systems/well-known/arcot-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcot-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcot-systems/hosts/arcot-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcot-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcot-systems/vendors/arcot-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcot-systems-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://community.broadcom.com/register
- group: auth
  title: ''
  type: Security
  url: https://community.broadcom.com/HigherLogic/Security/SAML/localSAMLLoginService.aspx?ReturnUrl=https%3a%2f%2fcommunity.broadcom.com%2fhome
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.broadcom.com/
- group: other
  title: CA Technologies (Broadcom)
  type: ParentCompany
  url: https://apis.io/providers/ca/
- group: auth
  href: https://artifacts.apis.io/arcot-systems/security/arcot-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcot-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcot.broadcom.com/
- group: other
  title: ''
  type: Product
  url: https://www.broadcom.com/products/software/payment-security
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.broadcom.com/us/en/payment-security/arcot-network/arcot-for-issuers/AFI.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://techdocs.broadcom.com/us/en/payment-security/arcot-network/arcot-for-issuers/AFI/release-notes.html
- group: operate
  title: ''
  type: StatusPage
  url: https://techdocs.broadcom.com/us/en/payment-security/arcot-network/arcot-for-issuers/AFI/check-service-status.html
- group: operate
  title: ''
  type: Support
  url: https://support.broadcom.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.broadcom.com/company/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.broadcom.com/company/legal/privacy
- group: operate
  title: ''
  type: ContactForm
  url: https://engage.broadcom.com/arcot-contact-us
coverage:
  checked: '2026-11-25'
  detail: Arcot (now Broadcom) documents its Risk Analytics User Management REST API on api.arcot.io and other integration services only as prose pages in Broadcom TechDocs, with no OpenAPI or other machine-readable contract published.
  evidence:
  - status: 200
    url: https://techdocs.broadcom.com/us/en/payment-security/arcot-network/arcot-for-issuers/AFI/integrate-with-your-solution/RAUserManagementAPI.html
  - status: 404
    url: https://api.arcot.io/
  - status: 200
    url: https://arcot.broadcom.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Arcot Systems is a payment security and advanced authentication company founded in 1997 that co-invented the 3-D Secure protocol with Visa. Its TransFort and ArcotID products delivered card-not-present fraud prevention, risk-based authentication, and cardholder authentication for online card payments. Accel was an early venture investor. CA Technologies acquired Arcot in 2010 in a $200 million all-cash transaction, and the technology now ships as the "Arcot by Broadcom" payment security and fraud prevention product line at arcot.broadcom.com. It is no longer an independent company ; its integration APIs (Risk Analytics User Management REST API on api.arcot.io, Case Management Web Service, Callback Service) are documented publicly in Broadcom TechDocs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arcot-systems.png
layout: provider
modified: '2026-08-21'
name: Arcot Systems
nav: Providers
network: true
overview: 'Arcot Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payment Security, Fraud Prevention, Authentication, and 3D Secure.


  Arcot Systems'' developer surface includes signup flow, documentation, changelog, support, and 13 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 19.5
      score: 19.0
      weight: 0.15
    base: 21.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 21.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcot-systems/arcot-systems-2026-07-25T201054.png
security:
- kind: domain-security
  name: Arcot Systems Domain Security
  slug: arcot-systems-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: arcot-systems
tags:
- Company
- Payment Security
- Fraud Prevention
- Authentication
- 3D Secure
- Cardholder Authentication
- Risk-Based Authentication
- Payments
website: https://arcot.broadcom.com/
---
