---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The buyer-side integration API described in the SAP Taulia Description of Software Services. It carries the accounts-payable object set — supplier master, business unit, purchase orders, invoices, pay
  name: Taulia Buyer API
  slug: taulia-buyer-api
- description: 'The supplier-side integration API described in the SAP Taulia Description of Software Services. It exchanges information between the Taulia Platform and a supplier''s accounts-receivable data: submitti'
  name: Taulia Supplier API
  slug: taulia-supplier-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://taulia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.taulia.com/technical-resources
- group: start
  title: ''
  type: GettingStarted
  url: https://support.taulia.com/article/Easy-Guide-to-Activating-SAP-Taulia-with-S-4HANA-Cloud-Public-Edition
- group: operate
  title: ''
  type: Support
  url: https://support.taulia.com/contactsupport
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.taulia.com/
- group: company
  title: ''
  type: Blog
  url: https://taulia.com/resources/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://taulia.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taulia
- group: start
  title: ''
  type: Login
  url: https://login.na1prd.taulia.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taulia.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taulia.com/privacy-statement/
- group: auth
  title: ''
  type: Compliance
  url: https://taulia.com/sap-taulia-agreements/
- group: other
  title: ''
  type: Glossary
  url: https://taulia.com/glossary/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.taulia.com/
- group: agent
  href: https://artifacts.apis.io/taulia/llms/taulia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taulia-llms.txt
- group: agent
  href: https://artifacts.apis.io/taulia/well-known/taulia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taulia-well-known.yml
- group: auth
  href: https://artifacts.apis.io/taulia/well-known/taulia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taulia-security.txt
- group: auth
  href: https://artifacts.apis.io/taulia/security/taulia-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/taulia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taulia/security/taulia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taulia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taulia/security/taulia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taulia-domain-security.yml
- group: design
  href: https://artifacts.apis.io/taulia/conformance/taulia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taulia-conformance.yml
- group: design
  href: https://artifacts.apis.io/taulia/lifecycle/taulia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/taulia-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/taulia/changelog/taulia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/taulia-changelog.yml
- group: auth
  href: https://artifacts.apis.io/taulia/authentication/taulia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taulia-authentication.yml
- group: design
  href: https://artifacts.apis.io/taulia/conventions/taulia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taulia-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/taulia/plans/taulia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taulia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taulia/rate-limits/taulia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taulia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taulia/terms/taulia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/taulia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/taulia/privacy/taulia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taulia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taulia/eligibility/taulia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/taulia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/taulia/data-license/taulia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/taulia-data-license.yml
created: '2026-08-29'
description: 'SAP Taulia is a working-capital and cash-flow acceleration platform for enterprises, their suppliers and their funding partners. Acquired by SAP in 2022 and now operated as SAP Taulia, it runs supply chain finance, dynamic discounting, ERP-embedded virtual cards, receivables finance, inventory finance, supplier self-service and supplier information management across SAP and non-SAP ERP estates. Its programmatic surface is an enterprise integration estate rather than a public developer platform: a Taulia Buyer API and Taulia Supplier API described in the Description of Software Services, an XMLRPC interface monitored per region on the public status page, a Taulia Connector supporting SFTP, AS2 and HTTP with EDI, cXML and XML payloads, and ERP add-ons for SAP, SAP Integration Suite managed gateway and Oracle EBS. No OpenAPI, AsyncAPI, GraphQL SDL, WSDL, Postman collection or SDK is published anywhere, and API credentials are provisioned during onboarding rather than through self-service.'
image: https://taulia.com/wp-content/uploads/2025/04/android-chrome-512x512-1-300x300.png
layout: provider
modified: '2026-08-29'
name: Taulia
nav: Providers
network: true
overview: 'Taulia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Working Capital, Supply Chain Finance, Dynamic Discounting, and Accounts Payable.


  Taulia''s developer surface includes documentation, getting-started guide, support, engineering blog, changelog, authentication, and 25 more developer resources.'
plans:
- name: Taulia Plans Pricing
  plan_count: 0
  slug: taulia-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Taulia Rate Limits
  slug: taulia-rate-limits
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 19.5
      score: 33.6
      weight: 0.15
    base: 31.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.57
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 42.9
  previous_composite: 33.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taulia/taulia-2026-09-02T162611.png
security:
- kind: authentication
  name: Taulia Authentication
  slug: taulia-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Taulia Domain Security
  slug: taulia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Taulia Vulnerability Disclosure
  slug: taulia-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Taulia Trust Center
  slug: taulia-trust-center
  summary_line: SSAE SOC 1 Type 2, PCI DSS (website scanning), GDPR / data protection, Export control and sanctions compliance
slug: taulia
tags:
- Company
- Working Capital
- Supply Chain Finance
- Dynamic Discounting
- Accounts Payable
- Accounts Receivable
- Invoicing
- Payments
- Procurement
- Financial Services
- ERP Integration
- SAP
website: https://taulia.com/
---
